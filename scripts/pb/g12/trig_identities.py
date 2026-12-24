# -*- coding: utf-8 -*-
"""Grade 12 · Trigonometric identities.

Skill: use sin^2 + cos^2 = 1, the sum and difference formulas and the
double-angle formulas in both directions, simplify and prove with them, and
solve trigonometric equations by turning them into one function.
What goes wrong: the quadrant sign forgotten after a square root; a function
"distributed" over a sum (sin(A + B) = sin A + sin B, sin 2A = 2 sin A); the
sign inside cos(A + B); the second solution of the pair lost; a common factor
divided away together with its solutions; |sin x| > 1 kept as a solution.
Can do it: choose the right form of cos 2x, prove an identity from one side and
find every solution of a mixed equation on a given interval.
The lessons teach no tan(A + B), no half-angle or product formulas by name and
no auxiliary angle, so no problem needs them.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, W, ang, arc, circle, curve, geo_fig, plane, polygon, rat, seg, table

UNIT, PREFIX = "trigonometric-identities", "g12-ti"
TITLE = ("Тригонометрийн адилтгал", "Trigonometric Identities")
BLURB = ("Пифагорын адилтгал, нийлбэр ба ялгаврын томьёо, давхар өнцөг, адилтгал батлах, тригонометрийн тэгшитгэл бодох.",
         "The Pythagorean identity, sum and difference formulas, double angles, proving identities and solving trigonometric equations.")
MASTERY = {
    "skill": ("Пифагорын адилтгал, нийлбэр ба ялгаврын томьёо, давхар өнцгийн томьёог хоёр зүгт нь хэрэглэж, илэрхийлэл хялбарчлах, адилтгал батлах, тэгшитгэлийн бүх шийдийг олно.",
              "Use the Pythagorean identity and the sum, difference and double-angle formulas in both directions to simplify, to prove and to find every solution of an equation."),
    "mistakes": [
        ("Квадрат язгуур гаргасны дараа мөчийн тэмдгийг мартах.", "Forgetting the sign of the quadrant after taking a square root."),
        ("$\\sin(A + B)$-г $\\sin A + \\sin B$, $\\sin 2A$-г $2\\sin A$ гэж бичих.", "Writing $\\sin(A + B)$ as $\\sin A + \\sin B$ and $\\sin 2A$ as $2\\sin A$."),
        ("$\\cos(A + B)$-ийн задаргааны дундах тэмдгийг эргүүлэхээ мартах.", "Forgetting that the middle sign flips in $\\cos(A + B)$."),
        ("Синус, косинусын хос шийдийн нэгийг нь орхих.", "Losing one solution of the pair for sine or cosine."),
        ("Хоёр талыг $\\cos x$-т хувааж, $\\cos x = 0$ шийдүүдийг алдах.", "Dividing both sides by $\\cos x$ and losing the solutions of $\\cos x = 0$."),
    ],
    "canDo": ("Адилтгалыг нэг талаас нь баталж, холимог тригонометрийн тэгшитгэлийг нэг функцэд шилжүүлэн өгсөн завсар дахь бүх шийдийг олно.",
              "Prove an identity from one side, and turn a mixed equation into one function and find all its solutions in a given interval."),
}
WHY.update({
    "sign": ("Тэмдэг буруу байна. Өнцөг аль мөчид байгааг хараарай.", "The sign is wrong. Look at the quadrant of the angle."),
    "not-squared": ("Адилтгалд $\\sin$ ба $\\cos$-ын квадратууд орно.", "The identity adds the squares of sine and cosine, not the values themselves."),
    "no-root": ("Энэ нь квадрат нь. Язгуур гаргах үлджээ.", "That is the square. The root still has to be taken."),
    "other-function": ("Энэ нь нөгөө функцийн утга.", "That is the value of the other function."),
    "upside-down": ("Харьцааг урвуу авчээ.", "The ratio is upside down."),
    "middle-sign": ("Дундах тэмдэг буруу. Косинусын томьёонд тэмдэг эргэнэ, синусынхад эргэхгүй.", "The middle sign is wrong. It flips in the cosine formula and stays in the sine formula."),
    "distributed": ("Өнцөг тус бүрийн утгыг шууд нэмж, хасаж болохгүй. Нийлбэр, ялгаврын томьёо хэрэгтэй.", "The values at the two angles cannot simply be added or subtracted. A sum or difference formula is needed."),
    "wrong-formula": ("Синус ба косинусын томьёог андуурчээ.", "The sine and cosine formulas were mixed up."),
    "forgot-two": ("Давхар өнцгийн томьёоны $2$-ыг мартжээ.", "The $2$ of the double-angle formula was forgotten."),
    "doubled-value": ("Өнцөг хоёр дахин ихсэхэд утга нь хоёр дахин ихсэхгүй.", "Doubling the angle does not double the value."),
    "lost-pair": ("Нэгж тойрог дээр энэ утгатай хоёр дахь цэг бий.", "There is a second point on the unit circle with this value."),
    "wrong-pair": ("Хосыг буруу олжээ. Синусын хос $\\pi - x$, косинусын хос $2\\pi - x$.", "The pair is wrong. For sine it is $\\pi - x$ and for cosine $2\\pi - x$."),
    "lost-branch": ("Үржигдэхүүн бүрийн шийдийг бичнэ. Зарим нь дутуу байна.", "Every factor gives solutions, and some are missing here."),
    "extra": ("Илүү шийд орсон байна. Орлуулж шалгаарай.", "There is a solution too many. Check by substituting."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "count": ("Тоолохдоо алдсан байна. Нэг бүрчлэн дахин шалгаарай.", "The count is off. Check them again one by one."),
})
PI = sp.pi


# --- helpers ----------------------------------------------------------------
def L(v):
    t = sp.latex(sp.sympify(v)).replace(" \\pi", "\\pi").replace(" \\sqrt", "\\sqrt")
    return "-" + t[2:] if t.startswith("- ") else t


def m(v):
    return f"${L(v)}$"


def dg(v):
    return f"{rat(v)}^\\circ" if Q(v).q == 1 else f"{float(v):g}^\\circ"


def z(a, b):
    """A check that two exact expressions agree."""
    return f"Abs(N(({a}) - ({b}))) < 10**(-9)"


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


QUAD = {1: (0, 90), 2: (90, 180), 3: (180, 270), 4: (270, 360)}
SG = {1: (1, 1), 2: (1, -1), 3: (-1, -1), 4: (-1, 1)}  # sin, cos


def iv(q, x="\\theta"):
    a, b = QUAD[q]
    return f"{a}^\\circ < {x} < {b}^\\circ" if a else f"0^\\circ < {x} < 90^\\circ"


def rt(v):
    r = sp.sqrt(v)
    assert r.is_Rational, v
    return Q(r)


def xs(v):
    """x = pi/6, 5pi/6"""
    return "$x = " + ",\\ ".join(L(a) for a in sorted(v, key=float)) + "$"


def xd(v):
    return "$x = " + ",\\ ".join(dg(a) for a in sorted(v)) + "$"


def solutions(f, sols, hi=2 * math.pi):
    """The stated list is exactly the zero set of f on [0, hi): every multiple of 2.5 degrees is tested and every change of sign accounted for."""
    s = sorted(float(a) for a in sols)
    step = math.pi / 72
    n = round(hi / step)
    found = [k * step for k in range(n) if abs(f(k * step)) < 1e-9]
    assert len(found) == len(s) and all(abs(a - b) < 1e-9 for a, b in zip(found, s)), (found, s)
    g = [step * (k + 0.37) for k in range(-1, n)]
    for a, b in zip(g, g[1:]):
        if f(a) * f(b) < 0:
            assert any(a < r < b for r in s), ("missed a zero near", a)


def degs(fs, y, xstep=45, to=360, ys=1, **kw):
    """Graphs over degrees, as the (mn, en) pair."""
    return tuple(plane(x=(0, to), y=y, data=True, xStep=xstep, yStep=ys, xLabel=("x, градус", "x, degrees")[i],
                       paths=[p for f in fs for p in curve(lambda t, f=f: f(math.radians(t)), (0, to), y, 160)], **kw) for i in (0, 1))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Пифагорын адилтгал", "The Pythagorean identity"),
         bi("$\\sin^2\\theta + \\cos^2\\theta = 1$, $~\\theta = \\frac{\\sin\\theta}{\\cos\\theta}$. Тооны машин хэрэггүй.")[:1] + bi("$\\sin^2\\theta + \\cos^2\\theta = 1$ and $~\\theta = \\frac{\\sin\\theta}{\\cos\\theta}$. No calculator is needed.")[1:],
         ("Нэг тригонометрийн утгаас бусдыг нь тэмдэгтэй нь олох.", "Find the other trigonometric values from one of them, with the right signs."),
         ("Адилтгалаар квадратыг олоод, язгуурын тэмдгийг мөчөөр тогтооно.", "Find the square from the identity, then take the sign of the root from the quadrant."))


@A.kind("direct", 1, [("sin", Q(5, 13), 2), ("cos", Q(-8, 17), 3), ("sin", Q(-20, 29), 4)])
def _(f, v, q):
    w = rt(1 - v * v) * SG[q][1 if f == "sin" else 0]
    o = "cos" if f == "sin" else "sin"
    s, c = (v, w) if f == "sin" else (w, v)
    t = s / c
    return PT(f"$\\{f}\\theta = {rat(v)}$ ба ${iv(q)}$ бол $~\\theta$-г олоорой.", f"$\\{f}\\theta = {rat(v)}$ and ${iv(q)}$. Find $~\\theta$.",
              m(t), [(m(-t), "sign"), (m(1 / t), "upside-down", ("Тангенс нь синусыг косинуст хуваасан ногдвор.", "The tangent is the sine divided by the cosine.")), (m(w), "other-function", (f"Энэ нь $\\{o}\\theta$. Хуваах алхам үлджээ.", f"That is $\\{o}\\theta$. The division is still to be done."))],
              (f"$\\{o}^2\\theta = 1 - {rat(v*v)} = {rat(w*w)}$, энэ мөчид $\\{o}\\theta = {rat(w)}$. $~\\theta = {rat(s)} \\div {'(' + rat(c) + ')' if c < 0 else rat(c)} = {rat(t)}$.", f"$\\{o}^2\\theta = 1 - {rat(v*v)} = {rat(w*w)}$, and in this quadrant $\\{o}\\theta = {rat(w)}$. $~\\theta = {rat(s)} \\div {'(' + rat(c) + ')' if c < 0 else rat(c)} = {rat(t)}$."),
              (f"Эхлээд $\\{o}\\theta$-г тэмдэгтэй нь олоорой.", f"First find $\\{o}\\theta$ with its sign."), [f"Eq(({s})**2 + ({c})**2, 1)", f"Eq(({s})/({c}), {t})"])


@A.kind("recall", 1, [("4 - 2\\sin^2 3x - 2\\cos^2 3x", 2, ("$2\\sin^2 3x + 2\\cos^2 3x = 2$ тул $4 - 2 = 2$.", "$2\\sin^2 3x + 2\\cos^2 3x = 2$, so $4 - 2 = 2$."), [4, 0, 6], "4-2*sin(3*x)**2-2*cos(3*x)**2"),
                      ("5\\cos^2 \\frac{x}{2} + 5\\sin^2 \\frac{x}{2} - 7", -2, ("$5\\left(\\cos^2 \\frac{x}{2} + \\sin^2 \\frac{x}{2}\\right) = 5$ тул $5 - 7 = -2$.", "$5\\left(\\cos^2 \\frac{x}{2} + \\sin^2 \\frac{x}{2}\\right) = 5$, so $5 - 7 = -2$."), [3, -6, 2], "5*cos(x/2)**2+5*sin(x/2)**2-7"),
                      ("(\\sin^2 5x + \\cos^2 5x)^3 + 8", 9, ("Хаалтан дахь нийлбэр $1$ тул $1^3 + 8 = 9$.", "The sum in the brackets is $1$, so $1^3 + 8 = 9$."), [11, 8, 23], "(sin(5*x)**2+cos(5*x)**2)**3+8")])
def _(e, v, how, wr, c):
    return P(f"$x$-ийн дурын утгад ${e}$ илэрхийлэл ижил утгатай. Тэр утгыг олоорой.", f"The expression ${e}$ has the same value for every $x$. Find that value.", f"${v}$",
             [(f"${w}$", "arith", ("Квадратуудын нийлбэрийн оронд $1$ тавиад дахин бодоорой.", "Put $1$ in place of the sum of the squares and work it out again.")) for w in wr], how,
             ("Синус ба косинусын өнцөг ижил үү?", "Do the sine and the cosine have the same angle?"), [z(c.replace("x", "Rational(7,10)"), v), z(c.replace("x", "Rational(-19,10)"), v)])


@A.kind("find-the-mistake", 2, [("sin", Q(6, 10), 2), ("cos", Q(28, 100), 4), ("sin", Q(96, 100), 2)])
def _(f, v, q):
    o = "cos" if f == "sin" else "sin"
    w = rt(1 - v * v) * SG[q][1 if f == "sin" else 0]
    d = lambda t: f"{float(t):g}"
    return P(f"$\\{f}\\theta = {d(v)}$, ${iv(q)}$. Тэмүүлэн $\\{o}\\theta = 1 - {d(v)} = {d(1-v)}$ гэж бичжээ. $\\{o}\\theta$-гийн зөв утгыг аравтын бутархайгаар бичээрэй.",
             f"$\\{f}\\theta = {d(v)}$ and ${iv(q)}$. Temuulen wrote $\\{o}\\theta = 1 - {d(v)} = {d(1-v)}$. Write the correct value of $\\{o}\\theta$ as a decimal.",
             f"${d(w)}$", [(f"${d(1-v)}$", "not-squared"), (f"${d(-w)}$", "sign"), (f"${d(w*w)}$", "no-root"), (f"${d(v-1)}$", "not-squared")],
             (f"Квадратуудын нийлбэр нь $1$: $\\{o}^2\\theta = 1 - {d(v)}^2 = {d(w*w)}$. Энэ мөчид $\\{o}\\theta$ сөрөг тул ${d(w)}$.", f"It is the squares that add up to $1$: $\\{o}^2\\theta = 1 - {d(v)}^2 = {d(w*w)}$. In this quadrant $\\{o}\\theta$ is negative, so it is ${d(w)}$."),
             ("Адилтгалд юунуудын нийлбэр $1$ байдаг вэ?", "What are the two things that add up to $1$ in the identity?"), [f"Eq(({v})**2 + ({w})**2, 1)", f"{w} < 0"])


@A.kind("reverse", 2, [(Q(12, 5), 3), (Q(-3, 4), 2), (Q(-7, 24), 4)])
def _(t, q):
    c = 1 / rt(1 + t * t) * SG[q][1]
    s = t * c
    assert s * SG[q][0] > 0
    return PT(f"$~\\theta = {rat(t)}$ ба ${iv(q)}$ бол $\\cos\\theta$-г олоорой. $~2\\theta + 1 = \\frac{{1}}{{\\cos^2\\theta}}$ адилтгал ашиглаж болно.", f"$~\\theta = {rat(t)}$ and ${iv(q)}$. Find $\\cos\\theta$. The identity $~2\\theta + 1 = \\frac{{1}}{{\\cos^2\\theta}}$ helps.",
              m(c), [(m(-c), "sign"), (m(s), "other-function", ("Энэ нь $\\sin\\theta$.", "That is $\\sin\\theta$.")), (m(1 / c), "upside-down", ("Энэ нь $\\frac{1}{\\cos\\theta}$. Урвууг нь авах үлджээ.", "That is $\\frac{1}{\\cos\\theta}$. Its reciprocal is still to be taken.")), (m(c * c), "no-root")],
              (f"$\\frac{{1}}{{\\cos^2\\theta}} = {rat(t*t)} + 1 = {rat(1+t*t)}$ тул $\\cos^2\\theta = {rat(c*c)}$. Энэ мөчид $\\cos\\theta = {rat(c)}$.", f"$\\frac{{1}}{{\\cos^2\\theta}} = {rat(t*t)} + 1 = {rat(1+t*t)}$, so $\\cos^2\\theta = {rat(c*c)}$. In this quadrant $\\cos\\theta = {rat(c)}$."),
              ("Эхлээд $\\cos^2\\theta$-г олоорой.", "Find $\\cos^2\\theta$ first."), [f"Eq(({t})**2 + 1, 1/({c})**2)", f"Eq(({s})**2 + ({c})**2, 1)"])


@A.kind("figure", 2, [(4, "sin", 120), (4, "cos", 240), (8, "cos", 330)])
def _(n, f, d):
    fn, o = (math.sin, "cos") if f == "sin" else (math.cos, "sin")
    h = round(n * fn(math.radians(d)) ** 2)
    assert abs(h - n * fn(math.radians(d)) ** 2) < 1e-9
    return P(f"Зурагт $y = {n}\\{f}^2 x$ функцийн графикийг өгчээ. $P$ цэгийн $x$ утгад $y = {n}\\{o}^2 x$ функцийн утга хэд байх вэ?",
             f"The figure shows the graph of $y = {n}\\{f}^2 x$. What is the value of $y = {n}\\{o}^2 x$ at the $x$ value of the point $P$?",
             f"${n-h}$", [(f"${1-h}$", "arith", (f"Хоёр утгын нийлбэр $1$ биш, ${n}$ байна.", f"The two values add up to ${n}$, not to $1$.")), (f"${h}$", "other-function", ("Энэ нь зурсан графикийн утга.", "That is the value read from the graph drawn.")), (f"${-h}$", "sign", ("Квадратын утга сөрөг байж чадахгүй.", "A square cannot be negative.")), (f"${n+h}$", "arith", ("Уншсан утгыг нэмэхгүй, хасна.", "The value read is subtracted, not added."))],
             (f"${n}\\sin^2 x + {n}\\cos^2 x = {n}$. $P$ цэгийн өндөр ${h}$ тул нөгөө нь ${n} - {h} = {n-h}$.", f"${n}\\sin^2 x + {n}\\cos^2 x = {n}$. The height of $P$ is ${h}$, so the other value is ${n} - {h} = {n-h}$."),
             ("Хоёр функцийн утгыг нэмбэл юу гарах вэ?", "What do the values of the two functions add up to?"), [z(f"{n}*{o}({d}*pi/180)**2", n - h), z(f"{n}*{f}({d}*pi/180)**2", h)],
             fig=degs([lambda t: n * fn(t) ** 2], (0, n), 30, points=[(d, h, "P")]))


@A.kind("figure", 3, [(5, 3, 4), (13, 5, 12), (17, 8, 15)])
def _(c, a, b):
    s = Q(a + b, c)
    p = 1 + s
    ar = (s * s - 1) / 4
    k = 5 / c
    fg = geo_fig({"C": (0, 0), "B": (b * k, 0), "A": (0, a * k)}, [seg("A", "B", "1"), seg("C", "B", "cos θ"), seg("C", "A", "sin θ"), ang("B", "C", "A", "θ"), ang("C", "A", "B", right=True)], height=160)
    return P(f"Гипотенуз нь $1$ байх тэгш өнцөгт гурвалжны катетууд $\\sin\\theta$ ба $\\cos\\theta$. Периметр нь ${rat(p)}$ бол талбайг олоорой.", f"A right triangle has hypotenuse $1$ and legs $\\sin\\theta$ and $\\cos\\theta$. Its perimeter is ${rat(p)}$. Find its area.",
             m(ar), [(m(2 * ar), "arith", ("Энэ нь $\\sin\\theta\\cos\\theta$. Талбай түүний хагас.", "That is $\\sin\\theta\\cos\\theta$. The area is half of it.")), (m(4 * ar), "arith", ("Энэ нь $2\\sin\\theta\\cos\\theta$. Талбай нь $\\frac{1}{2}\\sin\\theta\\cos\\theta$.", "That is $2\\sin\\theta\\cos\\theta$. The area is $\\frac{1}{2}\\sin\\theta\\cos\\theta$.")), (m((p * p - 1) / 4), "arith", ("Периметрээс гипотенузыг хасаж, катетуудын нийлбэрийг авна.", "Subtract the hypotenuse from the perimeter to get the sum of the legs."))],
             (f"$\\sin\\theta + \\cos\\theta = {rat(s)}$. Квадрат зэрэгт дэвшүүлбэл $1 + 2\\sin\\theta\\cos\\theta = {rat(s*s)}$, $\\sin\\theta\\cos\\theta = {rat(2*ar)}$. Талбай ${rat(ar)}$.", f"$\\sin\\theta + \\cos\\theta = {rat(s)}$. Squaring gives $1 + 2\\sin\\theta\\cos\\theta = {rat(s*s)}$, so $\\sin\\theta\\cos\\theta = {rat(2*ar)}$. The area is ${rat(ar)}$."),
             ("Катетуудын нийлбэрийг квадрат зэрэгт дэвшүүлээрэй.", "Square the sum of the legs."), [f"Eq(Rational({a},{c})*Rational({b},{c})/2, {ar})", f"Eq(1 + Rational({a+b},{c}), {p})"], fig=fg)


@A.kind("reverse", 3, [(2,), (3,), (5,)])
def _(n):
    k = Q(2 * n, n * n + 1)
    return P(f"$\\sin\\theta = k$, $\\cos\\theta = 1 - {n}k$, $k \\neq 0$. $k$-г олоорой.", f"$\\sin\\theta = k$ and $\\cos\\theta = 1 - {n}k$, where $k \\neq 0$. Find $k$.",
             m(k), [(m(Q(n, n * n + 1)), "arith", (f"$(1 - {n}k)^2$ задаргааны дунд гишүүн $-{2*n}k$ байна.", f"The middle term of $(1 - {n}k)^2$ is $-{2*n}k$.")), (m(Q(2 * n, n * n - 1)), "sign", (f"$k^2$ ба ${n*n}k^2$-ыг нэмнэ, хасахгүй.", f"$k^2$ and ${n*n}k^2$ are added, not subtracted.")), (m(Q(1, n)), "arith", ("Энэ үед косинус $0$ болно. Синус нь $\\pm 1$ байх ёстой, гэтэл тийм биш.", "The cosine would then be $0$ and the sine would have to be $\\pm 1$, but it is not."))],
             (f"$k^2 + (1 - {n}k)^2 = 1$, эндээс ${n*n+1}k^2 - {2*n}k = 0$. $k \\neq 0$ тул $k = {rat(k)}$.", f"$k^2 + (1 - {n}k)^2 = 1$, so ${n*n+1}k^2 - {2*n}k = 0$. Since $k \\neq 0$, $k = {rat(k)}$."),
             ("Хоёр утгыг Пифагорын адилтгалд орлуулаарай.", "Put both values into the Pythagorean identity."), [f"Eq(({k})**2 + (1 - {n}*({k}))**2, 1)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нийлбэр ба ялгаврын томьёо", "Sum and difference formulas"),
         ("$\\sin(A \\pm B) = \\sin A\\cos B \\pm \\cos A\\sin B$, $\\cos(A \\pm B) = \\cos A\\cos B \\mp \\sin A\\sin B$.",) * 2,
         ("Хоёр өнцгийн нийлбэр, ялгаврын синус, косинусыг олох.", "Find the sine or cosine of a sum or a difference of two angles."),
         ("Синусын томьёонд дундах тэмдэг хэвээр, косинусынхад эсрэгээр өөрчлөгдөнө.", "The middle sign stays the same in the sine formula and flips in the cosine formula."))


@B.kind("direct", 1, [("sin", 60, 45, 1, "\\frac{\\sqrt{6} + \\sqrt{2}}{4}", ["\\frac{\\sqrt{6} - \\sqrt{2}}{4}", "\\frac{\\sqrt{3} + \\sqrt{2}}{2}", "\\frac{\\sqrt{2} - \\sqrt{6}}{4}"], "(sqrt(6)+sqrt(2))/4"),
                      ("cos", 60, 45, 1, "\\frac{\\sqrt{2} - \\sqrt{6}}{4}", ["\\frac{\\sqrt{2} + \\sqrt{6}}{4}", "\\frac{1 + \\sqrt{2}}{2}", "\\frac{\\sqrt{6} - \\sqrt{2}}{4}"], "(sqrt(2)-sqrt(6))/4"),
                      ("sin", 135, 60, -1, "\\frac{\\sqrt{2} + \\sqrt{6}}{4}", ["\\frac{\\sqrt{2} - \\sqrt{6}}{4}", "\\frac{\\sqrt{2} - \\sqrt{3}}{2}", "\\frac{\\sqrt{6} - \\sqrt{2}}{4}"], "(sqrt(2)+sqrt(6))/4")])
def _(f, a, b, s, v, wr, c):
    d = a + s * b
    op = "+" if s > 0 else "-"
    sg = op if f == "sin" else ("-" if s > 0 else "+")
    g = "cos" if f == "sin" else "sin"
    mid = f"\\sin {dg(a)}\\cos {dg(b)} {sg} \\cos {dg(a)}\\sin {dg(b)}" if f == "sin" else f"\\cos {dg(a)}\\cos {dg(b)} {sg} \\sin {dg(a)}\\sin {dg(b)}"
    return P(f"${dg(d)} = {dg(a)} {op} {dg(b)}$ гэдгийг ашиглан $\\{f} {dg(d)}$-ын яг утгыг нэг бутархайгаар бичээрэй.", f"Use ${dg(d)} = {dg(a)} {op} {dg(b)}$ to write the exact value of $\\{f} {dg(d)}$ as one fraction.",
             f"${v}$", [(f"${wr[0]}$", "middle-sign", ("Дундах тэмдэг эсвэл онцгой өнцгийн утгын тэмдэг буруу байна.", "The middle sign, or the sign of one of the special values, is wrong.")), (f"${wr[1]}$", "distributed"), (f"${wr[2]}$", "sign", ("Онцгой өнцгийн утгуудын тэмдгийг дахин шалгаарай.", "Check the signs of the values at the special angles again."))],
             (f"$\\{f} {dg(d)} = {mid} = {v}$.",) * 2, ("Дөрвөн онцгой утгыг эхлээд бичээрэй.", "Write down the four special values first."), [z(f"{f}({d}*pi/180)", c)])


@B.kind("multi-step", 2, [(Q(3, 5), 1, Q(5, 13), 1, "cos", 1), (Q(4, 5), 2, Q(12, 13), 1, "sin", 1), (Q(8, 17), 1, Q(-3, 5), 2, "cos", -1)])
def _(sa, qa, cb, qb, f, s):
    ca = rt(1 - sa * sa) * SG[qa][1]
    sb = rt(1 - cb * cb) * SG[qb][0]
    sin_ = lambda t: sa * cb + t * ca * sb
    cos_ = lambda t: ca * cb - t * sa * sb
    v, w, o = (sin_(s), sin_(-s), cos_(s)) if f == "sin" else (cos_(s), cos_(-s), sin_(s))
    b = lambda t: f"\\left({rat(t)}\\right)" if t < 0 else rat(t)
    work = f"{rat(sa)} \\cdot {b(cb)} {'+' if s > 0 else '-'} {b(ca)} \\cdot {b(sb)}" if f == "sin" else f"{rat(ca)} \\cdot {b(cb)} {'-' if s > 0 else '+'} {b(sa)} \\cdot {b(sb)}"
    op = "+" if s > 0 else "-"
    return P(f"$\\sin\\alpha = {rat(sa)}$, ${iv(qa, chr(92)+'alpha')}$, $\\cos\\beta = {rat(cb)}$, ${iv(qb, chr(92)+'beta')}$ бол $\\{f}(\\alpha {op} \\beta)$-г олоорой.",
             f"$\\sin\\alpha = {rat(sa)}$ with ${iv(qa, chr(92)+'alpha')}$, and $\\cos\\beta = {rat(cb)}$ with ${iv(qb, chr(92)+'beta')}$. Find $\\{f}(\\alpha {op} \\beta)$.",
             m(v), [(m(w), "middle-sign"), (m(o), "wrong-formula"), (m(-v), "sign", ("Нэмэгдэхүүн бүрийн тэмдгийг дахин шалгаарай.", "Check the sign of each term again."))],
             (f"$\\cos\\alpha = {rat(ca)}$, $\\sin\\beta = {rat(sb)}$. $\\{f}(\\alpha {op} \\beta) = {work} = {rat(v)}$.",) * 2, ("Дутуу хоёр утгыг Пифагорын адилтгалаар олоорой.", "Find the two missing values with the Pythagorean identity."),
             [f"Eq(({sa})**2+({ca})**2, 1)", f"Eq(({sb})**2+({cb})**2, 1)", z(f"{f}({'pi-' if qa == 2 else ''}asin({sa}) + ({s})*acos({cb}))", v)])


@B.kind("find-the-mistake", 2, [("cos", -1, 60), ("sin", 1, 30), ("cos", 1, 30)])
def _(f, s, a):
    c, k = {60: ("\\frac{1}{2}", "\\frac{\\sqrt{3}}{2}"), 30: ("\\frac{\\sqrt{3}}{2}", "\\frac{1}{2}")}[a]
    g = "cos" if f == "sin" else "sin"
    good = "+" if (s > 0) == (f == "sin") else "-"
    bad = "-" if good == "+" else "+"
    op = "+" if s > 0 else "-"
    ex = lambda p, u, q: f"${p}\\{f} x {u} {q}\\{g} x$"
    return P(f"Номин $\\{f}(x {op} {dg(a)})$-ыг ${c}\\{f} x {bad} {k}\\{g} x$ гэж задалжээ. Зөв задаргааг бичээрэй.", f"Nomin expanded $\\{f}(x {op} {dg(a)})$ as ${c}\\{f} x {bad} {k}\\{g} x$. Write the correct expansion.",
             ex(c, good, k), [(ex(c, bad, k), "middle-sign", ("Энэ нь Номингийн буруу задаргаа.", "That is Nomin's wrong expansion.")), (ex(k, good, c), "wrong-formula", (f"$\\sin {dg(a)}$ ба $\\cos {dg(a)}$-ын байрыг сольжээ.", f"$\\sin {dg(a)}$ and $\\cos {dg(a)}$ are swapped.")), (f"$\\{f} x {op} {c if f == 'cos' else k}$", "distributed")],
             (f"$\\{f}(x {op} {dg(a)}) = " + (f"\\sin x\\cos {dg(a)} {good} \\cos x\\sin {dg(a)}" if f == "sin" else f"\\cos x\\cos {dg(a)} {good} \\sin x\\sin {dg(a)}") + "$. " + "Номин зөвхөн дундах тэмдэг дээр алджээ.",
              f"$\\{f}(x {op} {dg(a)}) = " + (f"\\sin x\\cos {dg(a)} {good} \\cos x\\sin {dg(a)}" if f == "sin" else f"\\cos x\\cos {dg(a)} {good} \\sin x\\sin {dg(a)}") + "$. Only Nomin's middle sign was wrong."),
             ("Томьёоны дундах тэмдгийг шалгаарай.", "Check the middle sign of the formula."),
             [z(f"{f}(Rational(7,10)+({s*a})*pi/180)", f"{f}(Rational(7,10))*cos({a}*pi/180) {good} {g}(Rational(7,10))*sin({a}*pi/180)")])


@B.kind("compare", 2, [("\\sin 20^\\circ + \\sin 40^\\circ", "\\sin 60^\\circ", ">", ("$\\sin 60^\\circ = \\sin 20^\\circ\\cos 40^\\circ + \\cos 20^\\circ\\sin 40^\\circ$. Косинусууд $1$-ээс бага тул энэ нь $\\sin 20^\\circ + \\sin 40^\\circ$-аас бага.", "$\\sin 60^\\circ = \\sin 20^\\circ\\cos 40^\\circ + \\cos 20^\\circ\\sin 40^\\circ$. The cosines are less than $1$, so this is less than $\\sin 20^\\circ + \\sin 40^\\circ$."), "sin(pi/9)+sin(2*pi/9)", "sin(pi/3)"),
                       ("\\cos 25^\\circ\\cos 35^\\circ - \\sin 25^\\circ\\sin 35^\\circ", "\\sin 30^\\circ", "=", ("Зүүн тал нь $\\cos(25^\\circ + 35^\\circ) = \\cos 60^\\circ = \\frac{1}{2}$. Баруун тал ч $\\frac{1}{2}$.", "The left side is $\\cos(25^\\circ + 35^\\circ) = \\cos 60^\\circ = \\frac{1}{2}$, and so is the right side."), "cos(5*pi/36)*cos(7*pi/36)-sin(5*pi/36)*sin(7*pi/36)", "sin(pi/6)"),
                       ("\\cos 50^\\circ\\cos 10^\\circ", "\\cos 60^\\circ", ">", ("$\\cos 60^\\circ = \\cos 50^\\circ\\cos 10^\\circ - \\sin 50^\\circ\\sin 10^\\circ$. Эерэг тоо хасагдсан тул баруун тал бага.", "$\\cos 60^\\circ = \\cos 50^\\circ\\cos 10^\\circ - \\sin 50^\\circ\\sin 10^\\circ$. A positive number is subtracted, so the right side is smaller."), "cos(5*pi/18)*cos(pi/18)", "cos(pi/3)")])
def _(a, b, s, how, x, y):
    chk = z(x, y) if s == "=" else f"N({x}) {s} N({y})"
    return P(f"Тооны машингүйгээр жишээрэй: ${a}$ ба ${b}$. Хооронд нь тавих $<$, $>$ эсвэл $=$ тэмдгийг бичээрэй.", f"Compare without a calculator: ${a}$ and ${b}$. Write the sign $<$, $>$ or $=$ that goes between them.",
             f"${s}$", [(f"${t}$", "distributed", ("Нийлбэрийн томьёогоор нэг талыг нь бичээд жишээрэй.", "Write one of the sides with a sum formula and compare.")) for t in "<>=" if t != s] + [(("жиших боломжгүй", "cannot be compared"), "distributed", ("Хоёр тал хоёулаа тодорхой тоо тул жишиж болно.", "Both sides are definite numbers, so they can be compared."))],
             how, ("Нийлбэрийн томьёогоор аль талыг нь бичиж болох вэ?", "Where can a sum formula be used?"), [chk])


@B.kind("multi-step", 2, [("\\sin(x + 60^\\circ) + \\sin(x - 60^\\circ)", "\\sin x", ("$\\cos x\\sin 60^\\circ$ гишүүд устаж, $2\\sin x\\cos 60^\\circ = \\sin x$ үлдэнэ.", "The terms $\\cos x\\sin 60^\\circ$ cancel and $2\\sin x\\cos 60^\\circ = \\sin x$ is left."), ["2\\sin x", "\\sqrt{3}\\cos x", "\\sin 2x"], "sin(X+pi/3)+sin(X-pi/3)", "sin(X)"),
                          ("\\cos(x + 45^\\circ) + \\cos(x - 45^\\circ)", "\\sqrt{2}\\cos x", ("$\\sin x\\sin 45^\\circ$ гишүүд устаж, $2\\cos x\\cos 45^\\circ = \\sqrt{2}\\cos x$ үлдэнэ.", "The terms $\\sin x\\sin 45^\\circ$ cancel and $2\\cos x\\cos 45^\\circ = \\sqrt{2}\\cos x$ is left."), ["2\\cos x", "\\sqrt{2}\\sin x", "\\cos 2x"], "cos(X+pi/4)+cos(X-pi/4)", "sqrt(2)*cos(X)"),
                          ("\\sin(x + 30^\\circ) - \\sin(x - 30^\\circ)", "\\cos x", ("$\\sin x\\cos 30^\\circ$ гишүүд устаж, $2\\cos x\\sin 30^\\circ = \\cos x$ үлдэнэ.", "The terms $\\sin x\\cos 30^\\circ$ cancel and $2\\cos x\\sin 30^\\circ = \\cos x$ is left."), ["2\\cos x", "\\sqrt{3}\\sin x", "\\sin 60^\\circ"], "sin(X+pi/6)-sin(X-pi/6)", "cos(X)")])
def _(e, v, how, w, a, b):
    sub = lambda t: t.replace("X", "Rational(7,10)")
    return P(f"${e}$ илэрхийллийг хялбарчлаарай. Хариуд $x$-ээс өөр өнцөг бүү оруулаарай.", f"Simplify ${e}$. Let $x$ be the only angle in your answer.", f"${v}$",
             [(f"${w[0]}$", "arith", ("Үлдсэн гишүүний онцгой өнцгийн утгыг тооцоогүй байна.", "The value of the special angle in the term that stays was not used.")), (f"${w[1]}$", "wrong-formula", ("Устах гишүүн ба үлдэх гишүүнийг сольжээ.", "The term that stays and the term that cancels were swapped.")), (f"${w[2]}$", "distributed", ("Хоёр синус эсвэл косинусын өнцгийг шууд нэмж, хасаж болохгүй.", "The angles of two sines or cosines cannot simply be added or subtracted."))],
             how, ("Хоёр гишүүнийг тус тусад нь задлаад ижил гишүүдийг нэгтгээрэй.", "Expand each term, then collect."), [z(sub(a), sub(b))])


@B.kind("figure", 3, [((2, 1), (1, 3), 45), ((3, 1), (-2, 1), 135), ((3, 1), (2, -1), 45)])
def _(a, b, v):
    ra, rb = a[0] ** 2 + a[1] ** 2, b[0] ** 2 + b[1] ** 2
    dot = a[0] * b[0] + a[1] * b[1]
    assert abs(math.degrees(math.acos(dot / math.sqrt(ra * rb))) - v) < 1e-9
    below = b[1] < 0
    val = "\\frac{1}{\\sqrt{2}}" if v == 45 else "-\\frac{1}{\\sqrt{2}}"
    c = lambda p, r: F(p, f"\\sqrt{{{r}}}") if p > 0 else "-" + F(-p, f"\\sqrt{{{r}}}")
    pr = lambda t: f"\\left({t}\\right)" if t[0] == "-" else t
    al = (f"$\\cos\\alpha = {c(a[0], ra)}$, $\\sin\\alpha = {c(a[1], ra)}$, $\\cos\\beta = {c(b[0], rb)}$, $\\sin\\beta = {c(abs(b[1]), rb)}$. ")
    op = "+" if below else "-"
    res = f"$\\cos(\\alpha {op} \\beta) = {c(a[0], ra)} \\cdot {pr(c(b[0], rb))} {'-' if below else '+'} {c(a[1], ra)} \\cdot {c(abs(b[1]), rb)} = {val}$"
    what = ("$x$ тэнхлэгээс $OA$ хүртэлх өнцөг $\\alpha$, $OB$ хүртэлх өнцөг $\\beta$ гэе. ", "Let $\\alpha$ and $\\beta$ be the angles that $OA$ and $OB$ make with the $x$-axis. ")
    return P("Зурагт өгсөн $AOB$ өнцөг хэдэн градус вэ? Координат болон нийлбэр, ялгаврын томьёо ашиглаарай.", "How many degrees is the angle $AOB$ in the figure? Use coordinates and a sum or difference formula.",
             f"${dg(v)}$", [(f"${dg(180-v)}$", "sign", ("Косинусын тэмдгийг шалгаарай: сөрөг бол өнцөг мохоо.", "Check the sign of the cosine: when it is negative the angle is obtuse.")), (f"${dg(60 if v == 45 else 120)}$", "arith", ("Косинусын утга $\\pm\\frac{1}{2}$ биш гарах ёстой.", "The cosine does not come out as $\\pm\\frac{1}{2}$.")), (f"${dg(90)}$", "arith", ("Косинус $0$ биш тул өнцөг тэгш биш.", "The cosine is not $0$, so this is not a right angle."))],
             (what[0] + al + res + f", $AOB$ өнцөг ${dg(v)}$.", what[1] + al + res + f", so the angle $AOB$ is ${dg(v)}$."),
             ("$A(x,\\ y)$ цэгийн хувьд $\\cos\\alpha = \\frac{x}{OA}$, $\\sin\\alpha = \\frac{y}{OA}$.", "For a point $A(x,\\ y)$, $\\cos\\alpha = \\frac{x}{OA}$ and $\\sin\\alpha = \\frac{y}{OA}$."), [f"Eq({dot}/sqrt({ra*rb}), cos({v}*pi/180))"],
             fig=plane(x=(-3, 4), y=(-2, 4), points=[(*a, "A"), (*b, "B"), (0, 0, "O")], paths=[[(0, 0), a], [(0, 0), b]]))


@B.kind("figure", 3, [((4, 3), 1), ((1, 3), 1), ((6, 2), -1)])
def _(p, s):
    x, y = p
    nx, ny = Q(x - s * y, 2) * sp.sqrt(2), Q(y + s * x, 2) * sp.sqrt(2)
    ox, oy = Q(x + s * y, 2) * sp.sqrt(2), Q(y - s * x, 2) * sp.sqrt(2)
    r2 = x * x + y * y
    R = f"\\sqrt{{{r2}}}" if not sp.sqrt(r2).is_Integer else str(sp.sqrt(r2))
    pp = lambda a, b: f"$({L(a)},\\ {L(b)})$"
    way = ("цагийн зүүний эсрэг", "anticlockwise") if s > 0 else ("цагийн зүүний дагуу", "clockwise")
    op, xo, yo = ("+", "-", "+") if s > 0 else ("-", "+", "-")
    return P(f"Зурагт өгсөн $P$ цэгийг координатын эхийг тойруулан {way[0]} $45^\\circ$ эргүүлэв. Очсон цэгийн координатыг яг утгаар бичээрэй.", f"The point $P$ in the figure is turned ${45}^\\circ$ {way[1]} about the origin. Write the exact coordinates of its new position.",
             pp(nx, ny), [(pp(ox, oy), "middle-sign", ("Эсрэг зүгт эргүүлжээ.", "The turn was made in the opposite direction.")), (pp(ny, nx), "wrong-formula", ("$x$ ба $y$ координатыг сольжээ.", "The $x$ and $y$ coordinates are swapped.")), (pp(Q(x, 2) * sp.sqrt(2), Q(y, 2) * sp.sqrt(2)), "distributed", ("Координат бүрийг $\\cos 45^\\circ$-аар үржүүлбэл цэг эргэхгүй, ойртоно.", "Multiplying each coordinate by $\\cos 45^\\circ$ moves the point closer and does not turn it."))],
             (f"$OP = r$, өнцөг $\\alpha$ бол $r\\cos\\alpha = {x}$, $r\\sin\\alpha = {y}$. $x = r\\cos(\\alpha {op} 45^\\circ) = \\frac{{\\sqrt{{2}}}}{{2}}({x} {xo} {y}) = {L(nx)}$, $y = r\\sin(\\alpha {op} 45^\\circ) = \\frac{{\\sqrt{{2}}}}{{2}}({y} {yo} {x}) = {L(ny)}$.",
              f"With $OP = r$ at the angle $\\alpha$, $r\\cos\\alpha = {x}$ and $r\\sin\\alpha = {y}$. $x = r\\cos(\\alpha {op} 45^\\circ) = \\frac{{\\sqrt{{2}}}}{{2}}({x} {xo} {y}) = {L(nx)}$, $y = r\\sin(\\alpha {op} 45^\\circ) = \\frac{{\\sqrt{{2}}}}{{2}}({y} {yo} {x}) = {L(ny)}$."),
             (f"Шинэ цэгийн өнцөг $\\alpha {op} 45^\\circ$, координатын эх хүртэлх зай нь хэвээр.", f"The new point is at the angle $\\alpha {op} 45^\\circ$ and at the same distance from the origin."), [z(f"{sp.sstr(nx)}", f"sqrt({r2})*cos(atan(Rational({y},{x}))+({s})*pi/4)"), z(f"{sp.sstr(ny)}", f"sqrt({r2})*sin(atan(Rational({y},{x}))+({s})*pi/4)")],
             fig=plane(x=(-2, 7), y=(-2, 5), points=[(x, y, "P")], paths=[[(0, 0), p]]))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Томьёог урвуугаар унших", "Reading the formulas backwards"),
         ("Илэрхийлэл аль томьёоны баруун талтай адил вэ гэдгийг таних дасгал.", "Practice in recognising the right-hand side of a formula."),
         ("Нийлбэрийн болон давхар өнцгийн томьёог баруунаас зүүн тийш хэрэглэх.", "Use the sum and double-angle formulas from right to left."),
         ("Үржвэрүүдийн хэлбэр ба дундах тэмдгийг хараад томьёог нь нэрлэнэ.", "Look at the products and the middle sign and name the formula."))


@C.kind("stripped-drill", 1, [("\\cos 3x\\cos x + \\sin 3x\\sin x", "\\cos 2x", ["\\cos 4x", "\\sin 2x", "\\sin 4x"], "cos(3*X)*cos(X)+sin(3*X)*sin(X)-cos(2*X)"),
                              ("\\sin 5x\\cos 2x - \\cos 5x\\sin 2x", "\\sin 3x", ["\\sin 7x", "\\cos 3x", "\\cos 7x"], "sin(5*X)*cos(2*X)-cos(5*X)*sin(2*X)-sin(3*X)"),
                              ("\\cos 4x\\cos x - \\sin 4x\\sin x", "\\cos 5x", ["\\cos 3x", "\\sin 5x", "\\sin 3x"], "cos(4*X)*cos(X)-sin(4*X)*sin(X)-cos(5*X)")])
def _(e, v, w, c):
    return P(f"${e}$ илэрхийллийг нэг өнцгийн ганц синус эсвэл косинусаар бичээрэй.", f"Write ${e}$ as a single sine or cosine of one angle.", f"${v}$",
             [(f"${w[0]}$", "middle-sign", ("Өнцгүүдийг нэмэх үү, хасах уу гэдгийг дундах тэмдгээр шийднэ.", "The middle sign decides whether the angles are added or subtracted.")), (f"${w[1]}$", "wrong-formula"), (f"${w[2]}$", "wrong-formula")],
             (f"Томьёог баруунаас зүүн тийш уншвал ${v}$.", f"Reading the formula from right to left gives ${v}$."), ("Үржвэрүүд нь ижил функцийнх уу, холимог уу?", "Are the products made of the same function or of different ones?"), [z(c.replace("X", "Rational(7,10)"), 0)])


@C.kind("direct", 1, [("2\\sin 75^\\circ\\cos 75^\\circ", "\\frac{1}{2}", "\\sin 150^\\circ", ["\\frac{\\sqrt{3}}{2}", "\\frac{1}{4}", "1"], "2*sin(5*pi/12)*cos(5*pi/12)", "1/2"),
                      ("\\cos^2 \\frac{\\pi}{8} - \\sin^2 \\frac{\\pi}{8}", "\\frac{\\sqrt{2}}{2}", "\\cos \\frac{\\pi}{4}", ["1", "\\frac{1}{2}", "\\frac{\\sqrt{3}}{2}"], "cos(pi/8)**2-sin(pi/8)**2", "sqrt(2)/2"),
                      ("1 - 2\\sin^2 75^\\circ", "-\\frac{\\sqrt{3}}{2}", "\\cos 150^\\circ", ["\\frac{\\sqrt{3}}{2}", "-\\frac{1}{2}", "\\frac{1}{2}"], "1-2*sin(5*pi/12)**2", "-sqrt(3)/2")])
def _(e, v, mid, w, a, b):
    fb = (f"Илэрхийлэл ${mid}$-{'тай' if 'circ' in mid else 'тэй'} тэнцүү. Энэ утгыг шалгаарай.", f"The expression equals ${mid}$. Check that value.")
    return P(f"${e}$ илэрхийллийн яг утгыг олоорой.", f"Find the exact value of ${e}$.", f"${v}$", [(f"${t}$", "wrong-formula", fb) for t in w],
             (f"Давхар өнцгийн томьёогоор ${e} = {mid} = {v}$.", f"By a double-angle formula ${e} = {mid} = {v}$."), ("Энэ аль давхар өнцгийн томьёоны баруун тал вэ?", "This is the right-hand side of a double-angle formula. What is its left-hand side?"), [z(a, b)])


@C.kind("reverse", 2, [("\\sin 70^\\circ\\cos b + \\cos 70^\\circ\\sin b = 1", 20, "\\sin(70^\\circ + b) = 1", "70^\\circ + b = 90^\\circ", [70, 110, 160], "sin(7*pi/18+B)", 1),
                       ("\\cos 35^\\circ\\cos b - \\sin 35^\\circ\\sin b = 0", 55, "\\cos(35^\\circ + b) = 0", "35^\\circ + b = 90^\\circ", [35, 125, 145], "cos(7*pi/36+B)", 0),
                       ("\\cos 80^\\circ\\cos b + \\sin 80^\\circ\\sin b = \\frac{1}{2}", 20, "\\cos(80^\\circ - b) = \\frac{1}{2}", "80^\\circ - b = 60^\\circ", [60, 50, 40], "cos(4*pi/9-B)", "Rational(1,2)")])
def _(e, v, one, st, w, c, r):
    return P(f"$0^\\circ < b < 90^\\circ$ ба ${e}$ бол $b$ хэдэн градус вэ?", f"$0^\\circ < b < 90^\\circ$ and ${e}$. How many degrees is $b$?", f"${dg(v)}$",
             [(f"${dg(t)}$", "arith", (f"Орлуулж шалгаарай: зүүн тал ${one.split(' = ')[0]}$ болно.", f"Check by substituting: the left side is ${one.split(' = ')[0]}$.")) for t in w],
             (f"Зүүн талыг нэгтгэвэл ${one}$. ${st}$, $b = {dg(v)}$.", f"Joined into one, the left side gives ${one}$. ${st}$, so $b = {dg(v)}$."), ("Зүүн талыг ганц функц болгоорой.", "Turn the left side into a single function."), [z(c.replace("B", f"{v}*pi/180"), r)])


@C.kind("reverse", 2, [("\\sin 25^\\circ = m", "\\cos 50^\\circ", "1 - 2m^2", ["2m^2 - 1", "2m", "1 - m^2"], ("$50^\\circ = 2 \\cdot 25^\\circ$ тул $\\cos 50^\\circ = 1 - 2\\sin^2 25^\\circ = 1 - 2m^2$.", "$50^\\circ = 2 \\cdot 25^\\circ$, so $\\cos 50^\\circ = 1 - 2\\sin^2 25^\\circ = 1 - 2m^2$."), "cos(5*pi/18)", "1-2*sin(5*pi/36)**2"),
                       ("\\cos 40^\\circ = m", "\\cos 80^\\circ", "2m^2 - 1", ["1 - 2m^2", "2m", "m^2 - 1"], ("$80^\\circ = 2 \\cdot 40^\\circ$ тул $\\cos 80^\\circ = 2\\cos^2 40^\\circ - 1 = 2m^2 - 1$.", "$80^\\circ = 2 \\cdot 40^\\circ$, so $\\cos 80^\\circ = 2\\cos^2 40^\\circ - 1 = 2m^2 - 1$."), "cos(4*pi/9)", "2*cos(2*pi/9)**2-1"),
                       ("\\cos 70^\\circ = m", "\\sin^2 35^\\circ", "\\frac{1 - m}{2}", ["\\frac{1 + m}{2}", "\\frac{m}{2}", "1 - m"], ("$70^\\circ = 2 \\cdot 35^\\circ$ тул $m = 1 - 2\\sin^2 35^\\circ$. Эндээс $\\sin^2 35^\\circ = \\frac{1 - m}{2}$.", "$70^\\circ = 2 \\cdot 35^\\circ$, so $m = 1 - 2\\sin^2 35^\\circ$. Hence $\\sin^2 35^\\circ = \\frac{1 - m}{2}$."), "sin(7*pi/36)**2", "(1-cos(7*pi/18))/2")])
def _(g, t, v, w, how, a, b):
    return P(f"${g}$ бол ${t}$-ыг $m$-ээр илэрхийлээрэй.", f"${g}$. Write ${t}$ in terms of $m$.", f"${v}$",
             [(f"${w[0]}$", "sign", ("Синустай ба косинустай хэлбэрийн тэмдгийг андуурчээ.", "The signs of the sine form and the cosine form were mixed up.")), (f"${w[1]}$", "doubled-value", ("Өнцөг хоёр дахин өөрчлөгдөхөд утга нь хоёр дахин өөрчлөгдөхгүй.", "When the angle is doubled or halved, the value is not.")), (f"${w[2]}$", "forgot-two")],
             how, ("Нэг өнцөг нөгөөгөөсөө хоёр дахин их байна.", "One angle is twice the other."), [z(a, b)])


@C.kind("figure", 2, [(4, 1), (6, 1), (4, -1)])
def _(n, s):
    h = n // 2
    a = n * s
    return P("Зурагт $y = a\\sin x\\cos x$ функцийн графикийг өгчээ. $a$-г олоорой.", "The figure shows the graph of $y = a\\sin x\\cos x$. Find $a$.", f"${a}$",
             [(f"${h*s}$", "forgot-two", (f"$\\sin x\\cos x$-ийн хамгийн их утга $1$ биш, $\\frac{{1}}{{2}}$.", f"The greatest value of $\\sin x\\cos x$ is $\\frac{{1}}{{2}}$, not $1$.")), (f"${-a}$", "sign", ("$x = 45^\\circ$ үеийн утгын тэмдгийг хараарай.", "Look at the sign of the value at $x = 45^\\circ$.")), (f"${2*a}$", "arith", ("$x = 45^\\circ$ үеийн утга $\\frac{a}{4}$ биш, $\\frac{a}{2}$.", "The value at $x = 45^\\circ$ is $\\frac{a}{2}$, not $\\frac{a}{4}$."))],
             (f"$a\\sin x\\cos x = \\frac{{a}}{{2}}\\sin 2x$. $x = 45^\\circ$ үед $y = {h*s}$ тул $\\frac{{a}}{{2}} = {h*s}$, $a = {a}$.", f"$a\\sin x\\cos x = \\frac{{a}}{{2}}\\sin 2x$. At $x = 45^\\circ$, $y = {h*s}$, so $\\frac{{a}}{{2}} = {h*s}$ and $a = {a}$."),
             ("$\\sin x\\cos x$-ийг $\\sin 2x$-ээр илэрхийлээрэй.", "Write $\\sin x\\cos x$ with $\\sin 2x$."), [z(f"({a})*sin(pi/4)*cos(pi/4)", h * s)], fig=degs([lambda t: a * math.sin(t) * math.cos(t)], (-h - 1, h + 1), 45))


@C.kind("recall", 2, [([("\\cos 2x = 1 - 2\\cos^2 x", 0, "cos(2*X)-1+2*cos(X)**2"), ("\\sin(180^\\circ - x) = \\sin x", 1, "sin(pi-X)-sin(X)"), ("(\\sin x + \\cos x)^2 = 1", 0, "(sin(X)+cos(X))**2-1"), ("\\cos(x - 90^\\circ) = \\sin x", 1, "cos(X-pi/2)-sin(X)")],),
                      ([("\\sin 4x = 2\\sin 2x\\cos 2x", 1, "sin(4*X)-2*sin(2*X)*cos(2*X)"), ("\\sin 6x = 6\\sin x\\cos x", 0, "sin(6*X)-6*sin(X)*cos(X)"), ("\\cos 6x = 2\\cos^2 3x - 1", 1, "cos(6*X)-2*cos(3*X)**2+1"), ("(1 - \\sin x)(1 + \\sin x) = \\cos^2 x", 1, "(1-sin(X))*(1+sin(X))-cos(X)**2")],),
                      ([("\\cos(x + 30^\\circ) = \\cos x + \\cos 30^\\circ", 0, "cos(X+pi/6)-cos(X)-cos(pi/6)"), ("\\sin^2 x = 1 + \\cos^2 x", 0, "sin(X)**2-1-cos(X)**2"), ("2\\sin \\frac{x}{2} = \\sin x", 0, "2*sin(X/2)-sin(X)"), ("\\cos 4x = \\cos^2 2x - \\sin^2 2x", 1, "cos(4*X)-cos(2*X)**2+sin(2*X)**2")],)])
def _(rows):
    n = sum(r[1] for r in rows)
    good = ", ".join(f"${i + 1}$" for i, r in enumerate(rows) if r[1])
    bad = [i + 1 for i, r in enumerate(rows) if not r[1]]
    fail = (f"${bad[0]}$ {'дугаар' if bad[0] in (2, 3) else 'дүгээр'} мөр", f"Row ${bad[0]}$ fails") if len(bad) == 1 else ("Бусад нь", "The others fail")
    t = lambda h: table(h, [[f"${i + 1}$", f"${r[0]}$"] for i, r in enumerate(rows)])
    return P(f"Хүснэгтийн хэдэн мөр нь адилтгал, өөрөөр хэлбэл $x$-ийн дурын утгад үнэн бэ?{t(('№', 'Тэнцэтгэл'))}", f"How many rows of the table are identities, that is, true for every $x$?{t(('No.', 'Equality'))}", f"${n}$",
             [(f"${k}$", "count", ("Мөр бүрийг $x = 30^\\circ$ эсвэл $x = 60^\\circ$ дээр шалгаарай.", "Test every row at $x = 30^\\circ$ or $x = 60^\\circ$.")) for k in (2, 1, 3, 4, 0) if k != n],
             (f"Адилтгал болох мөр: {good}. {fail[0]} $x = 60^\\circ$ үед биелэхгүй.", f"Rows that are identities: {good}. {fail[1]} at $x = 60^\\circ$."), ("Нэг утгад худал гарвал адилтгал биш.", "One value for which it fails is enough to show it is not an identity."),
             [z(r[2].replace("X", "Rational(7,10)"), 0) if r[1] else f"Abs(N({r[2].replace('X', 'pi/3')})) > 10**(-3)" for r in rows])


@C.kind("multi-step", 3, [("\\cos 70^\\circ\\cos 10^\\circ + \\cos 20^\\circ\\cos 80^\\circ", "\\frac{1}{2}", ("$\\cos 20^\\circ = \\sin 70^\\circ$, $\\cos 80^\\circ = \\sin 10^\\circ$. Нийлбэр нь $\\cos(70^\\circ - 10^\\circ) = \\cos 60^\\circ = \\frac{1}{2}$.", "$\\cos 20^\\circ = \\sin 70^\\circ$ and $\\cos 80^\\circ = \\sin 10^\\circ$. The sum is $\\cos(70^\\circ - 10^\\circ) = \\cos 60^\\circ = \\frac{1}{2}$."), ["\\frac{\\sqrt{3}}{2}", "1", "0"], "cos(7*pi/18)*cos(pi/18)+cos(pi/9)*cos(4*pi/9)", "1/2"),
                          ("\\sin 40^\\circ\\cos 5^\\circ + \\sin 50^\\circ\\sin 5^\\circ", "\\frac{\\sqrt{2}}{2}", ("$\\sin 50^\\circ = \\cos 40^\\circ$. Нийлбэр нь $\\sin(40^\\circ + 5^\\circ) = \\sin 45^\\circ = \\frac{\\sqrt{2}}{2}$.", "$\\sin 50^\\circ = \\cos 40^\\circ$. The sum is $\\sin(40^\\circ + 5^\\circ) = \\sin 45^\\circ = \\frac{\\sqrt{2}}{2}$."), ["\\frac{1}{2}", "1", "\\frac{\\sqrt{3}}{2}"], "sin(2*pi/9)*cos(pi/36)+sin(5*pi/18)*sin(pi/36)", "sqrt(2)/2"),
                          ("\\sin 80^\\circ\\cos 20^\\circ - \\sin 10^\\circ\\cos 70^\\circ", "\\frac{\\sqrt{3}}{2}", ("$\\sin 80^\\circ = \\cos 10^\\circ$, $\\cos 70^\\circ = \\sin 20^\\circ$. Ялгавар нь $\\cos(10^\\circ + 20^\\circ) = \\cos 30^\\circ = \\frac{\\sqrt{3}}{2}$.", "$\\sin 80^\\circ = \\cos 10^\\circ$ and $\\cos 70^\\circ = \\sin 20^\\circ$. The difference is $\\cos(10^\\circ + 20^\\circ) = \\cos 30^\\circ = \\frac{\\sqrt{3}}{2}$."), ["\\frac{1}{2}", "\\frac{\\sqrt{2}}{2}", "1"], "sin(4*pi/9)*cos(pi/9)-sin(pi/18)*cos(7*pi/18)", "sqrt(3)/2")])
def _(e, v, how, w, a, b):
    return P(f"Тооны машингүйгээр ${e}$ илэрхийллийн яг утгыг олоорой.", f"Without a calculator find the exact value of ${e}$.", f"${v}$",
             [(f"${t}$", "wrong-formula", ("$\\cos(90^\\circ - x) = \\sin x$ гэж сольсны дараа ямар томьёо гарч байгааг дахин хараарай.", "After replacing with $\\cos(90^\\circ - x) = \\sin x$, look again at the formula you get.")) for t in w], how,
             ("Нэмбэл $90^\\circ$ болдог өнцгүүд байна уу?", "Are there angles that add up to $90^\\circ$?"), [z(a, b)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Давхар өнцөг", "Double angles"),
         ("$\\sin 2\\theta = 2\\sin\\theta\\cos\\theta$, $\\cos 2\\theta = \\cos^2\\theta - \\sin^2\\theta = 2\\cos^2\\theta - 1 = 1 - 2\\sin^2\\theta$.",) * 2,
         ("Өнцөг ба түүний хоёр дахин ихийн утгуудыг холбох.", "Connect the values at an angle with the values at twice the angle."),
         ("Мэдэж буй функцэд тохирох хэлбэрийг хэрэглэнэ.", "Use the form that fits the function you know."))


@D.kind("direct", 2, [("cos", Q(-5, 13), 2), ("sin", Q(-3, 5), 3), ("cos", Q(8, 17), 4)])
def _(f, v, q):
    w = rt(1 - v * v) * SG[q][1 if f == "sin" else 0]
    s, c = (v, w) if f == "sin" else (w, v)
    o = "cos" if f == "sin" else "sin"
    t = 2 * s * c
    b = lambda k: f"\\left({rat(k)}\\right)" if k < 0 else rat(k)
    return P(f"$\\{f}\\theta = {rat(v)}$, ${iv(q)}$ бол $\\sin 2\\theta$-г олоорой.", f"$\\{f}\\theta = {rat(v)}$ and ${iv(q)}$. Find $\\sin 2\\theta$.",
             m(t), [(m(-t), "sign", ("$\\sin\\theta$ ба $\\cos\\theta$-гийн тэмдгийг тус тусад нь шалгаарай.", "Check the signs of $\\sin\\theta$ and $\\cos\\theta$ separately.")), (m(t / 2), "forgot-two"), (m(2 * s), "doubled-value"), (m(c * c - s * s), "wrong-formula", ("Энэ нь $\\cos 2\\theta$.", "That is $\\cos 2\\theta$."))],
             (f"Энэ мөчид $\\{o}\\theta = {rat(w)}$. $\\sin 2\\theta = 2 \\cdot {b(s)} \\cdot {b(c)} = {rat(t)}$.", f"In this quadrant $\\{o}\\theta = {rat(w)}$. $\\sin 2\\theta = 2 \\cdot {b(s)} \\cdot {b(c)} = {rat(t)}$."),
             (f"Томьёонд $\\{o}\\theta$ бас хэрэгтэй.", f"The formula also needs $\\{o}\\theta$."), [f"Eq(({s})**2+({c})**2, 1)", f"Eq(2*({s})*({c}), {t})"])


@D.kind("reverse", 2, [(Q(7, 25), "sin", 1), (Q(-7, 25), "cos", 2), (Q(119, 169), "sin", 3)])
def _(k, f, q):
    s, c = rt((1 - k) / 2) * SG[q][0], rt((1 + k) / 2) * SG[q][1]
    v, o = (s, c) if f == "sin" else (c, s)
    form = "1 - 2\\sin^2\\theta" if f == "sin" else "2\\cos^2\\theta - 1"
    return P(f"$\\cos 2\\theta = {rat(k)}$ ба ${iv(q)}$ бол $\\{f}\\theta$-г олоорой.", f"$\\cos 2\\theta = {rat(k)}$ and ${iv(q)}$. Find $\\{f}\\theta$.",
             m(v), [(m(-v), "sign"), (m(o), "wrong-formula", (f"Энэ нь $\\{'cos' if f == 'sin' else 'sin'}\\theta$.", f"That is $\\{'cos' if f == 'sin' else 'sin'}\\theta$.")), (m(v * v), "no-root"), (m(k / 2), "doubled-value", ("Өнцөг хоёр дахин багасахад утга нь хоёр дахин багасахгүй.", "Halving the angle does not halve the value."))],
             (f"${rat(k)} = {form}$ тул $\\{f}^2\\theta = {rat(v*v)}$. Энэ мөчид $\\{f}\\theta = {rat(v)}$.", f"${rat(k)} = {form}$, so $\\{f}^2\\theta = {rat(v*v)}$. In this quadrant $\\{f}\\theta = {rat(v)}$."),
             (f"$\\cos 2\\theta$-г зөвхөн $\\{f}\\theta$-гаар илэрхийлсэн хэлбэрийг бичээрэй.", f"Write the form of $\\cos 2\\theta$ that has only $\\{f}\\theta$ in it."), [f"Eq(2*({c})**2 - 1, {k})", f"Eq(({s})**2+({c})**2, 1)"])


@D.kind("figure", 2, [(5, 6, 4), (13, 10, 12), (17, 16, 15)])
def _(a, b, h):
    s = Q(b, 2 * a)
    c = Q(h, a)
    v = 2 * s * c
    k = 5 / max(b, h)
    fg = geo_fig({"A": (-b / 2 * k, 0), "C": (b / 2 * k, 0), "B": (0, h * k)}, [seg("A", "B", str(a)), seg("B", "C", str(a)), seg("A", "C", str(b)), ang("B", "A", "C", "β")], show=("A", "B", "C"), height=170)
    return P(f"Адил хажуут гурвалжны хажуу талууд ${a}$, суурь нь ${b}$. Суурийн эсрэг оройн өнцөг $\\beta$ бол $\\sin\\beta$-г олоорой.", f"An isosceles triangle has equal sides of ${a}$ and base ${b}$. The angle opposite the base is $\\beta$. Find $\\sin\\beta$.",
             m(v), [(m(s), "doubled-value", ("Энэ нь $\\frac{\\beta}{2}$ өнцгийн синус.", "That is the sine of $\\frac{\\beta}{2}$.")), (m(2 * s), "doubled-value", ("$\\sin\\beta$ нь $2\\sin\\frac{\\beta}{2}$-тэй тэнцүү биш.", "$\\sin\\beta$ is not equal to $2\\sin\\frac{\\beta}{2}$.")), (m(s * c), "forgot-two"), (m(c), "other-function", ("Энэ нь $\\frac{\\beta}{2}$ өнцгийн косинус.", "That is the cosine of $\\frac{\\beta}{2}$."))],
             (f"Өндөр нь суурь ба $\\beta$-г таллан хуваана, урт нь ${h}$. $\\sin\\frac{{\\beta}}{{2}} = {rat(s)}$, $\\cos\\frac{{\\beta}}{{2}} = {rat(c)}$. $\\sin\\beta = 2 \\cdot {rat(s)} \\cdot {rat(c)} = {rat(v)}$.",
              f"The height halves the base and $\\beta$, and its length is ${h}$. $\\sin\\frac{{\\beta}}{{2}} = {rat(s)}$, $\\cos\\frac{{\\beta}}{{2}} = {rat(c)}$. $\\sin\\beta = 2 \\cdot {rat(s)} \\cdot {rat(c)} = {rat(v)}$."),
             ("Суурь руу өндөр татаарай.", "Draw the height to the base."), [f"Eq({b}**2/4 + {h}**2, {a}**2)", z(f"sin(2*asin({s}))", v)], fig=fg)


@D.kind("multi-step", 2, [(Q(1, 3), "sin"), (Q(-2), "sin"), (Q(1, 2), "cos")])
def _(t, f):
    c2 = 1 / (1 + t * t)
    s2, k2 = 2 * t * c2, 2 * c2 - 1
    v, o = (s2, k2) if f == "sin" else (k2, s2)
    step = (f"$\\sin 2\\theta = 2\\sin\\theta\\cos\\theta = 2~\\theta \\cdot \\cos^2\\theta = {rat(v)}$.") if f == "sin" else f"$\\cos 2\\theta = 2\\cos^2\\theta - 1 = {rat(v)}$."
    return PT(f"$~\\theta = {rat(t)}$ бол $\\{f} 2\\theta$-г олоорой. Өнцгийн мөчийг мэдэх шаардлагагүй.", f"$~\\theta = {rat(t)}$. Find $\\{f} 2\\theta$. The quadrant does not have to be known.",
              m(v), [(m(o), "wrong-formula", (f"Энэ нь $\\{'cos' if f == 'sin' else 'sin'} 2\\theta$.", f"That is $\\{'cos' if f == 'sin' else 'sin'} 2\\theta$.")), (m(-v), "sign", ("Тэмдгийг шалгаарай. $\\cos^2\\theta$ үргэлж эерэг.", "Check the sign. $\\cos^2\\theta$ is always positive.")), (m(2 * t), "doubled-value", ("Энэ нь зөвхөн $2~\\theta$.", "That is only $2~\\theta$.")), (m(c2), "arith", ("Энэ нь $\\cos^2\\theta$.", "That is $\\cos^2\\theta$."))],
              (f"$\\cos^2\\theta = \\frac{{1}}{{1 + ~2\\theta}} = {rat(c2)}$. " + step,) * 2, ("Эхлээд $\\cos^2\\theta$-г олоорой.", "Find $\\cos^2\\theta$ first."), [z(f"{f}(2*atan({t}))", v)])


@D.kind("reverse", 3, [(Q(36, 100), "\\cos\\theta - \\sin\\theta", "0^\\circ < \\theta < 45^\\circ", -1), (Q(44, 100), "\\sin\\theta + \\cos\\theta", "0^\\circ < \\theta < 90^\\circ", 1), (Q(96, 100), "\\sin\\theta - \\cos\\theta", "45^\\circ < \\theta < 90^\\circ", -1)])
def _(k, e, r, s):
    v = rt(1 + s * k)
    d = lambda t: f"{float(t):g}"
    th = "asin(%s)/2" % k if "45^\\circ <" not in r else "(pi-asin(%s))/2" % k
    c = e.replace("\\cos\\theta", "cos(T)").replace("\\sin\\theta", "sin(T)").replace("T", th)
    op = "+" if s > 0 else "-"
    return P(f"$\\sin 2\\theta = {d(k)}$ ба ${r}$ бол ${e}$-гийн утгыг олоорой.", f"$\\sin 2\\theta = {d(k)}$ and ${r}$. Find the value of ${e}$.",
             f"${d(v)}$", [(f"${d(v*v)}$", "no-root"), (f"${d(-v)}$", "sign", ("Энэ завсарт илэрхийллийн утга эерэг.", "In this interval the expression is positive.")), (f"${d(1-s*k)}$", "middle-sign", ("Квадратыг задлахад гарах дунд гишүүний тэмдгийг шалгаарай. Бас язгуур гаргаагүй байна.", "Check the sign of the middle term of the square. The root is missing too.")), (f"${d(k/2)}$", "arith", ("Энэ нь $\\sin\\theta\\cos\\theta$.", "That is $\\sin\\theta\\cos\\theta$."))],
             (f"$({e})^2 = 1 {op} 2\\sin\\theta\\cos\\theta = 1 {op} \\sin 2\\theta = {d(v*v)}$. Энэ завсарт эерэг тул ${d(v)}$.", f"$({e})^2 = 1 {op} 2\\sin\\theta\\cos\\theta = 1 {op} \\sin 2\\theta = {d(v*v)}$. It is positive in this interval, so it is ${d(v)}$."),
             ("Олох илэрхийллээ квадрат зэрэгт дэвшүүлээрэй.", "Square the expression you are asked for."), [z(c, v)])


@D.kind("multi-step", 3, [("\\sin 15^\\circ\\cos 15^\\circ\\cos 30^\\circ", "\\frac{\\sqrt{3}}{8}", "\\frac{1}{2}\\sin 30^\\circ\\cos 30^\\circ = \\frac{1}{4}\\sin 60^\\circ", ["\\frac{\\sqrt{3}}{4}", "\\frac{\\sqrt{3}}{2}", "\\frac{1}{8}"], "sin(pi/12)*cos(pi/12)*cos(pi/6)", "sqrt(3)/8"),
                          ("8\\sin \\frac{\\pi}{16}\\cos \\frac{\\pi}{16}\\cos \\frac{\\pi}{8}", "\\sqrt{2}", "4\\sin \\frac{\\pi}{8}\\cos \\frac{\\pi}{8} = 2\\sin \\frac{\\pi}{4}", ["2\\sqrt{2}", "4\\sqrt{2}", "2"], "8*sin(pi/16)*cos(pi/16)*cos(pi/8)", "sqrt(2)"),
                          ("16\\sin 7.5^\\circ\\cos 7.5^\\circ\\cos 15^\\circ", "2", "8\\sin 15^\\circ\\cos 15^\\circ = 4\\sin 30^\\circ", ["4", "8", "2\\sqrt{3}"], "16*sin(pi/24)*cos(pi/24)*cos(pi/12)", "2")])
def _(e, v, mid, w, a, b):
    return P(f"${e}$ үржвэрийн яг утгыг олоорой.", f"Find the exact value of the product ${e}$.", f"${v}$",
             [(f"${w[0]}$", "forgot-two", ("Томьёог хоёр удаа хэрэглэхэд $2$-т хоёр удаа хуваана.", "The formula is used twice, so there are two divisions by $2$.")), (f"${w[1]}$", "forgot-two", ("$\\sin\\theta\\cos\\theta = \\frac{1}{2}\\sin 2\\theta$. Хагасыг мартжээ.", "$\\sin\\theta\\cos\\theta = \\frac{1}{2}\\sin 2\\theta$. The half was forgotten.")), (f"${w[2]}$", "arith", ("Сүүлийн онцгой өнцгийн синусыг шалгаарай.", "Check the sine of the last special angle."))],
             (f"${e} = {mid} = {v}$.",) * 2, ("$\\sin\\theta\\cos\\theta = \\frac{1}{2}\\sin 2\\theta$ томьёог дараалан хоёр удаа хэрэглээрэй.", "Use $\\sin\\theta\\cos\\theta = \\frac{1}{2}\\sin 2\\theta$ twice in a row."), [z(a, b)])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хялбарчлах ба батлах", "Simplifying and proving"),
         bi("$~x = \\frac{\\sin x}{\\cos x}$. Илэрхийллүүд утгатай байх $x$-ийг авч үзнэ.")[:1] + bi("$~x = \\frac{\\sin x}{\\cos x}$. Only values of $x$ for which everything is defined are considered.")[1:],
         ("Адилтгалаар илэрхийлэл хялбарчлах, баталгааны алхам бүрийг шалгах.", "Simplify with identities and check every step of a proof."),
         ("Бүгдийг $\\sin$ ба $\\cos$-аар бичээд ердийн алгебр хийнэ.", "Write everything with $\\sin$ and $\\cos$, then use ordinary algebra."))
XV = "Rational(7,10)"


@E.kind("direct", 1, [("\\frac{1 - \\cos^2 x}{\\sin x\\cos x}", "~x", ["\\sin x\\cos x", "\\frac{\\cos x}{\\sin x}", "\\sin x"], "\\frac{\\sin^2 x}{\\sin x\\cos x} = \\frac{\\sin x}{\\cos x} = ~x", "(1-cos(X)**2)/(sin(X)*cos(X))", "tan(X)"),
                      ("\\cos x \\cdot (1 + ~2x)", "\\frac{1}{\\cos x}", ["\\cos x", "\\frac{1}{\\cos^2 x}", "\\frac{1}{\\sin x}"], "\\cos x \\cdot \\frac{1}{\\cos^2 x} = \\frac{1}{\\cos x}", "cos(X)*(1+tan(X)**2)", "1/cos(X)"),
                      ("\\frac{1}{\\sin x} - \\sin x", "\\frac{\\cos^2 x}{\\sin x}", ["\\cos x", "\\frac{\\cos x}{\\sin x}", "\\frac{\\sin^2 x}{\\cos x}"], "\\frac{1 - \\sin^2 x}{\\sin x} = \\frac{\\cos^2 x}{\\sin x}", "1/sin(X)-sin(X)", "cos(X)**2/sin(X)")])
def _(e, v, w, how, a, b):
    ask = ("ганц бутархайгаар эсвэл ганц функцээр", "as one fraction or one function")
    return PT(f"${e}$ илэрхийллийг хялбарчилж, {ask[0]} бичээрэй.", f"Simplify ${e}$ and write it {ask[1]}.", f"${v}$",
              [(f"${t}$", "arith", ("$x = 60^\\circ$ үед анхны илэрхийллийн утгатай жишээрэй. Таарахгүй байна.", "Compare with the original expression at $x = 60^\\circ$. They do not agree.")) for t in w], (f"${e} = {how}$.",) * 2,
              ("Пифагорын адилтгалаар солих хэсгийг хайгаарай.", "Look for a part that the Pythagorean identity can replace."), [z(a.replace("X", XV), b.replace("X", XV))])


@E.kind("find-the-mistake", 2, [("\\cos 2x + 1", ["(1 - 2\\sin^2 x) + 1", "2 - 2\\sin^2 x", "2(1 - \\sin^2 x)", "2\\cos x"], 4, ("$1 - \\sin^2 x$ нь $\\cos x$ биш, $\\cos^2 x$. Зөв хариу $2\\cos^2 x$.", "$1 - \\sin^2 x$ is $\\cos^2 x$, not $\\cos x$. The correct answer is $2\\cos^2 x$."), ["cos(2*X)+1", "1-2*sin(X)**2+1", "2-2*sin(X)**2", "2*(1-sin(X)**2)", "2*cos(X)"]),
                                ("\\sin^4 x + \\sin^2 x\\cos^2 x", ["\\sin^2 x(\\sin^2 x + \\cos^2 x)", "\\sin^2 x", "1 + \\cos^2 x", "2 - \\sin^2 x"], 3, ("$\\sin^2 x$ нь $1 + \\cos^2 x$ биш, $1 - \\cos^2 x$.", "$\\sin^2 x$ is $1 - \\cos^2 x$, not $1 + \\cos^2 x$."), ["sin(X)**4+sin(X)**2*cos(X)**2", "sin(X)**2*(sin(X)**2+cos(X)**2)", "sin(X)**2", "1+cos(X)**2", "2-sin(X)**2"]),
                                ("(\\sin x + \\cos x)^2 - \\sin 2x", ["\\sin^2 x + \\cos^2 x - \\sin 2x", "1 - \\sin 2x", "1 - 2\\sin x\\cos x", "(\\sin x - \\cos x)^2"], 1, ("Квадратыг задлахдаа $2\\sin x\\cos x$ гишүүнийг орхижээ. Зөв хариу $1$.", "The term $2\\sin x\\cos x$ was left out of the square. The correct answer is $1$."), ["(sin(X)+cos(X))**2-sin(2*X)", "sin(X)**2+cos(X)**2-sin(2*X)", "1-sin(2*X)", "1-2*sin(X)*cos(X)", "(sin(X)-cos(X))**2"])])
def _(e, st, k, how, c):
    rows = [[f"${i + 1}$", f"$= {s}$"] for i, s in enumerate(st)]
    v = [x.replace("X", XV) for x in c]
    return P(f"${e}$ илэрхийллийг хялбарчилсан бодолтод нэг алдаа байна. Алдаатай алхмын дугаарыг бичээрэй.{table(('Алхам', 'Бичлэг'), rows)}", f"There is one mistake in this simplification of ${e}$. Write the number of the wrong step.{table(('Step', 'Line'), rows)}",
             f"${k}$", [(f"${j}$", "arith", ("Энэ алхам өмнөх мөрөөсөө зөв гарсан.", "This step does follow from the line before it.")) for j in (1, 2, 3, 4) if j != k],
             (f"${k}$ {'дугаар' if k in (2, 3) else 'дүгээр'} алхам буруу. " + how[0], f"Step ${k}$ is wrong. " + how[1]), ("Хоёр хөрш мөр бүрийг $x = 0^\\circ$ үед жишээрэй." if k == 3 else "Мөр бүрийг өмнөхтэй нь жишээрэй.", "Compare each line with the next at $x = 0^\\circ$." if k == 3 else "Compare each line with the one before it."),
             [z(v[j], v[j + 1]) if j + 1 != k else f"Abs(N(({v[j]})-({v[j+1]}))) > 10**(-3)" for j in range(4)])


@E.kind("multi-step", 2, [("\\frac{\\sin x}{1 + \\cos x} + \\frac{1 + \\cos x}{\\sin x} = \\frac{\\square}{\\sin x(1 + \\cos x)} = \\frac{2}{\\sin x}", "2 + 2\\cos x", ["2", "1 + 2\\cos x", "2 + \\cos x"], ("$\\sin^2 x + (1 + \\cos x)^2 = \\sin^2 x + 1 + 2\\cos x + \\cos^2 x = 2 + 2\\cos x$.",) * 2, "sin(X)**2+(1+cos(X))**2", "2+2*cos(X)"),
                          ("\\frac{\\cos x}{1 - \\sin x} - \\frac{\\cos x}{1 + \\sin x} = \\frac{\\square}{1 - \\sin^2 x} = \\frac{2\\sin x}{\\cos x}", "2\\sin x\\cos x", ["2\\cos x", "0", "2\\sin x"], ("$\\cos x(1 + \\sin x) - \\cos x(1 - \\sin x) = 2\\sin x\\cos x$.",) * 2, "cos(X)*(1+sin(X))-cos(X)*(1-sin(X))", "2*sin(X)*cos(X)"),
                          ("\\frac{1 + \\sin x}{1 - \\sin x} + \\frac{1 - \\sin x}{1 + \\sin x} = \\frac{\\square}{\\cos^2 x} = \\frac{4}{\\cos^2 x} - 2", "2 + 2\\sin^2 x", ["2", "4", "2 - 2\\sin^2 x"], ("$(1 + \\sin x)^2 + (1 - \\sin x)^2 = 2 + 2\\sin^2 x$.",) * 2, "(1+sin(X))**2+(1-sin(X))**2", "2+2*sin(X)**2")])
def _(e, v, w, how, a, b):
    # Two lines: the whole chain is wider than a column of the page.
    one, two = e.split(" = \\frac{\\square}")
    e = f"\\begin{{aligned}}&{one}\\\\[4pt]&= \\frac{{\\square}}{two}\\end{{aligned}}"
    return P(f"Баталгааны нэг хэсгийг $\\square$-аар халхалжээ: $${e}$$ $\\square$-ийн оронд орох хүртвэрийг хялбарчилж бичээрэй.", f"One part of a proof is covered by $\\square$: $${e}$$ Write the numerator that belongs in place of $\\square$, simplified.",
             f"${v}$", [(f"${t}$", "arith", ("Хүртвэрүүдийг ерөнхий хуваарьт шилжүүлж задлахдаа алдсан байна.", "There is a slip in expanding the numerators over the common denominator.")) for t in w], how,
             ("Ерөнхий хуваарьт шилжүүлэхэд хүртвэр бүр юугаар үржих вэ?", "What is each numerator multiplied by when you go to the common denominator?"), [z(a.replace("X", XV), b.replace("X", XV))])


@E.kind("explain", 2, [("\\sqrt{1 - \\sin^2 x} = \\cos x", "s"), ("\\sin x\\cos x = 1", "n"), ("(\\sin x + \\cos x)^2 + (\\sin x - \\cos x)^2 = 2", "a")])
def _(e, k):
    AN = {"a": ("үргэлж үнэн", "always true"), "s": ("заримдаа үнэн", "sometimes true"), "n": ("хэзээ ч үнэн биш", "never true")}
    why = {"s": ("Зүүн тал $|\\cos x|$. $x = 0^\\circ$ үед хоёр тал тэнцүү. $x = 180^\\circ$ үед зүүн тал $1$, баруун тал $-1$.", "The left side is $|\\cos x|$. At $x = 0^\\circ$ the two sides are equal. At $x = 180^\\circ$ the left side is $1$ and the right side is $-1$."),
           "n": ("$\\sin x\\cos x = \\frac{1}{2}\\sin 2x$ бөгөөд энэ нь $\\frac{1}{2}$-ээс хэтрэхгүй.", "$\\sin x\\cos x = \\frac{1}{2}\\sin 2x$, which is never more than $\\frac{1}{2}$."),
           "a": ("Задлахад $\\pm 2\\sin x\\cos x$ устаж, $2(\\sin^2 x + \\cos^2 x) = 2$ үлдэнэ.", "In the expansion $\\pm 2\\sin x\\cos x$ cancels and $2(\\sin^2 x + \\cos^2 x) = 2$ is left.")}[k]
    chk = {"s": ["Eq(sqrt(1-sin(0)**2), cos(0))", "Ne(sqrt(1-sin(pi)**2), cos(pi))"], "n": ["Rational(1,2) < 1", z("sin(pi/4)*cos(pi/4)", "1/2")], "a": [z("(sin(T)+cos(T))**2+(sin(T)-cos(T))**2".replace("T", XV), 2)]}[k]
    fb = {"s": ("$x = 0^\\circ$ ба $x = 180^\\circ$ үед хоёр талыг бодоорой.", "Work out both sides at $x = 0^\\circ$ and at $x = 180^\\circ$."), "n": ("$\\sin x\\cos x$-ийг $\\sin 2x$-ээр илэрхийлж, хамгийн их утгыг нь олоорой.", "Write $\\sin x\\cos x$ with $\\sin 2x$ and find its greatest value."), "a": ("Хоёр хаалтыг задлаад нэмээрэй.", "Expand both squares and add.")}[k]
    return P(f"$x$ нь дурын өнцөг. ${e}$ тэнцэтгэл үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"$x$ is any angle. Is ${e}$ always true, sometimes true or never true?", AN[k],
             [(AN[j], "arith", fb) for j in AN if j != k] + [(("зөвхөн $x = 90^\\circ$ үед үнэн", "only when $x = 90^\\circ$"), "arith", fb)], why, ("Эхлээд хялбарчлаад, дараа нь хэдэн утгаар шалгаарай.", "Simplify first, then test a few values."), chk)


@E.kind("figure", 2, [(5, 1), (-1, 3), (2, -2)])
def _(p, q):
    pr = lambda a, b: f"$({a},\\ {b})$"
    return P("Зурагт $y = p\\cos^2 x + q\\sin^2 x$ функцийн графикийг өгчээ. $(p,\\ q)$ хосыг бичээрэй.", "The figure shows the graph of $y = p\\cos^2 x + q\\sin^2 x$. Write the pair $(p,\\ q)$.", pr(p, q),
             [(pr(q, p), "other-function", ("$x = 0^\\circ$ үед $\\cos^2 x = 1$, $\\sin^2 x = 0$ тул эхний утга нь $p$.", "At $x = 0^\\circ$, $\\cos^2 x = 1$ and $\\sin^2 x = 0$, so the starting value is $p$.")), (pr(p, q - p), "arith", ("$x = 90^\\circ$ үеийн утга шууд $q$ болно.", "The value at $x = 90^\\circ$ is $q$ itself.")), (pr(p, p + q), "arith", ("$x = 90^\\circ$ үед $\\cos^2 x = 0$ тул $p$ нэмэгдэхгүй.", "At $x = 90^\\circ$, $\\cos^2 x = 0$, so $p$ is not added.")), (pr(p - q, q), "arith", ("$x = 0^\\circ$ үеийн утга шууд $p$ болно.", "The value at $x = 0^\\circ$ is $p$ itself."))],
             (f"$x = 0^\\circ$ үед $y = p = {p}$. $x = 90^\\circ$ үед $y = q = {q}$.", f"At $x = 0^\\circ$, $y = p = {p}$. At $x = 90^\\circ$, $y = q = {q}$."), ("Нэг гишүүн нь $0$ болох $x$-ийг аваарай.", "Take values of $x$ at which one of the terms is $0$."),
             [f"Eq({p}*cos(0)**2+({q})*sin(0)**2, {p})", f"Eq({p}*cos(pi/2)**2+({q})*sin(pi/2)**2, {q})"], fig=degs([lambda t: p * math.cos(t) ** 2 + q * math.sin(t) ** 2], (min(p, q, 0) - 1, max(p, q) + 1), 45))


@E.kind("reverse", 2, [("8\\sin^2 x", 4, -4, "8\\sin^2 x = 4(1 - \\cos 2x) = 4 - 4\\cos 2x"), ("6\\cos^2 x", 3, 3, "6\\cos^2 x = 3(1 + \\cos 2x) = 3 + 3\\cos 2x"), ("\\cos^2 x - 3\\sin^2 x", -1, 2, "\\frac{1 + \\cos 2x}{2} - \\frac{3(1 - \\cos 2x)}{2} = -1 + 2\\cos 2x")])
def _(e, a, b, how):
    pr = lambda p, q: f"$({p},\\ {q})$"
    c = {4: "8*sin(X)**2", 3: "6*cos(X)**2", -1: "cos(X)**2-3*sin(X)**2"}[a]
    fb = lambda: ("$x = 0^\\circ$ ба $x = 90^\\circ$ үед хоёр талыг жишээрэй. Таарахгүй байна.", "Compare the two sides at $x = 0^\\circ$ and at $x = 90^\\circ$. They do not agree.")
    return P(f"${e} = a + b\\cos 2x$ адилтгал болохын тулд $(a,\\ b)$ ямар байх вэ?", f"For what pair $(a,\\ b)$ is ${e} = a + b\\cos 2x$ an identity?", pr(a, b),
             [(pr(a, -b), "sign", fb()), (pr(2 * a, 2 * b), "forgot-two", fb()), (pr(-a, b), "sign", fb()), (pr(a, 2 * b), "forgot-two", fb())], (f"${how}$.",) * 2,
             ("$\\sin^2 x = \\frac{1 - \\cos 2x}{2}$, $\\cos^2 x = \\frac{1 + \\cos 2x}{2}$.",) * 2, [z(c.replace("X", XV), f"{a}+({b})*cos(2*{XV})")])


@E.kind("multi-step", 3, [("\\frac{\\sin 2x}{1 + \\cos 2x}", "~x", ["\\sin x", "\\frac{\\cos x}{\\sin x}", "2~x"], "\\frac{2\\sin x\\cos x}{2\\cos^2 x} = ~x", "sin(2*X)/(1+cos(2*X))", "tan(X)"),
                          ("\\frac{1 - \\cos 2x}{1 + \\cos 2x}", "~2x", ["~x", "\\frac{\\cos^2 x}{\\sin^2 x}", "-1"], "\\frac{2\\sin^2 x}{2\\cos^2 x} = ~2x", "(1-cos(2*X))/(1+cos(2*X))", "tan(X)**2"),
                          ("\\frac{\\cos 2x}{\\cos x - \\sin x}", "\\cos x + \\sin x", ["\\cos x - \\sin x", "\\cos x", "1"], "\\frac{(\\cos x - \\sin x)(\\cos x + \\sin x)}{\\cos x - \\sin x} = \\cos x + \\sin x", "cos(2*X)/(cos(X)-sin(X))", "cos(X)+sin(X)")])
def _(e, v, w, how, a, b):
    return PT(f"${e}$ илэрхийллийг хялбарчлаарай. Хариуд $2x$ биш, зөвхөн $x$ өнцөг орно.", f"Simplify ${e}$ so that the answer has no angle $2x$, only $x$.", f"${v}$",
              [(f"${t}$", "wrong-formula", ("$x = 30^\\circ$ үед анхны илэрхийллийн утгатай жишээрэй. Таарахгүй байна.", "Compare with the original expression at $x = 30^\\circ$. They do not agree.")) for t in w], (f"${e} = {how}$.",) * 2,
              ("$\\cos 2x$-ийн гурван хэлбэрээс $1$-ийг устгах эсвэл үржигдэхүүн гаргах хэлбэрийг аваарай.", "Of the three forms of $\\cos 2x$, take the one that removes the $1$ or gives a common factor."), [z(a.replace("X", XV), b.replace("X", XV))])


@E.kind("multi-step", 3, [(3, 2, 1, -1, Q(2)), (2, -1, 1, 3, Q(-2)), (4, 3, 1, 1, Q(1, 2))])
def _(a, b, c, d, t):
    v = (a * t + b) / (c * t + d)
    term = lambda p, q: f"{'' if p == 1 else p}\\sin x {'+' if q > 0 else '-'} {'' if abs(q) == 1 else abs(q)}\\cos x"
    tt = lambda p, q: f"{'' if p == 1 else p}~x {'+' if q > 0 else '-'} {abs(q)}"
    e = F(term(a, b), term(c, d))
    return PT(f"$~x = {rat(t)}$ бол ${e}$ илэрхийллийн утгыг олоорой.", f"$~x = {rat(t)}$. Find the value of ${e}$.", m(v),
              [(m(Q(a + b, c + d)), "arith", ("Синус ба косинусыг хоёуланг нь ижил тоогоор сольжээ.", "The sine and the cosine were both replaced by the same number.")) if c + d else (m(Q(a, c) + Q(b, d)), "arith", ("Гишүүн бүрийг тусад нь хувааж болохгүй. Хүртвэр, хуваарийг бүхэлд нь $\\cos x$-т хуваана.", "The terms cannot be divided one by one. Divide the whole numerator and the whole denominator by $\\cos x$.")), (m((a + b * t) / (c + d * t)) if c + d * t else m(a + b * t), "swap", ("Тангенсыг синусын биш, косинусын оронд тавьжээ.", "The tangent was put in place of the cosine instead of the sine.")), (m(-v), "sign", ("Хүртвэр, хуваарийн тэмдгийг дахин шалгаарай.", "Check the signs of the numerator and the denominator again.")), (m(1 / v), "upside-down")],
              (f"Хүртвэр, хуваарийг $\\cos x$-т хуваавал ${F(tt(a, b), tt(c, d))} = {rat(v)}$.", f"Dividing the numerator and the denominator by $\\cos x$ gives ${F(tt(a, b), tt(c, d))} = {rat(v)}$."), ("Хүртвэр, хуваарийг $\\cos x$-т хуваагаарай.", "Divide the numerator and the denominator by $\\cos x$."),
              [z(f"({a}*sin(atan({t}))+({b})*cos(atan({t})))/({c}*sin(atan({t}))+({d})*cos(atan({t})))", v)])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Тригонометрийн тэгшитгэл", "Trigonometric equations"),
          ("Өгсөн завсар дахь бүх шийдийг $x = \\ldots,\\ \\ldots$ хэлбэрээр, өсөх дарааллаар таслалаар тусгаарлаж бичээрэй.", "Write all solutions in the given interval as $x = \\ldots,\\ \\ldots$, in increasing order, separated by commas."),
          ("Нэг функцтэй тэгшитгэлийн бүх шийдийг өгсөн завсарт олох.", "Find all solutions of an equation with one function in a given interval."),
          ("Функцийг тусгаарлаад, нэгж тойрог дээрх хоёр цэгийг олно.", "Isolate the function, then find both points on the unit circle."))
R2 = "0 \\le x < 2\\pi"
D3 = "0^\\circ \\le x < 360^\\circ"


@F_.kind("direct", 1, [("2\\sin x + \\sqrt{2} = 0", (5 * PI / 4, 7 * PI / 4), (PI / 4, 3 * PI / 4), (3 * PI / 4, 5 * PI / 4), "\\sin x = -\\frac{\\sqrt{2}}{2}", lambda x: 2 * math.sin(x) + math.sqrt(2), "2*sin(X)+sqrt(2)"),
                       ("2\\cos x + 1 = 0", (2 * PI / 3, 4 * PI / 3), (PI / 3, 5 * PI / 3), (PI / 3, 2 * PI / 3), "\\cos x = -\\frac{1}{2}", lambda x: 2 * math.cos(x) + 1, "2*cos(X)+1"),
                       ("\\sqrt{3}~x + 1 = 0", (5 * PI / 6, 11 * PI / 6), (PI / 6, 7 * PI / 6), (5 * PI / 6, 7 * PI / 6), "~x = -\\frac{1}{\\sqrt{3}}", lambda x: math.sqrt(3) * math.sin(x) + math.cos(x), "sqrt(3)*tan(X)+1")])
def _(e, s, w1, w2, iso, f, c):
    solutions(f, s)
    return PT(f"${R2}$ завсарт ${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$ for ${R2}$.", xs(s),
              [(xs(w1), "sign", ("Тусгаарлахад гарсан утга сөрөг. Тэмдгийг нь мартжээ.", "The value after isolating is negative. Its sign was forgotten.")), (xs(w2), "wrong-pair", ("Хоёр цэгийн нэг нь буруу мөчид байна.", "One of the two points is in the wrong quadrant.")), (xs(s[:1]), "lost-pair")],
              (f"${iso}$. {xs(s)}.",) * 2, ("Эхлээд тригонометрийн функцийг тусгаарлаарай.", "Isolate the trigonometric function first."), [z(c.replace("X", f"({sp.sstr(v)})"), 0) for v in s])


@F_.kind("figure", 1, [("cos", 120, 240, "-\\frac{1}{2}"), ("sin", 210, 330, "-\\frac{1}{2}"), ("cos", 30, 330, "\\frac{\\sqrt{3}}{2}")])
def _(f, a, b, v):
    o = "sin" if f == "cos" else "cos"
    neg = v[1:] if v[0] == "-" else "-" + v
    oth = "\\frac{1}{2}" if "3" in v else "-\\frac{\\sqrt{3}}{2}"
    r = 4
    pts = {"O": (0, 0), "l": (-4.6, 0), "r": (4.6, 0), "d": (0, -4.6), "u": (0, 4.6)}
    for k in range(12):
        pts[f"p{k}"] = (r * math.cos(math.radians(30 * k)), r * math.sin(math.radians(30 * k)))
    pts["A"], pts["B"] = pts[f"p{a // 30}"], pts[f"p{b // 30}"]
    fg = geo_fig(pts, [{"kind": "ray", "from": "l", "to": "r"}, {"kind": "ray", "from": "d", "to": "u"}, circle("O", r), *[seg("O", f"p{k}", dashed=True) for k in range(12) if k % 3], seg("O", "A", color="accent"), seg("O", "B", color="accent")], show=("A", "B"), height=200)
    ax = ("босоо", "vertical") if f == "cos" else ("хэвтээ", "horizontal")
    co_ = ("хэвтээ", "$x$ coordinate") if f == "cos" else ("босоо", "$y$ coordinate")
    return P(f"Нэгж тойргийг $12$ тэнцүү хэсэгт хуваажээ. Нэг эргэлтэд шийд нь яг $A$ ба $B$ цэгт харгалзах $\\{f} x = c$ хэлбэрийн тэгшитгэлийг бичээрэй.", f"The unit circle is cut into $12$ equal parts. Write the equation of the form $\\{f} x = c$ whose solutions in one turn are exactly the points $A$ and $B$.",
             f"$\\{f} x = {v}$", [(f"$\\{f} x = {neg}$", "sign", ("Цэгүүд тэнхлэгийн аль талд байгааг хараарай.", "Look at which side of the axis the points are on.")), (f"$\\{f} x = {oth}$", "wrong-formula", ("Онцгой өнцгийн $\\frac{1}{2}$ ба $\\frac{\\sqrt{3}}{2}$ утгыг сольжээ.", "The special values $\\frac{1}{2}$ and $\\frac{\\sqrt{3}}{2}$ are swapped.")), (f"$\\{o} x = {v}$", "other-function", (f"$A$ ба $B$-ийн $\\{o}$ утгууд өөр хоорондоо тэнцүү биш.", f"$A$ and $B$ do not have the same $\\{o}$."))],
             (f"$A$ нь ${dg(a)}$, $B$ нь ${dg(b)}$ өнцөгт байна. $\\{f} {dg(a)} = \\{f} {dg(b)} = {v}$.", f"$A$ is at ${dg(a)}$ and $B$ at ${dg(b)}$. $\\{f} {dg(a)} = \\{f} {dg(b)} = {v}$."), ("Нэг хэсэг нь хэдэн градус вэ?", "How many degrees is one part?"),
             [f"Eq({f}({a}*pi/180), {f}({b}*pi/180))", z(f"{f}({a}*pi/180)", {"-\\frac{1}{2}": "-1/2"}.get(v, "sqrt(3)/2"))], fig=fg)


@F_.kind("multi-step", 2, [("\\cos(x - 40^\\circ) = \\frac{1}{2}", (100, 340), "x - 40^\\circ = 60^\\circ", "x - 40^\\circ = -60^\\circ", [(20, 260), (100, 260)], lambda t: math.cos(t - math.radians(40)) - 0.5, "cos(X-2*pi/9)-1/2"),
                           ("\\sin(x + 10^\\circ) = \\frac{1}{2}", (20, 140), "x + 10^\\circ = 30^\\circ", "x + 10^\\circ = 150^\\circ", [(40, 160), (20, 160)], lambda t: math.sin(t + math.radians(10)) - 0.5, "sin(X+pi/18)-1/2"),
                           ("\\cos(x + 25^\\circ) = 0", (65, 245), "x + 25^\\circ = 90^\\circ", "x + 25^\\circ = 270^\\circ", [(115, 295), (65, 295)], lambda t: math.cos(t + math.radians(25)), "cos(X+5*pi/36)")])
def _(e, s, a1, a2, w, f, c):
    assert all(abs(f(math.radians(v))) < 1e-9 for v in s)
    solutions(f, [math.radians(v) for v in s])
    return P(f"${D3}$ завсарт ${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$ for ${D3}$.", xd(s),
             [(xd(w[0]), "sign", ("Тоог нөгөө тал руу шилжүүлэхэд тэмдэг нь эсрэгээр болно.", "The number changes its sign when it moves to the other side.")), (xd(w[1]), "wrong-pair", ("Хоёр дахь шийдийг орлуулж шалгаарай. Хосыг хаалтан дахь бүх өнцгөөр олно.", "Check the second solution by substituting. The pair is found for the whole angle in the brackets.")), (xd(s[:1]), "lost-pair")],
             (f"${a1}$ эсвэл ${a2}$. Завсарт оруулбал {xd(s)}.", f"${a1}$ or ${a2}$. In the given interval {xd(s)}."), ("Хаалтан дахь өнцгийг нэг үл мэдэгдэгч гэж үзээрэй.", "Treat the angle in the brackets as one unknown."), [z(c.replace("X", f"({v}*pi/180)"), 0) for v in s])


@F_.kind("find-the-mistake", 2, [(2, 30, "\\frac{1}{2}", 180), (3, 30, "\\frac{1}{2}", 120), (2, 60, "\\frac{\\sqrt{3}}{2}", 180)])
def _(n, r, v, hi):
    a, b = Q(r, n), Q(180 - r, n)
    f = lambda t: math.sin(n * t) - math.sin(math.radians(r))
    solutions(f, [math.radians(float(a)), math.radians(float(b))], math.radians(hi))
    return P(f"$0^\\circ \\le x < {dg(hi)}$ завсарт $\\sin {n}x = {v}$ тэгшитгэлийг бодохдоо Дорж ${n}x = {dg(r)}$-аас $x = {dg(a)}$, хосыг нь $180^\\circ - {dg(a)} = {dg(180-a)}$ гэжээ. Зөв хоёр шийдийг бичээрэй.",
             f"To solve $\\sin {n}x = {v}$ for $0^\\circ \\le x < {dg(hi)}$, Dorj got $x = {dg(a)}$ from ${n}x = {dg(r)}$ and took $180^\\circ - {dg(a)} = {dg(180-a)}$ as its pair. Write the two correct solutions.",
             xd((a, b)), [(xd((a, 180 - a)), "wrong-pair", (f"Энэ нь Доржийн хариу. Хосыг $x$-т биш, ${n}x$-т олно.", f"That is Dorj's answer. The pair belongs to ${n}x$, not to $x$.")), (xd((r, 180 - r)), "arith", (f"Эдгээр нь ${n}x$-ийн утга. {W(n, 'dat')} хуваах үлджээ.", f"Those are values of ${n}x$. They still have to be divided by ${n}$.")), (xd((a, a + 90)), "wrong-pair", ("Хоёр дахь утгыг орлуулж шалгаарай.", "Check the second value by substituting.")), (xd((a, 2 * a + b)), "wrong-pair", ("Хоёр дахь утгыг орлуулж шалгаарай.", "Check the second value by substituting."))],
             (f"${n}x = {dg(r)}$ эсвэл ${n}x = 180^\\circ - {dg(r)} = {dg(180-r)}$. {xd((a, b))}.", f"${n}x = {dg(r)}$ or ${n}x = 180^\\circ - {dg(r)} = {dg(180-r)}$. {xd((a, b))}."), (f"Синусын хосыг ${n}x$ өнцгөөр олоод, дараа нь хуваагаарай.", f"Find the pair for the angle ${n}x$ and only then divide."),
             [z(f"sin({n}*{q}*pi/180)", f"sin({r}*pi/180)") for q in (a, b)])


@F_.kind("figure", 2, [("sin", 3, Q(1, 2), 6, "2\\sin 3x = 1"), ("cos", 2, Q(-1), 2, "\\cos 2x = -1"), ("cos", 4, Q(1, 2), 8, "2\\cos 4x = 1")])
def _(f, n, h, v, e):
    fn = getattr(math, f)
    hs = float(h)
    tot = 0
    N = 7200
    g = lambda i: fn(n * 2 * math.pi * (i + 0.5) / N) - hs
    tot = sum(1 for i in range(N) if g(i) * g(i - 1) < 0) if abs(hs) < 1 else n
    assert tot == v
    per = 2 if abs(hs) < 1 else 1
    each = (f"Долгион бүр энэ өндрийг {'хоёр' if per == 2 else 'нэг'} удаа авна.", f"Each wave takes this height {'twice' if per == 2 else 'once'}.")
    return P(f"Зурагт $y = \\{f} x$ функцийн графикийг өгчээ. ${D3}$ завсарт ${e}$ тэгшитгэл хэдэн шийдтэй вэ?", f"The figure shows the graph of $y = \\{f} x$. How many solutions does ${e}$ have for ${D3}$?", f"${v}$",
             [(f"${per}$", "count", (f"Энэ нь зөвхөн нэг долгион дахь шийдийн тоо. Завсарт ${n}$ долгион багтана.", f"That is the number for one wave only. ${n}$ waves fit in the interval.")), (f"${2*v if per == 1 else v//2}$", "count", ("Нэг долгионд хэдэн шийд байгааг дахин тоолоорой.", "Count again how many solutions there are in one wave.")), (f"${v+1}$", "count", ("Завсрын $360^\\circ$ төгсгөл орохгүй. Бас захын цэг дээр шийд байхгүй.", "The end $360^\\circ$ is not included, and there is no solution at the ends anyway."))],
             (f"$0^\\circ$-аас $360^\\circ$ хүртэл $y = \\{f} {n}x$ функц ${n}$ бүтэн долгион хийнэ. {each[0]} Нийт ${n} \\cdot {per} = {v}$ шийд.", f"From $0^\\circ$ to $360^\\circ$ the function $y = \\{f} {n}x$ makes ${n}$ full waves. {each[1]} In all ${n} \\cdot {per} = {v}$ solutions."),
             (f"$y = \\{f} {n}x$ энэ завсарт хэдэн бүтэн долгион хийх вэ?", f"How many full waves does $y = \\{f} {n}x$ make in this interval?"), [f"Eq({n}*{per}, {v})", f"Abs({h}) <= 1"], fig=degs([fn], (-1, 1), 90, ys=0.5))


@F_.kind("recall", 2, [("-1", PI * Q(3, 4), PI / 4), ("\\sqrt{3}", PI / 3, PI / 6), ("-\\sqrt{3}", PI * Q(2, 3), PI * Q(5, 6))])
def _(t, s, w):
    k = lambda a, n="": f"$x = {L(a)} + {n}\\pi k$"
    return PT(f"$~x = {t}$ тэгшитгэлийн бүх шийдийг нэг томьёогоор бичээрэй. $k$ нь бүхэл тоо, эхний нэмэгдэхүүн нь $0$-ээс $\\pi$-ийн хооронд байг.", f"Write all solutions of $~x = {t}$ in one formula, where $k$ is an integer and the first term is between $0$ and $\\pi$.", k(s),
              [(k(s, 2), "lost-pair", ("Тангенс $2\\pi$ биш, $\\pi$ тутамд давтагдана.", "The tangent repeats every $\\pi$, not every $2\\pi$.")), (k(PI - s), "sign", ("Энэ өнцгийн тангенсын тэмдэг эсрэг байна. Мөчийг нь шалгаарай.", "The tangent of this angle has the opposite sign. Check the quadrant.")), (k(w if w != PI - s else PI / 6), "arith", (f"Энэ өнцгийн тангенс ${t}$ биш.", f"The tangent of this angle is not ${t}$."))],
              (f"$~{L(s)} = {t}$ бөгөөд тангенс $\\pi$ тутамд давтагдана.", f"$~{L(s)} = {t}$, and the tangent repeats every $\\pi$."), ("Тангенсын үе хэд вэ?", "What is the period of the tangent?"), [z(f"tan({sp.sstr(s)})", t.replace("\\sqrt{3}", "sqrt(3)")), z(f"tan({sp.sstr(s)}+pi)", t.replace("\\sqrt{3}", "sqrt(3)"))])


@F_.kind("reverse", 3, [("4\\sin x = a + 1", 4, 1, -1), ("3\\cos x = a - 2", 3, 1, 2), ("2\\sin x = 3 - a", 2, -1, 3)])
def _(e, n, s, c):
    a, b = sorted((n * s + c, -n * s + c))
    pr = lambda *t: "$a = " + ",\\ ".join(str(v) for v in sorted(t)) + "$"
    f = "cos" if "cos" in e else "sin"
    rhs = e.split(" = ")[1]
    return P(f"${R2}$ завсарт ${e}$ тэгшитгэл яг нэг шийдтэй байх $a$-ийн бүх утгыг олоорой.", f"Find all values of $a$ for which ${e}$ has exactly one solution for ${R2}$.", pr(a, b),
             [(pr(n * s + c), "lost-branch", (f"$\\{f} x = -1$ үед бас ганц шийд гарна." , f"$\\{f} x = -1$ also has just one solution.")), (pr(-a, -b), "sign", (f"${rhs} = \\pm {n}$ тэгшитгэлүүдийг дахин бодоорой.", f"Solve ${rhs} = \\pm {n}$ again.")), (pr(1 * s + c, -1 * s + c), "arith", (f"Тэгшитгэлийн зүүн талд ${n}\\{f} x$ байгаа. ${rhs} = \\pm {n}$ байх ёстой.", f"The left side is ${n}\\{f} x$, so ${rhs}$ has to be $\\pm {n}$."))],
             (f"Нэг эргэлтэд $\\{f} x$ зөвхөн $1$ ба $-1$ утгыг яг нэг удаа авна. ${rhs} = {n}$ эсвэл ${rhs} = -{n}$, эндээс {pr(a, b)}.", f"In one turn $\\{f} x$ takes only the values $1$ and $-1$ exactly once. ${rhs} = {n}$ or ${rhs} = -{n}$, so {pr(a, b)}."),
             (f"$\\{f} x$ ямар утгыг нэг эргэлтэд ганц удаа авах вэ?", f"What values does $\\{f} x$ take only once in a turn?"), [f"Eq(Abs(({rhs.replace('a', '(' + str(v) + ')')})), {n})" for v in (a, b)])


# ---------------------------------------------------------------- G
G_ = Part("G", 3, ("Квадрат төрлийн ба холимог тэгшитгэл", "Quadratic and mixed equations"),
          (f"$0 \\le x < 2\\pi$ завсар дахь бүх шийдийг $x = \\ldots,\\ \\ldots$ хэлбэрээр өсөх дарааллаар бичээрэй.", "Write all solutions with $0 \\le x < 2\\pi$ as $x = \\ldots,\\ \\ldots$ in increasing order."),
          ("Тэгшитгэлийг нэг функцэд шилжүүлж, үржигдэхүүн болгон задлаад бодох.", "Turn the equation into one function, factor it and solve."),
          ("Орлуулга хийж задлаад, утга бүрийн цэгүүдийг тойрог дээр олно. $[-1,\\ 1]$-ээс гадуурх утгыг хаяна.", "Substitute and factor, then find the points for each value. Drop values outside $[-1,\\ 1]$."))


def esol(e):
    return f"${R2}$ завсарт ${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$ for ${R2}$."


@G_.kind("direct", 2, [("2\\cos^2 x + \\cos x - 1 = 0", (PI / 3, PI, 5 * PI / 3), "(2\\cos x - 1)(\\cos x + 1) = 0", "\\cos x = \\frac{1}{2}", "\\cos x = -1", (PI / 3, 5 * PI / 3), (0, 2 * PI / 3, 4 * PI / 3), lambda x: 2 * math.cos(x) ** 2 + math.cos(x) - 1, "2*cos(X)**2+cos(X)-1"),
                       ("2\\sin^2 x + 3\\sin x + 1 = 0", (7 * PI / 6, 3 * PI / 2, 11 * PI / 6), "(2\\sin x + 1)(\\sin x + 1) = 0", "\\sin x = -\\frac{1}{2}", "\\sin x = -1", (7 * PI / 6, 11 * PI / 6), (PI / 6, PI / 2, 5 * PI / 6), lambda x: 2 * math.sin(x) ** 2 + 3 * math.sin(x) + 1, "2*sin(X)**2+3*sin(X)+1"),
                       ("~2x - \\sqrt{3}~x = 0", (0, PI / 3, PI, 4 * PI / 3), "~x(~x - \\sqrt{3}) = 0", "~x = 0", "~x = \\sqrt{3}", (PI / 3, 4 * PI / 3), (0, 2 * PI / 3, PI, 5 * PI / 3), lambda x: math.sin(x) * (math.sin(x) - math.sqrt(3) * math.cos(x)), "tan(X)**2-sqrt(3)*tan(X)")])
def _(e, s, fac, a, b, w1, w2, f, c):
    solutions(f, s)
    q = esol(e)
    return PT(*q, xs(s), [(xs(w1), "lost-branch"), (xs(w2), "sign", ("Үржигдэхүүнүүдээс гарах утгын тэмдгийг шалгаарай.", "Check the signs of the values that the factors give.")), (xs(s[:1]), "lost-pair", ("Нэг эргэлтэд өөр шийд олон бий.", "There are several more solutions in one turn."))],
              (f"${fac}$. ${a}$ эсвэл ${b}$. {xs(s)}.", f"${fac}$. ${a}$ or ${b}$. {xs(s)}."), ("Тригонометрийн функцийг $u$ гэж тэмдэглээд задлаарай.", "Call the trigonometric function $u$ and factor."), [z(c.replace("X", f"({sp.sstr(sp.sympify(v))})"), 0) for v in s])


@G_.kind("find-the-mistake", 2, [("2\\sin x\\cos x = \\cos x", "\\cos x", "\\sin x = \\frac{1}{2}", (PI / 6, 5 * PI / 6), (PI / 2, 3 * PI / 2), (0, PI), lambda x: math.cos(x) * (2 * math.sin(x) - 1), "2*sin(X)*cos(X)-cos(X)"),
                                 ("2\\sin x\\cos x = \\sqrt{3}\\sin x", "\\sin x", "\\cos x = \\frac{\\sqrt{3}}{2}", (PI / 6, 11 * PI / 6), (0, PI), (PI / 2, 3 * PI / 2), lambda x: math.sin(x) * (2 * math.cos(x) - math.sqrt(3)), "2*sin(X)*cos(X)-sqrt(3)*sin(X)"),
                                 ("\\sin^2 x = \\sin x\\cos x", "\\sin x", "\\sin x = \\cos x", (PI / 4, 5 * PI / 4), (0, PI), (PI / 2, 3 * PI / 2), lambda x: math.sin(x) * (math.sin(x) - math.cos(x)), "sin(X)**2-sin(X)*cos(X)")])
def _(e, d, r, got, lost, w, f, c):
    solutions(f, list(got) + list(lost))
    return P(f"Ану ${e}$ тэгшитгэлийн хоёр талыг ${d}$-т хувааж, ${r}$ гэж аваад, ${R2}$ завсарт {xs(got)} шийдийг олжээ. Анугийн алдсан шийдүүдийг бичээрэй.", f"Anu divided both sides of ${e}$ by ${d}$, got ${r}$ and found {xs(got)} for ${R2}$. Write the solutions that Anu lost.",
             xs(lost), [(xs(w), "other-function", (f"Эдгээр цэгт ${d}$ нь $0$ биш.", f"At these points ${d}$ is not $0$.")), (xs(lost[:1]), "lost-pair"), (xs(got), "extra", ("Эдгээрийг Ану аль хэдийн олсон.", "Anu has already found these."))],
             (f"${d} = 0$ байж болох тул ${d}$-т хувааж болохгүй. ${d} = 0$ үед хоёр тал хоёулаа $0$. {xs(lost)}.", f"${d}$ can be $0$, so dividing by it is not allowed. When ${d} = 0$ both sides are $0$. {xs(lost)}."), (f"${d} = 0$ үед анхны тэгшитгэл биелэх үү?", f"Does the original equation hold when ${d} = 0$?"), [z(c.replace("X", f"({sp.sstr(sp.sympify(v))})"), 0) for v in lost])


@G_.kind("figure", 2, [((-1, 0), 1, 3), ((1, 3), 1, 1), ((0, 2), -1, 2)])
def _(r, a, n):
    p = lambda u: a * (u - r[0]) * (u - r[1])
    cnt = {-1: 1, 0: 2, 1: 1}
    ins = [t for t in r if abs(t) <= 1]
    assert sum(cnt[t] for t in ins) == n
    out = [t for t in r if abs(t) > 1]
    y = (-3, 3)
    parts_mn = ", ".join(f"$\\sin x = {t}$ тэгшитгэл ${cnt[t]}$ шийдтэй" for t in ins)
    parts_en = " and ".join(f"$\\sin x = {t}$ has ${cnt[t]}$ solution{'s' if cnt[t] > 1 else ''}" for t in ins)
    extra = (f" $\\sin x = {out[0]}$ шийдгүй.", f" $\\sin x = {out[0]}$ has none.") if out else ("", "")
    return P(f"Зурагт $y = p(u)$ квадрат функцийн графикийг өгчээ. Хэвтээ тэнхлэг дээр $u$-г тэмдэглэв. ${R2}$ завсарт $p(\\sin x) = 0$ тэгшитгэл хэдэн шийдтэй вэ?", f"The figure shows the graph of a quadratic function $y = p(u)$, with $u$ on the horizontal axis. How many solutions does $p(\\sin x) = 0$ have for ${R2}$?",
             f"${n}$", [(f"${k}$", "count", ("$p(u) = 0$ болох $u$ бүрт $\\sin x = u$ хэдэн шийдтэйг нэгж тойрог дээр тоолоорой.", "For every $u$ with $p(u) = 0$ count the solutions of $\\sin x = u$ on the unit circle.")) for k in (2, 4, 1, 3, 0) if k != n],
             (f"График $u$ тэнхлэгийг $u = {r[0]}$, $u = {r[1]}$ цэгт огтолно. {parts_mn}.{extra[0]} Нийт ${n}$.", f"The graph meets the $u$-axis at $u = {r[0]}$ and $u = {r[1]}$. {parts_en}.{extra[1]} In all ${n}$."),
             ("Графикаас $p(u) = 0$ байх $u$-г уншаарай.", "Read from the graph where $p(u) = 0$."), [f"Eq({'+'.join(str(cnt[t]) for t in ins)}, {n})"] + [f"Abs({t}) > 1" for t in out], fig=plane(x=(-3, 4), y=y, xLabel="u", yLabel="y", paths=curve(p, (-3, 4), y)))


@G_.kind("multi-step", 3, [("2\\sin^2 x + 3\\cos x = 3", (0, PI / 3, 5 * PI / 3), "2\\cos^2 x - 3\\cos x + 1 = 0", ("$\\cos x = 1$ эсвэл $\\cos x = \\frac{1}{2}$", "$\\cos x = 1$ or $\\cos x = \\frac{1}{2}$"), (PI / 3, 5 * PI / 3), (0, PI / 6, 11 * PI / 6), lambda x: 2 * math.sin(x) ** 2 + 3 * math.cos(x) - 3, "2*sin(X)**2+3*cos(X)-3"),
                           ("2\\cos^2 x - 5\\sin x + 1 = 0", (PI / 6, 5 * PI / 6), "2\\sin^2 x + 5\\sin x - 3 = 0", ("$\\sin x = \\frac{1}{2}$. $\\sin x = -3$ боломжгүй", "$\\sin x = \\frac{1}{2}$. $\\sin x = -3$ is impossible"), (PI / 6, 11 * PI / 6), (7 * PI / 6, 11 * PI / 6), lambda x: 2 * math.cos(x) ** 2 - 5 * math.sin(x) + 1, "2*cos(X)**2-5*sin(X)+1"),
                           ("4\\sin^2 x + 4\\cos x = 5", (PI / 3, 5 * PI / 3), "4\\cos^2 x - 4\\cos x + 1 = 0", ("$(2\\cos x - 1)^2 = 0$, $\\cos x = \\frac{1}{2}$",) * 2, (PI / 3, 2 * PI / 3), (2 * PI / 3, 4 * PI / 3), lambda x: 4 * math.sin(x) ** 2 + 4 * math.cos(x) - 5, "4*sin(X)**2+4*cos(X)-5")])
def _(e, s, one, val, w1, w2, f, c):
    assert all(abs(f(float(v))) < 1e-9 for v in s)
    solutions(f, s)
    q = esol(e)
    return P(*q, xs(s), [(xs(w1), "wrong-pair", ("$\\cos x = 1$ утгаас гарах шийдийг орхижээ.", "The solution that comes from $\\cos x = 1$ was left out.") if len(s) == 3 else WHY["wrong-pair"]), (xs(w2), "arith", ("Эдгээрийг анхны тэгшитгэлд орлуулж шалгаарай. Дунд нь тэгшитгэлийг хангахгүй утга байна.", "Substitute these into the original equation. They do not all satisfy it.")), (xs(s[:1]), "lost-pair", ("Өөр шийд бас бий.", "There are other solutions too."))],
             (f"Нэг функцэд шилжүүлбэл ${one}$. {val[0]}. {xs(s)}.", f"In one function: ${one}$. {val[1]}. {xs(s)}."), ("Квадраттай гишүүнийг Пифагорын адилтгалаар солиорой.", "Replace the squared term with the Pythagorean identity."), [z(c.replace("X", f"({sp.sstr(sp.sympify(v))})"), 0) for v in s])


@G_.kind("multi-step", 3, [("\\cos 2x = \\sin x", (PI / 6, 5 * PI / 6, 3 * PI / 2), "2\\sin^2 x + \\sin x - 1 = 0", ("$\\sin x = \\frac{1}{2}$ эсвэл $\\sin x = -1$", "$\\sin x = \\frac{1}{2}$ or $\\sin x = -1$"), (PI / 6, 5 * PI / 6), (PI / 2, 7 * PI / 6, 11 * PI / 6), lambda x: math.cos(2 * x) - math.sin(x), "cos(2*X)-sin(X)"),
                           ("\\cos 2x + \\cos x = 0", (PI / 3, PI, 5 * PI / 3), "2\\cos^2 x + \\cos x - 1 = 0", ("$\\cos x = \\frac{1}{2}$ эсвэл $\\cos x = -1$", "$\\cos x = \\frac{1}{2}$ or $\\cos x = -1$"), (PI / 3, 5 * PI / 3), (0, 2 * PI / 3, 4 * PI / 3), lambda x: math.cos(2 * x) + math.cos(x), "cos(2*X)+cos(X)"),
                           ("\\sin 2x = \\sqrt{2}\\cos x", (PI / 4, PI / 2, 3 * PI / 4, 3 * PI / 2), "\\cos x(2\\sin x - \\sqrt{2}) = 0", ("$\\cos x = 0$ эсвэл $\\sin x = \\frac{\\sqrt{2}}{2}$", "$\\cos x = 0$ or $\\sin x = \\frac{\\sqrt{2}}{2}$"), (PI / 4, 3 * PI / 4), (0, PI / 4, 3 * PI / 4, PI), lambda x: math.sin(2 * x) - math.sqrt(2) * math.cos(x), "sin(2*X)-sqrt(2)*cos(X)")])
def _(e, s, one, val, w1, w2, f, c):
    assert all(abs(f(float(v))) < 1e-9 for v in s)
    solutions(f, s)
    q = esol(e)
    return P(*q, xs(s), [(xs(w1), "lost-branch"), (xs(w2), "arith", ("Эдгээрийг анхны тэгшитгэлд орлуулж шалгаарай. Дунд нь тэгшитгэлийг хангахгүй утга байна.", "Substitute these into the original equation. They do not all satisfy it.")), (xs(s[:1]), "lost-pair", ("Өөр шийд бас бий.", "There are other solutions too."))],
             (f"Давхар өнцгийн томьёогоор ${one}$. {val[0]}. {xs(s)}.", f"By a double-angle formula ${one}$. {val[1]}. {xs(s)}."), ("$2x$ өнцгийг $x$ өнцгөөр солиорой.", "Replace the angle $2x$ by the angle $x$."), [z(c.replace("X", f"({sp.sstr(sp.sympify(v))})"), 0) for v in s])


@G_.kind("multi-step", 3, [("\\sqrt{3}\\sin x = \\cos x", (PI / 6, 7 * PI / 6), "~x = \\frac{1}{\\sqrt{3}}", (PI / 3, 4 * PI / 3), (PI / 6, 5 * PI / 6), lambda x: math.sqrt(3) * math.sin(x) - math.cos(x), "sqrt(3)*sin(X)-cos(X)"),
                           ("\\sin x + \\cos x = 0", (3 * PI / 4, 7 * PI / 4), "~x = -1", (PI / 4, 5 * PI / 4), (3 * PI / 4, 5 * PI / 4), lambda x: math.sin(x) + math.cos(x), "sin(X)+cos(X)"),
                           ("\\sin^2 x = 3\\cos^2 x", (PI / 3, 2 * PI / 3, 4 * PI / 3, 5 * PI / 3), "~x = \\pm\\sqrt{3}", (PI / 3, 4 * PI / 3), (PI / 6, 5 * PI / 6, 7 * PI / 6, 11 * PI / 6), lambda x: math.sin(x) ** 2 - 3 * math.cos(x) ** 2, "sin(X)**2-3*cos(X)**2")])
def _(e, s, one, w1, w2, f, c):
    assert all(abs(f(float(v))) < 1e-9 for v in s)
    solutions(f, s)
    q = esol(e)
    fb = (f"Хуваахад ${one}$ болно. Энэ утгатай бүх цэгийг олоорой.", f"Dividing gives ${one}$. Find all the points with this value.")
    return PT(*q, xs(s), [(xs(w1), "arith", fb), (xs(w2), "wrong-pair", fb), (xs(s[:1]), "lost-pair", ("Тангенс $\\pi$ тутамд давтагдана.", "The tangent repeats every $\\pi$."))],
              (f"$\\cos x = 0$ бол $\\sin x = \\pm 1$ тул биелэхгүй. Иймд $\\cos x$-т хувааж болно: ${one}$. {xs(s)}.", f"If $\\cos x = 0$ then $\\sin x = \\pm 1$ and the equation fails, so dividing by $\\cos x$ is safe: ${one}$. {xs(s)}."),
              ("Энд $\\cos x$ тэг байж чадах уу? Чадахгүй бол хоёр талыг хувааж болно.", "Can $\\cos x$ be zero here? If not, both sides may be divided."), [z(c.replace("X", f"({sp.sstr(v)})"), 0) for v in s])


@G_.kind("reverse", 3, [("2\\cos^2 x + a\\cos x + 1 = 0", PI / 3, -3, (0, 5 * PI / 3), ("$\\cos x = \\frac{1}{2}$ эсвэл $\\cos x = 1$", "$\\cos x = \\frac{1}{2}$ or $\\cos x = 1$"), (2 * PI / 3, PI), lambda x: 2 * math.cos(x) ** 2 - 3 * math.cos(x) + 1, "2*cos(X)**2-3*cos(X)+1"),
                        ("2\\sin^2 x + a\\sin x + 1 = 0", PI / 6, -3, (PI / 2, 5 * PI / 6), ("$\\sin x = \\frac{1}{2}$ эсвэл $\\sin x = 1$", "$\\sin x = \\frac{1}{2}$ or $\\sin x = 1$"), (7 * PI / 6, 3 * PI / 2), lambda x: 2 * math.sin(x) ** 2 - 3 * math.sin(x) + 1, "2*sin(X)**2-3*sin(X)+1"),
                        ("2\\cos^2 x + a\\cos x - 1 = 0", 2 * PI / 3, -1, (0, 4 * PI / 3), ("$\\cos x = -\\frac{1}{2}$ эсвэл $\\cos x = 1$", "$\\cos x = -\\frac{1}{2}$ or $\\cos x = 1$"), (PI / 3, PI), lambda x: 2 * math.cos(x) ** 2 - math.cos(x) - 1, "2*cos(X)**2-cos(X)-1")])
def _(e, x0, a, oth, val, w, f, c):
    solutions(f, (x0, *oth))
    return P(f"${e}$ тэгшитгэлийн нэг шийд $x = {L(x0)}$. ${R2}$ завсар дахь бусад шийдийг бүгдийг олоорой.", f"One solution of ${e}$ is $x = {L(x0)}$. Find all the other solutions for ${R2}$.", xs(oth),
             [(xs(oth[1:]), "lost-branch"), (xs(oth[:1]), "lost-pair", ("Өгсөн шийдтэй ижил утгатай хоёр дахь цэгийг орхижээ.", "The second point with the same value as the given solution was left out.")), (xs(w), "sign", ("$a$-г олохдоо тэмдэг дээр алдсан байж магадгүй. Орлуулж шалгаарай.", "Perhaps the sign of $a$ is wrong. Check by substituting."))],
             (f"$x = {L(x0)}$-г орлуулбал $a = {a}$. Тэгшитгэлээс {val[0]}. Бусад шийд нь {xs(oth)}.", f"Substituting $x = {L(x0)}$ gives $a = {a}$. The equation gives {val[1]}. The other solutions are {xs(oth)}."), ("Мэдэгдэж буй шийдийг орлуулж эхлээд $a$-г олоорой.", "Substitute the known solution to find $a$ first."), [z(c.replace("X", f"({sp.sstr(sp.sympify(v))})"), 0) for v in (x0, *oth)])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Хэрэглээ ба холимог бодлого", "Applications and mixed problems"),
         ("Адилтгалыг гурвалжин, график, хөдөлгөөний бодлогод хэрэглэнэ.", "Use identities with triangles, graphs and motion."),
         ("Нөхцөлөөс тригонометрийн илэрхийлэл зохиож, хялбарчилж, бодох.", "Build a trigonometric expression from the situation, simplify it and solve."),
         ("Зургаас өнцгүүдийг нэрлээд, асуусан зүйлээ тэр өнцгүүдээр илэрхийлнэ.", "Name the angles in the drawing and express what is asked with them."))


@H.kind("figure", 2, [((3, 4, 5), (12, 5, 13)), ((8, 15, 17), (4, 3, 5)), ((4, 3, 5), (4, 3, 5))])
def _(a, b):
    ca, sa, cb, sb = Q(a[0], a[2]), Q(a[1], a[2]), Q(b[0], b[2]), Q(b[1], b[2])
    v = sa * sb - ca * cb
    A_, B_ = math.acos(float(ca)), math.acos(float(cb))
    tC = math.pi - A_ - B_
    assert tC > 0.2
    AC = 6 * math.sin(B_) / math.sin(tC)
    fg = geo_fig({"A": (0, 0), "B": (6, 0), "C": (AC * math.cos(A_), AC * math.sin(A_))}, [seg("A", "B"), seg("B", "C"), seg("C", "A"), ang("A", "B", "C", "α"), ang("B", "C", "A", "β"), ang("C", "A", "B", "γ")], show=("A", "B", "C"), height=170)
    return P(f"$ABC$ гурвалжны $\\alpha$, $\\beta$, $\\gamma$ өнцгийг зурагт тэмдэглэв. $\\cos\\alpha = {rat(ca)}$, $\\cos\\beta = {rat(cb)}$ бол $\\cos\\gamma$-г олоорой.", f"The angles $\\alpha$, $\\beta$, $\\gamma$ of triangle $ABC$ are marked in the figure. $\\cos\\alpha = {rat(ca)}$ and $\\cos\\beta = {rat(cb)}$. Find $\\cos\\gamma$.",
             m(v), [(m(-v), "sign", ("Энэ нь $\\cos(\\alpha + \\beta)$. $\\gamma = 180^\\circ - (\\alpha + \\beta)$ тул тэмдэг нь эсрэг.", "That is $\\cos(\\alpha + \\beta)$. Since $\\gamma = 180^\\circ - (\\alpha + \\beta)$, the sign is opposite.")), (m(sa * cb + ca * sb), "wrong-formula", ("Энэ нь $\\sin\\gamma$.", "That is $\\sin\\gamma$.")), (m(sa * sb + ca * cb), "middle-sign", ("Энэ нь $\\cos(\\alpha - \\beta)$.", "That is $\\cos(\\alpha - \\beta)$."))],
             (f"$\\sin\\alpha = {rat(sa)}$, $\\sin\\beta = {rat(sb)}$. $\\cos\\gamma = -\\cos(\\alpha + \\beta) = {rat(sa)} \\cdot {rat(sb)} - {rat(ca)} \\cdot {rat(cb)} = {rat(v)}$.",) * 2, ("$\\gamma$-г $\\alpha$ ба $\\beta$-гаар илэрхийлээрэй.", "Write $\\gamma$ with $\\alpha$ and $\\beta$."),
             [z(f"cos(pi-acos({ca})-acos({cb}))", v)], fig=fg)


@H.kind("modelling", 2, [("20", 30, ), ("20\\sqrt{2}", 45), ("20\\sqrt{3}", 60)])
def _(d, r):
    a, b = Q(r, 2), Q(180 - r, 2)
    pr = lambda p, q: f"${dg(p)}$, ${dg(q)}$"
    v = {30: "\\frac{1}{2}", 45: "\\frac{\\sqrt{2}}{2}", 60: "\\frac{\\sqrt{3}}{2}"}[r]
    return P(f"Бөмбөгийг $20$ м/с хурдтай, хэвтээ чиглэлээс дээш $\\theta$ өнцгөөр өшиглөхөд, агаарын эсэргүүцлийг тооцохгүй бол ойролцоогоор $40\\sin 2\\theta$ метр зайд газардана. Энэ томьёогоор ${d}$ метрт газардуулах хоёр хурц өнцгийг градусаар олоорой.",
             f"A ball is kicked at $20$ m/s at an angle $\\theta$ above the horizontal. Ignoring air resistance, it lands about $40\\sin 2\\theta$ metres away. By this formula, find, in degrees, the two acute angles for which it lands ${d}$ metres away.",
             pr(a, b), [(pr(r, 180 - r), "arith", ("Эдгээр нь $2\\theta$-гийн утга. $2$-т хуваах үлджээ.", "Those are values of $2\\theta$. They still have to be halved.")), (pr(a, 180 - a), "wrong-pair", ("Хоёр дахь нь хурц өнцөг биш. Хосыг $2\\theta$-д олно.", "The second one is not acute. The pair is found for $2\\theta$.")), (f"${dg(a)}$", "lost-pair", ("Хоёр дахь өнцгийг орхижээ.", "The second angle was left out."))],
             (f"$40\\sin 2\\theta = {d}$, $\\sin 2\\theta = {v}$. $2\\theta = {dg(r)}$ эсвэл $2\\theta = {dg(180-r)}$. $\\theta = {dg(a)}$ эсвэл $\\theta = {dg(b)}$.", f"$40\\sin 2\\theta = {d}$, so $\\sin 2\\theta = {v}$. $2\\theta = {dg(r)}$ or $2\\theta = {dg(180-r)}$. $\\theta = {dg(a)}$ or $\\theta = {dg(b)}$."),
             ("$\\sin 2\\theta$-гийн утгыг олоод, $2\\theta$-д хоёр боломж бичээрэй.", "Find $\\sin 2\\theta$ and write both possibilities for $2\\theta$."), [z(f"40*sin(2*{q}*pi/180)", d.replace("\\sqrt{", "*sqrt(").replace("}", ")")) for q in (a, b)])


@H.kind("explain", 2, [("6\\sin x\\cos x", 3, "3\\sin 2x", [6, 1, 12], "6*sin(pi/4)*cos(pi/4)", lambda x: 6 * math.sin(x) * math.cos(x)), ("(\\sin x + \\cos x)^2", 2, "1 + \\sin 2x", [1, 4, 3], "(sin(pi/4)+cos(pi/4))**2", lambda x: (math.sin(x) + math.cos(x)) ** 2), ("5 - 4\\sin x\\cos x", 7, "5 - 2\\sin 2x", [9, 5, 3], "5-4*sin(3*pi/4)*cos(3*pi/4)", lambda x: 5 - 4 * math.sin(x) * math.cos(x))])
def _(e, v, s, w, c, f):
    assert abs(max(f(math.radians(t / 2)) for t in range(720)) - v) < 1e-9
    return P(f"$x$ дурын өнцөг байхад ${e}$ илэрхийллийн хамгийн их утгыг олоорой.", f"Find the greatest value of ${e}$ when $x$ can be any angle.", f"${v}$",
             [(f"${t}$", "arith", (f"Илэрхийлэл ${s}$-тэй тэнцүү. $\\sin 2x$ нь $-1$-ээс $1$ хүртэл утга авна.", f"The expression equals ${s}$, and $\\sin 2x$ takes values from $-1$ to $1$.")) for t in w],
             (f"${e} = {s}$. $-1 \\le \\sin 2x \\le 1$ тул хамгийн их утга ${v}$.", f"${e} = {s}$. Since $-1 \\le \\sin 2x \\le 1$, the greatest value is ${v}$."), ("Синус ба косинус зэрэг $1$ болохгүй. Ганц функц болгоорой.", "Sine and cosine are never $1$ together. Turn it into one function."), [z(c, v)])


@H.kind("figure", 3, [(6, 15), (10, 60), (4, 22.5)])
def _(R, d):
    v = sp.nsimplify(R * R * sp.sin(2 * sp.Rational(d) * PI / 180))
    t = math.radians(d)
    x, y = 4 * math.cos(t), 4 * math.sin(t)
    fg = geo_fig({"O": (0, 0), "l": (-4, 0), "r": (4, 0), "A": (x, 0), "B": (x, y), "C": (-x, y), "D": (-x, 0)}, [arc("O", 4, 0, 180), seg("l", "r"), polygon("A", "B", "C", "D", fill=True), seg("O", "B"), ang("O", "A", "B", "θ")], show=("O", "B"), height=170)
    return P(f"Радиус нь ${R}$ см хагас дугуйд тэгш өнцөгтийг зурагт үзүүлснээр багтаажээ. $\\theta = {dg(d)}$ бол тэгш өнцөгтийн талбайг яг утгаар олоорой.", f"A rectangle is drawn inside a half-disc of radius ${R}$ cm as in the figure. Find its exact area when $\\theta = {dg(d)}$.",
             (f"${L(v)}$ см²", f"${L(v)}$ cm²"), [((f"${L(v/2)}$ см²", f"${L(v/2)}$ cm²"), "arith", (f"Суурь нь ${R}\\cos\\theta$ биш, ${2*R}\\cos\\theta$.", f"The base is ${2*R}\\cos\\theta$, not ${R}\\cos\\theta$.")), ((f"${L(2*v)}$ см²", f"${L(2*v)}$ cm²"), "arith", ("$2\\sin\\theta\\cos\\theta$ нь $\\sin 2\\theta$, $2\\sin 2\\theta$ биш.", "$2\\sin\\theta\\cos\\theta$ is $\\sin 2\\theta$, not $2\\sin 2\\theta$.")), ((f"${2*R*R}$ см²", f"${2*R*R}$ cm²"), "arith", (f"Энэ нь хагас дугуйг бүхэлд нь багтаах, талууд нь ${2*R}$ ба ${R}$ см байх тэгш өнцөгтийн талбай.", f"That is the area of the box with sides ${2*R}$ and ${R}$ cm around the whole half-disc."))],
             (f"Суурь $2 \\cdot {R}\\cos\\theta$, өндөр ${R}\\sin\\theta$. Талбай ${R*R} \\cdot 2\\sin\\theta\\cos\\theta = {R*R}\\sin 2\\theta = {R*R}\\sin {dg(2*Q(d))} = {L(v)}$ см².", f"The base is $2 \\cdot {R}\\cos\\theta$ and the height ${R}\\sin\\theta$. The area is ${R*R} \\cdot 2\\sin\\theta\\cos\\theta = {R*R}\\sin 2\\theta = {R*R}\\sin {dg(2*Q(d))} = {L(v)}$ cm²."),
             ("$B$ цэгийн координатыг $\\theta$-гаар бичээрэй.", "Write the coordinates of $B$ with $\\theta$."), [z(f"2*{R}*cos({sp.Rational(d)}*pi/180)*{R}*sin({sp.Rational(d)}*pi/180)", sp.sstr(v))], fig=fg)


@H.kind("figure", 3, [(12, 5, 9), (12, 5, 16), (15, 8, 20)])
def _(b, d, h):
    p, q = int(sp.sqrt(b * b + d * d)), int(sp.sqrt(b * b + h * h))
    assert p * p == b * b + d * d and q * q == b * b + h * h
    v = Q(h * b - d * b, p * q)
    k = 5 / max(b, h)
    fg = geo_fig({"A": (0, 0), "C": (b * k, 0), "D": (b * k, d * k), "B": (b * k, h * k)}, [seg("A", "C", str(b)), seg("C", "D", str(d)), seg("D", "B", str(h - d)), seg("A", "D"), seg("A", "B"), ang("A", "D", "B", "φ"), ang("C", "A", "B", right=True)], show=("A", "B", "C", "D"), height=190)
    return P(f"Зурагт $AC = {b}$, $CD = {d}$, $DB = {h-d}$, $C$ нь тэгш өнцөг. $\\varphi = \\angle DAB$ бол $\\sin\\varphi$-г олоорой.", f"In the figure $AC = {b}$, $CD = {d}$, $DB = {h-d}$ and the angle at $C$ is a right angle. Find $\\sin\\varphi$, where $\\varphi = \\angle DAB$.",
             m(v), [(m(Q(h, q) - Q(d, p)) if Q(h, q) != Q(d, p) + v else m(Q(h, q)), "distributed", ("$\\sin(\\alpha - \\beta)$ нь $\\sin\\alpha - \\sin\\beta$ биш.", "$\\sin(\\alpha - \\beta)$ is not $\\sin\\alpha - \\sin\\beta$.")), (m(Q(h * b + d * b, p * q)), "middle-sign", ("Энэ нь хоёр өнцгийн нийлбэрийн синус.", "That is the sine of the sum of the two angles.")), (m(Q(b * b + h * d, p * q)), "wrong-formula", ("Энэ нь $\\cos\\varphi$.", "That is $\\cos\\varphi$."))],
             (f"$AD = {p}$, $AB = {q}$. $\\angle CAB = \\alpha$, $\\angle CAD = \\beta$ гэвэл $\\sin(\\alpha - \\beta) = {F(h, q)} \\cdot {F(b, p)} - {F(b, q)} \\cdot {F(d, p)} = {rat(v)}$.", f"$AD = {p}$, $AB = {q}$. With $\\angle CAB = \\alpha$ and $\\angle CAD = \\beta$, $\\sin(\\alpha - \\beta) = {F(h, q)} \\cdot {F(b, p)} - {F(b, q)} \\cdot {F(d, p)} = {rat(v)}$."),
             ("$\\varphi$ нь $CAB$ ба $CAD$ өнцгийн ялгавар.", "$\\varphi$ is the difference of the angles $CAB$ and $CAD$."), [z(f"sin(atan(Rational({h},{b}))-atan(Rational({d},{b})))", v)], fig=fg)


@H.kind("figure", 3, [(Q(1, 2), 35), (Q(1, 3), 40), (Q(1, 5), 65)])
def _(t, d):
    s2 = 2 * t / (1 + t * t)
    h = d * s2
    assert h.q == 1
    c2 = (1 - t * t) / (1 + t * t)
    L_ = d + d * c2
    k = 8 / float(L_)
    fg = tuple(geo_fig({"A": (0, 0), "B": (d * k, 0), "H": (float(L_) * k, 0), "T": (float(L_) * k, float(h) * k)}, [seg("A", "B", f"{d} {('м', 'm')[i]}"), seg("B", "H"), seg("H", "T"), seg("A", "T"), seg("B", "T"), ang("A", "B", "T", "θ"), ang("B", "H", "T", "2θ"), ang("H", "B", "T", right=True)], show=("A", "B", "T"), height=170) for i in (0, 1))
    u = lambda v: (f"${rat(v)}$ м", f"${rat(v)}$ m")
    return PT(f"Хэвтээ газар $A$ цэгээс барилгын $T$ оройг $\\theta$ өнцгөөр дээш харав. Барилга руу ${d}$ м ойртоход энэ өнцөг $2\\theta$ болжээ. $~\\theta = {rat(t)}$ бол барилгын өндрийг олоорой.", f"From the point $A$ on level ground the top $T$ of a building is seen at an angle $\\theta$ above the horizontal. After walking ${d}$ m towards the building the angle is $2\\theta$. $~\\theta = {rat(t)}$. Find the height of the building.",
              u(h), [(u(d * t), "arith", (f"$A$-аас барилга хүртэлх зай ${d}$ м биш.", f"The distance from $A$ to the building is not ${d}$ m.")), (u(2 * d * t), "doubled-value", ("$2\\theta$ өнцгийн утга $\\theta$-гийнхаас хоёр дахин их биш.", "The value at $2\\theta$ is not twice the value at $\\theta$.")), (u(d * c2), "other-function", ("Энэ нь $B$ цэгээс барилга хүртэлх хэвтээ зай.", "That is the horizontal distance from $B$ to the building."))],
              (f"$ATB$ өнцөг $2\\theta - \\theta = \\theta$ тул $BT = AB = {d}$. Өндөр ${d}\\sin 2\\theta$. $\\cos^2\\theta = {rat(1/(1+t*t))}$, $\\sin 2\\theta = 2~\\theta\\cos^2\\theta = {rat(s2)}$. Өндөр ${rat(h)}$ м.", f"The angle $ATB$ is $2\\theta - \\theta = \\theta$, so $BT = AB = {d}$. The height is ${d}\\sin 2\\theta$. $\\cos^2\\theta = {rat(1/(1+t*t))}$, $\\sin 2\\theta = 2~\\theta\\cos^2\\theta = {rat(s2)}$. The height is ${rat(h)}$ m."),
              ("$ATB$ гурвалжны $T$ орой дахь өнцгийг олоорой. Ямар гурвалжин бэ?", "Find the angle at $T$ in triangle $ATB$. What kind of triangle is it?"), [z(f"{d}*sin(2*atan({t}))", h), z(f"{h}/tan(atan({t})) - {h}/tan(2*atan({t}))", d)], fig=fg)


@H.kind("figure", 3, [("\\sin 2x", "\\cos x", 150, (30, 90), "$\\sin x = \\frac{1}{2}$", lambda x: math.sin(2 * x), math.cos, "-\\frac{\\sqrt{3}}{2}", "sin(2*X)", "cos(X)"),
                      ("\\cos 2x", "\\sin x", 30, (150, 270), "$\\sin x = \\frac{1}{2}$", lambda x: math.cos(2 * x), math.sin, "\\frac{1}{2}", "cos(2*X)", "sin(X)"),
                      ("\\sin 2x", "\\sin x", 300, (60, 180), "$\\cos x = \\frac{1}{2}$", lambda x: math.sin(2 * x), math.sin, "-\\frac{\\sqrt{3}}{2}", "sin(2*X)", "sin(X)")])
def _(e1, e2, a, oth, val, f, g, y, c1, c2):
    assert abs(f(math.radians(a)) - g(math.radians(a))) < 1e-9
    neg = y[1:] if y[0] == "-" else "-" + y
    pr = lambda p, q: f"$({dg(p)},\\ {q})$"
    nearq = {150: ("$90^\\circ$-аас $180^\\circ$-ын хооронд", "between $90^\\circ$ and $180^\\circ$"), 30: ("$0^\\circ$-аас $90^\\circ$-ын хооронд", "between $0^\\circ$ and $90^\\circ$"), 300: ("$270^\\circ$-аас $360^\\circ$-ын хооронд", "between $270^\\circ$ and $360^\\circ$")}[a]
    alt = {150: 135, 30: 45, 300: 315}[a]
    return P(f"Зурагт $y = {e1}$ ба $y = {e2}$ функцийн графикууд $P$ цэгт огтлолцжээ. $P$ цэгийн координатыг яг утгаар, $x$-ийг градусаар бичээрэй.", f"The figure shows the graphs of $y = {e1}$ and $y = {e2}$ meeting at the point $P$. Write the exact coordinates of $P$, with $x$ in degrees.",
             pr(a, y), [(pr(a, neg), "sign", ("$P$ цэг $x$ тэнхлэгийн аль талд байгааг хараарай.", "Look at which side of the $x$-axis $P$ is on.")), (pr(oth[0], y), "wrong-pair", (f"$P$ цэгийн $x$ нь {nearq[0]} байна.", f"The $x$ of $P$ is {nearq[1]}.")), (pr(alt, y), "arith", (f"${dg(alt)}$ үед хоёр функцийн утга тэнцүү биш.", f"The two functions are not equal at ${dg(alt)}$."))],
             (f"${e1} = {e2}$ тэгшитгэлээс $P$ цэгт {val}. Энэ мужид $x = {dg(a)}$, $y = {y}$.", f"From ${e1} = {e2}$, at $P$ {val}. In this part of the graph $x = {dg(a)}$ and $y = {y}$."),
             ("Хоёр илэрхийллийг тэнцүүлээд давхар өнцгийн томьёо хэрэглээрэй.", "Set the two expressions equal and use a double-angle formula."), [z(c1.replace("X", f"({a}*pi/180)"), c2.replace("X", f"({a}*pi/180)")), z(c2.replace("X", f"({a}*pi/180)"), y.replace("\\frac{\\sqrt{3}}{2}", "sqrt(3)/2").replace("\\frac{1}{2}", "1/2"))],
             fig=degs([f, g], (-1.5, 1.5), 45, ys=0.5, points=[(a, round(g(math.radians(a)), 4), "P")]))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү боловч зөвхөн энэ сэдвийн мэдлэгээр бодогдоно.", "Hard, but this unit is all you need."),
         ("Адилтгалыг өөрөө олж хэрэглэх, квадрат зэрэгт дэвшүүлэх, утгын мужийг шинжлэх.", "Find the right identity yourself, square, and study the range of values."),
         ("Дутуу үржигдэхүүнийг нэмэх эсвэл бүгдийг нэг функц болгохыг оролдоорой.", "Try to supply a missing factor or to turn everything into one function."))


@X.kind("multi-step", 4, [("\\sin x + \\cos x = 1", (0, PI / 2), PI, 3 * PI / 2, 1, 1, "2\\sin x\\cos x = 0"), ("\\sin x - \\cos x = 1", (PI / 2, PI), sp.Integer(0), 3 * PI / 2, 1, -1, "-2\\sin x\\cos x = 0"), ("\\cos x - \\sin x = 1", (0, 3 * PI / 2), PI / 2, PI, -1, 1, "-2\\sin x\\cos x = 0")])
def _(e, s, w1, w2, a, b, sq):
    solutions(lambda x: a * math.sin(x) + b * math.cos(x) - 1, s)
    q = esol(e)
    return P(*q, xs(s), [(xs((*s, w1, w2)), "extra", ("Квадрат зэрэгт дэвшүүлэхэд илүү шийд нэмэгддэг. Бүгдийг анхны тэгшитгэлд шалгаарай.", "Squaring adds false solutions. Check each one in the original equation.")), (xs((w1, w2)), "extra", ("Эдгээр нь анхны тэгшитгэлийг хангахгүй.", "These do not satisfy the original equation.")), (xs(s[:1]), "lost-branch", ("Өөр шийд бас бий.", "There is another solution too."))],
             (f"Квадрат зэрэгт дэвшүүлбэл ${sq}$. Боломжит утга $0$, $\\frac{{\\pi}}{{2}}$, $\\pi$, $\\frac{{3\\pi}}{{2}}$. Анхны тэгшитгэлд шалгавал {xs(s)}.", f"Squaring gives ${sq}$. The candidates are $0$, $\\frac{{\\pi}}{{2}}$, $\\pi$ and $\\frac{{3\\pi}}{{2}}$. Checking in the original equation leaves {xs(s)}."),
             ("Хоёр талыг квадрат зэрэгт дэвшүүлээд, эцэст нь шалгаарай.", "Square both sides, and check at the end."), [z(f"({a})*sin({sp.sstr(sp.sympify(v))})+({b})*cos({sp.sstr(sp.sympify(v))})", 1) for v in s])


@X.kind("multi-step", 4, [("1", "\\sqrt{2}", Q(1), Q(2)), ("\\frac{1}{2}", "\\frac{\\sqrt{3}}{2}", Q(1, 4), Q(3, 4)), ("\\frac{\\sqrt{3}}{2}", "1", Q(3, 4), Q(1))])
def _(a, b, a2, b2):
    v = (a2 + b2 - 2) / 2
    return P(f"$\\sin\\alpha + \\sin\\beta = {a}$, $\\cos\\alpha + \\cos\\beta = {b}$ бол $\\cos(\\alpha - \\beta)$-г олоорой.", f"$\\sin\\alpha + \\sin\\beta = {a}$ and $\\cos\\alpha + \\cos\\beta = {b}$. Find $\\cos(\\alpha - \\beta)$.", m(v),
             [(m(a2 + b2 - 2), "forgot-two", ("Энэ нь $2\\cos(\\alpha - \\beta)$.", "That is $2\\cos(\\alpha - \\beta)$.")), (m((a2 + b2 - 1) / 2), "arith", ("Квадратуудыг нэмэхэд $1$ биш, $1 + 1 = 2$ гарна.", "The squares give $1 + 1 = 2$, not $1$.")), (m((a2 + b2) / 2), "arith", ("$\\sin^2\\alpha + \\cos^2\\alpha$ ба $\\sin^2\\beta + \\cos^2\\beta$-г хасаагүй байна.", "$\\sin^2\\alpha + \\cos^2\\alpha$ and $\\sin^2\\beta + \\cos^2\\beta$ were not subtracted.")), (m(-v), "sign", ("$2$-ыг нөгөө тал руу шилжүүлэхдээ тэмдэг дээр алджээ.", "The sign went wrong when the $2$ was moved to the other side."))],
             (f"Хоёр тэнцэтгэлийг квадрат зэрэгт дэвшүүлж нэмбэл $2 + 2\\cos(\\alpha - \\beta) = {rat(a2)} + {rat(b2)} = {rat(a2+b2)}$. $\\cos(\\alpha - \\beta) = {rat(v)}$.", f"Squaring both equalities and adding gives $2 + 2\\cos(\\alpha - \\beta) = {rat(a2)} + {rat(b2)} = {rat(a2+b2)}$. $\\cos(\\alpha - \\beta) = {rat(v)}$."),
             ("Хоёуланг нь квадрат зэрэгт дэвшүүлээд нэмээрэй.", "Square both and add."), [f"Eq(2 + 2*({v}), {a2+b2})", f"Abs({v}) <= 1"])


@X.kind("multi-step", 5, [("\\cos 20^\\circ\\cos 40^\\circ\\cos 80^\\circ", Q(1, 8), "\\sin 20^\\circ", ("$\\sin 20^\\circ$-аар үржүүлээд давхар өнцгийн томьёог гурван удаа хэрэглэвэл $\\frac{1}{8}\\sin 160^\\circ = \\frac{1}{8}\\sin 20^\\circ$. Хуваавал $\\frac{1}{8}$.", "Multiplying by $\\sin 20^\\circ$ and using the double-angle formula three times gives $\\frac{1}{8}\\sin 160^\\circ = \\frac{1}{8}\\sin 20^\\circ$. Dividing gives $\\frac{1}{8}$."), "cos(pi/9)*cos(2*pi/9)*cos(4*pi/9)"),
                          ("\\cos \\frac{\\pi}{5}\\cos \\frac{2\\pi}{5}", Q(1, 4), "\\sin \\frac{\\pi}{5}", ("$\\sin \\frac{\\pi}{5}$-ээр үржүүлээд давхар өнцгийн томьёог хоёр удаа хэрэглэвэл $\\frac{1}{4}\\sin \\frac{4\\pi}{5} = \\frac{1}{4}\\sin \\frac{\\pi}{5}$. Хуваавал $\\frac{1}{4}$.", "Multiplying by $\\sin \\frac{\\pi}{5}$ and using the double-angle formula twice gives $\\frac{1}{4}\\sin \\frac{4\\pi}{5} = \\frac{1}{4}\\sin \\frac{\\pi}{5}$. Dividing gives $\\frac{1}{4}$."), "cos(pi/5)*cos(2*pi/5)"),
                          ("\\cos \\frac{\\pi}{7}\\cos \\frac{2\\pi}{7}\\cos \\frac{4\\pi}{7}", Q(-1, 8), "\\sin \\frac{\\pi}{7}", ("$\\sin \\frac{\\pi}{7}$-ээр үржүүлээд давхар өнцгийн томьёог гурван удаа хэрэглэвэл $\\frac{1}{8}\\sin \\frac{8\\pi}{7} = -\\frac{1}{8}\\sin \\frac{\\pi}{7}$. Хуваавал $-\\frac{1}{8}$.", "Multiplying by $\\sin \\frac{\\pi}{7}$ and using the double-angle formula three times gives $\\frac{1}{8}\\sin \\frac{8\\pi}{7} = -\\frac{1}{8}\\sin \\frac{\\pi}{7}$. Dividing gives $-\\frac{1}{8}$."), "cos(pi/7)*cos(2*pi/7)*cos(4*pi/7)")])
def _(e, v, by, how, c):
    return P(f"Тооны машингүйгээр ${e}$ үржвэрийг олоорой.", f"Find the product ${e}$ without a calculator.", m(v),
             [(m(-v), "sign", ("Сүүлд гарсан синусын тэмдгийг шалгаарай.", "Check the sign of the sine you get at the end.")), (m(v / 2), "forgot-two", ("Томьёог хэдэн удаа хэрэглэснээ тоолоорой. Нэг удаа илүү хуваажээ.", "Count how many times the formula is used. There is one division by $2$ too many.")), (m(v * 2), "forgot-two", ("Томьёог хэдэн удаа хэрэглэснээ тоолоорой. Нэг удаа дутуу хуваажээ.", "Count how many times the formula is used. One division by $2$ is missing."))], how,
             (f"Үржвэрийг ${by}$-{'аар' if 'circ' in by else 'ээр'} үржүүлээрэй. Өнцгүүд хоёр дахин өсөж байна.", f"Multiply the product by ${by}$. Each angle is twice the one before."), [z(c, v)])


@X.kind("explain", 5, [("\\sin^2 x + 2\\cos x = a", -2, 2, ("$\\cos x = c$ гэвэл $a = 2 - (c - 1)^2$, $-1 \\le c \\le 1$. $c = -1$ үед $-2$, $c = 1$ үед $2$.", "With $\\cos x = c$, $a = 2 - (c - 1)^2$ and $-1 \\le c \\le 1$. It is $-2$ at $c = -1$ and $2$ at $c = 1$."), [(-1, 3), (0, 2), (-3, 3)], lambda x: math.sin(x) ** 2 + 2 * math.cos(x)),
                       ("\\cos^2 x + 4\\sin x = a", -4, 4, ("$\\sin x = s$ гэвэл $a = 5 - (s - 2)^2$, $-1 \\le s \\le 1$. $s = -1$ үед $-4$, $s = 1$ үед $4$.", "With $\\sin x = s$, $a = 5 - (s - 2)^2$ and $-1 \\le s \\le 1$. It is $-4$ at $s = -1$ and $4$ at $s = 1$."), [(-4, 5), (0, 5), (-5, 5)], lambda x: math.cos(x) ** 2 + 4 * math.sin(x)),
                       ("\\cos 2x + 4\\cos x = a", -3, 5, ("$\\cos x = c$ гэвэл $a = 2(c + 1)^2 - 3$, $-1 \\le c \\le 1$. $c = -1$ үед $-3$, $c = 1$ үед $5$.", "With $\\cos x = c$, $a = 2(c + 1)^2 - 3$ and $-1 \\le c \\le 1$. It is $-3$ at $c = -1$ and $5$ at $c = 1$."), [(-5, 5), (-3, 3), (-1, 5)], lambda x: math.cos(2 * x) + 4 * math.cos(x))])
def _(e, lo, hi, how, w, f):
    vs = [f(math.radians(t)) for t in range(360)]
    assert abs(min(vs) - lo) < 1e-9 and abs(max(vs) - hi) < 1e-9
    r = lambda a, b: f"${a} \\le a \\le {b}$"
    return P(f"${e}$ тэгшитгэл шийдтэй байх $a$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"For what values of $a$ does ${e}$ have a solution? Write the answer as a double inequality.", r(lo, hi),
             [(r(*t), "arith", ("Зүүн талыг нэг функцээр бичээд, тэр функц $-1$-ээс $1$ хүртэл өөрчлөгдөхөд ямар утга авахыг шалгаарай.", "Write the left side with one function and check what values it takes as that function goes from $-1$ to $1$.")) for t in w], (how[0] + " Энэ хоёрын хоорондох бүх утгыг авна.", how[1] + " Every value in between is taken."),
             ("Нэг функцээр бичвэл квадрат функц гарна. Түүний хувьсагч $-1$-ээс $1$ хүртэл утга авна.", "In one function it is a quadratic whose variable goes from $-1$ to $1$."), {-2: ["Eq(2-(-1-1)**2, -2)", "Eq(2-(1-1)**2, 2)"], -4: ["Eq(5-(-1-2)**2, -4)", "Eq(5-(1-2)**2, 4)"], -3: ["Eq(2*(-1+1)**2-3, -3)", "Eq(2*(1+1)**2-3, 5)"]}[lo])


PARTS = [A, B, C, D, E, F_, G_, H, X]
