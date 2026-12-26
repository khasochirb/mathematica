# -*- coding: utf-8 -*-
"""Precalculus · Unit 2 · Transformations of graphs.

Skill: read y = a f(b(x - h)) + k as moves of any graph (a root, a cubic, 1/x, a broken line, a staircase),
go from the picture to the numbers and back, and use the moves on zeros, slopes, ranges, inequalities,
absolute values, piecewise rules and real quantities.
What goes wrong: the direction of an inside shift, b not taken out before h is read, points on the x-axis moved
by a stretch, k multiplied by a, |f(x)| and f(|x|) mixed up, the open and the closed end swapped at a jump.
Can do it: undo a chain of moves, say what a move does to zeros, slopes, extreme points and solutions without a
new sketch, and read from a moving graph how many solutions an equation has.
"""
import re
from fractions import Fraction

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, curve, par, plane, pt, rat, sg, table
from graph_kit import two

UNIT, PREFIX = "transformations-of-graphs", "pcl-tr"
TITLE = ("Графикийн хувиргалт", "Transformations of Graphs")
BLURB = ("Шилжилт, сунгалт ба шахалт, тэгш хэмийн хувиргалт, $a \\cdot f(b(x - h)) + k$ ерөнхий хэлбэр, абсолют утга ба хэсэгчилсэн функцийн график.",
         "Shifts, stretches, reflections, the combined form $a \\cdot f(b(x - h)) + k$, and graphs of absolute value and piecewise functions.")
MASTERY = {
    "skill": ("Дурын функцийн графикийг $y = a \\cdot f(b(x - h)) + k$ хэлбэрээр хувиргаж, графикаас $a$, $b$, $h$, $k$-г уншина.",
              "Transform the graph of any function as $y = a \\cdot f(b(x - h)) + k$ and read $a$, $b$, $h$, $k$ from a graph."),
    "mistakes": [
        ("Хаалт доторх шилжилтийн чиглэлийг эсрэгээр авах.", "Taking the shift inside the brackets in the wrong direction."),
        ("$f(2x - 6)$-д $2$-ыг хаалтнаас гаргалгүй $h = 6$ гэж унших.", "Reading $h = 6$ in $f(2x - 6)$ without taking the $2$ out first."),
        ("Босоо сунгалтаар $x$ тэнхлэг дээрх цэгийг хөдөлгөх.", "Moving the points on the $x$-axis in a vertical stretch."),
        ("$|f(x)|$ ба $f(|x|)$ хоёрыг андуурах.", "Mixing up $|f(x)|$ and $f(|x|)$."),
        ("Үсрэлт дээр онгорхой цэгийн өндрийг функцийн утга гэж авах.", "Taking the height of the open circle as the value at a jump."),
    ],
    "canDo": ("Хувиргалтын дарааллыг буцааж, шинэ график зурахгүйгээр тэг, налалт, хамгийн өндөр цэг, шийдийн тоо хэрхэн өөрчлөгдөхийг хэлнэ.",
              "Undo a chain of moves and tell, without a new sketch, how zeros, slopes, the highest point and the number of solutions change."),
}
WHY.update({
    "inside-sign": ("Хэвтээ шилжилтийн чиглэлийг эсрэгээр авчээ.", "The sideways shift went the wrong way."),
    "outside-sign": ("Босоо шилжилтийн чиглэлийг эсрэгээр авчээ.", "The vertical shift went the wrong way."),
    "a-sign": ("Гаднах үржүүлэгчийн тэмдэг буруу байна.", "The sign of the factor outside is wrong."),
    "in-out": ("Хэвтээ ба босоо хэмжээг сольжээ.", "The horizontal and the vertical numbers are swapped."),
    "one-missing": ("Хариу дутуу байна.", "The answer is not complete."),
    "forgot-a": ("Гаднах үржүүлэгчийг мартжээ.", "The factor outside was forgotten."),
    "forgot-k": ("Сүүлд нэмэх тоог мартжээ.", "The number added at the end was forgotten."),
})

X, T_ = sp.symbols("x t")
WORDS = {"y": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def co(a, t):
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def tail(k):
    return f" {sg(k)}" if k else ""


def xh(h, x="x"):
    return f"{x} {sg(-Q(h))}" if h else x


def af(a, inner, k, f="f"):
    return co(a, fn(inner, f)) + tail(k)


def poly(e):
    """A polynomial as a textbook prints it."""
    t = re.sub(r"\^\{(\d)\}", r"^\1", sp.latex(sp.expand(e)))
    t = re.sub(r"(\d) ([xt])", r"\1\2", t)
    return "-" + t[2:] if t.startswith("- ") else t


def fn(e, f="f"):
    """f(e), with brackets that grow round a fraction."""
    return f"{f}\\left({e}\\right)" if "frac" in e else f"{f}({e})"


def ip(p, x):
    """The broken line through p at x (exact); None outside."""
    x = Q(x)
    for (a, b), (c, d) in zip(p, p[1:]):
        if a <= x <= c:
            return Q(b) + Q(d - b, c - a) * (x - a)
    return None


def level(p, v):
    """Every x where the broken line has height v."""
    out = set()
    for (a, b), (c, d) in zip(p, p[1:]):
        assert not (b == d == v)
        if min(b, d) <= v <= max(b, d) and b != d:
            out.add(Q(a) + Q((v - b) * (c - a), d - b))
    return sorted(out)


def gr(*paths, x=(-6, 6), y=(-6, 6), **kw):
    for k in ("points", "open"):
        if k in kw:
            kw[k] = [(float(p[0]), float(p[1]), *p[2:]) for p in kw[k]]
    return plane(x=x, y=y, paths=[[(float(a), float(b)) for a, b in p] for p in paths], **kw)


def pts(*ps):
    return "$" + "$, $".join(pt(*p) for p in ps) + "$"


def xs(vs, name="x"):
    return "$" + "$, $".join(f"{name} = {rat(v)}" for v in vs) + "$"


def lst(vs):
    return "$" + "$, $".join(rat(v) for v in vs) + "$"


def side(h):
    return (f"${rat(abs(h))}$ нэгж {'баруун' if h > 0 else 'зүүн'} тийш", f"${rat(abs(h))}$ {'unit' if abs(h) == 1 else 'units'} {'right' if h > 0 else 'left'}")


def up(k):
    return (f"${rat(abs(k))}$ нэгж {'дээш' if k > 0 else 'доош'}", f"${rat(abs(k))}$ {'unit' if abs(k) == 1 else 'units'} {'up' if k > 0 else 'down'}")


def cs(*rows):
    return "\\begin{cases} " + " \\\\ ".join(f"{e}, & {c}" for e, c in rows) + " \\end{cases}"


def tr(*v):
    return "$(" + ",\\ ".join(rat(t) for t in v) + ")$"


def both(a, b, l="<", r="<", v="x"):
    d = {"<": "<", "=": "\\le"}
    return f"${rat(a)} {d[l]} {v} {d[r]} {rat(b)}$"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Шилжилт", "Shifts"),
         ("Нэг тулгуур цэгийг мөрдөөрэй. Бусад бүх цэг яг адилхан зайд шилжинэ.", "Follow one landmark. Every other point moves exactly as far."),
         ("Дурын функцийн шилжилтийг график, хүснэгт, томьёо, тайлбараас унших.", "Read a shift of any function from a graph, a table, a formula or a description."),
         ("$y = f(x - h) + k$: $h$ нэгж баруун тийш, $k$ нэгж дээш. $h < 0$ бол зүүн тийш, $k < 0$ бол доош.", "$y = f(x - h) + k$: $h$ units right and $k$ units up. Left if $h < 0$, down if $k < 0$."))


@A.kind("figure", 1, [([(-4, -2), (-1, 3), (2, -3), (5, 1)],), ([(-3, 1), (0, -4), (4, 2)],), ([(-5, 3), (-2, -1), (1, 4), (3, -2)],)])
def _(p):
    h, k = -p[0][0], -min(b for _, b in p)
    e = -p[0][1]
    return P("Зурагт $y = f(x)$ функцийн бүтэн графикийг өгчээ. $y = f(x - h) + k$ график $y$ тэнхлэгээс зүүн тийш ч, $x$ тэнхлэгээс доош ч гарахгүй байх ёстой. Тэнхлэгт хүрч болно. $h$ ба $k$-ийн хамгийн бага утгыг $(h,\\ k)$ хосоор бичээрэй.",
             "The figure shows the whole graph of $y = f(x)$. No part of the graph of $y = f(x - h) + k$ may be left of the $y$-axis or below the $x$-axis. It may touch the axes. Write the least values of $h$ and $k$ as a pair $(h,\\ k)$.",
             tr(h, k), [(tr(h, e), "wrong-landmark", ("Зүүн захын цэгийн $y$-ийг авчээ. Босоо шилжилтийг хамгийн доод цэг шийднэ.", "That uses the $y$ of the left end. The lowest point decides the vertical shift.")), (tr(-h, -k), "inside-sign", ("Энэ шилжилт графикийг зүүн тийш, доош зөөнө.", "That shift moves the graph left and down.")), (tr(k, h), "in-out")],
             (f"Хамгийн зүүн цэгийн $x = {-h}$ тул $h = {h}$. Хамгийн доод цэгийн $y = {-k}$ тул $k = {k}$.", f"The leftmost point has $x = {-h}$, so $h = {h}$. The lowest point has $y = {-k}$, so $k = {k}$."),
             ("Хамгийн зүүн цэг ба хамгийн доод цэгийг тус тусад нь хараарай.", "Look at the leftmost point and the lowest point separately."),
             [f"Eq(Min({', '.join(str(a) for a, _ in p)}) + {h}, 0)", f"Eq(Min({', '.join(str(b) for _, b in p)}) + {k}, 0)"], fig=gr(p))


@A.kind("figure", 2, [([(-5, 1), (-2, 4), (1, -2), (5, 2)], 3, 1, -2), ([(-4, -3), (-1, 3), (2, 0), (5, -3)], -2, -3, 1), ([(-5, 5), (-3, 1), (1, -3), (4, 3)], 1, 4, 0)])
def _(p, h, k, v):
    g = ip(p, v + h)
    r = g - k
    f = af(1, xh(h), k)
    return P(f"Зурагт $y = {f}$ функцийн графикийг өгчээ. $f({v})$ утгыг олоорой.", f"The figure shows the graph of $y = {f}$. Find the value $f({v})$.",
             n(r), [(n(ip(p, v) - k), "inside-ignored", (f"Графикийг $x = {v}$ дээр уншжээ. Тэнд $f$-ийн оролт {n(v-h)}.", f"The graph was read at $x = {v}$. There the input of $f$ is {n(v-h)}.")), (n(g + k), "outside-sign", ("Зураг дээрх өндрөөс $f$-ийн утга руу буцахдаа гаднах шилжилтийг дахин нэг удаа хийжээ. Харин буцаах ёстой.", "Going from the height in the figure back to $f$, the outside shift was done again. It has to be undone.")), (n(g), "forgot-k", ("Энэ нь зураг дээрх өндөр. Гаднах шилжилтийг буцаах үлдлээ.", "That is the height in the figure. The outside shift still has to be undone."))],
             (f"$x {sg(-h)} = {v}$ үед $x = {v+h}$. Графикаас ${rat(g)} = f({v}) {sg(k)}$, $f({v}) = {rat(r)}$.", f"$x {sg(-h)} = {v}$ gives $x = {v+h}$. From the graph ${rat(g)} = f({v}) {sg(k)}$, so $f({v}) = {rat(r)}$."),
             (f"Ямар $x$-д хаалт доторх илэрхийлэл ${v}$ болох вэ?", f"For which $x$ is the expression in the brackets equal to ${v}$?"),
             [f"Eq({v+h} - ({h}), {v})", f"Eq({S(g)} - ({k}), {S(r)})"], fig=gr(p))


@A.kind("figure", 2, [([3, 5, -1, 2, -1, 6], 2, 5), ([4, 0, 7, 2, 0, 5], -3, 2), ([6, 1, 3, 8, 2, 1], 4, 6)])
def _(f, h, r):
    at = {i + 1: v for i, v in enumerate(f)}
    assert [x for x in at if at.get(x - h) == at[x]] == [r]
    t = table(["$x$", *[f"${i}$" for i in at]], [["$f(x)$", *map(n, f)]])
    return P(f"$y = f(x)$ графикийг {side(h)[0]} шилжүүлэв. Хүснэгтийн $x$-үүдээс яг нэг дээр нь шинэ график хуучинтайгаа огтлолцоно. Тэр $x$-ийг олоорой.{t}", f"The graph of $y = f(x)$ is moved {side(h)[1]}. At exactly one $x$ from the table the new graph meets the old one. Find that $x$.{t}",
             f"$x = {r}$", [(f"$x = {r-h}$", "old-place", (f"$({r-h},\\ {at[r]})$ цэг шилжсэн, харин графикууд түүний шинэ байранд огтлолцоно.", f"The point $({r-h},\\ {at[r]})$ has moved. The graphs meet at its new place.")), (f"$x = {at[r]}$", "in-out", ("Энэ нь огтлолцох цэгийн өндөр.", "That is the height of the meeting point.")), (f"$x = {r+h}$", "shift-twice", ("Нэг удаа илүү шилжүүлжээ.", "That is one shift too many."))],
             (f"Шинэ график $y = f({xh(h)})$. $f({r-h}) = f({r}) = {at[r]}$ тул $x = {r}$ дээр хоёр өндөр тэнцүү.", f"The new graph is $y = f({xh(h)})$. Since $f({r-h}) = f({r}) = {at[r]}$, the two heights agree at $x = {r}$."),
             ("Хүснэгтийн нэг цэгийг шилжүүлээд, шинэ байранд нь хуучин график ямар өндөртэйг хараарай.", "Move one point of the table and see how high the old graph is at its new place."),
             [f"Eq({f}[{r-1}], {f}[{r-h-1}])", f"Eq({r} - ({h}), {r-h})"])


# domain of f, domain of the sum
@A.kind("direct", 3, [(-3, 5, 2, 5), (-6, 4, -6, 1), (-1, 8, 5, 8)])
def _(p, q, l, r):
    h = l - p if l != p else r - q
    assert (max(p, p + h), min(q, q + h)) == (l, r)
    old, new, w = (p, l, ("Зүүн зах", "left end")) if h > 0 else (q, r, ("Баруун зах", "right end"))
    f = lambda v: f"$h = {v}$"
    return P(f"$f$ функцийн тодорхойлогдох муж {both(p, q, '=', '=')}. $y = f(x) + f(x - h)$ функцийн тодорхойлогдох муж {both(l, r, '=', '=')}. $h$-ийг олоорой.", f"The domain of $f$ is {both(p, q, '=', '=')}. The domain of $y = f(x) + f(x - h)$ is {both(l, r, '=', '=')}. Find $h$.",
             f(h), [(f(-h), "inside-sign"), (f(new), "end-as-shift", ("Энэ нь шинэ мужийн зах. Шилжилт нь шинэ ба хуучин захын ялгавар.", "That is an end of the new domain. The shift is the difference between the new end and the old one.")), (f(r - l), "length", ("Энэ нь шинэ мужийн урт. $f(x - h)$-ийн муж хаана эхэлж, хаана дуусахыг бичээрэй.", "That is the length of the new domain. Write where the domain of $f(x - h)$ begins and ends."))],
             (f"$f(x - h)$-ийн тодорхойлогдох муж ${p} + h \\le x \\le {q} + h$. Нийлбэр тодорхойлогдохын тулд $x$ хоёр мужид зэрэг орох ёстой. {w[0]} ${old}$ байснаа ${new}$ болсон тул ${old} + h = {new}$, $h = {h}$.", f"The domain of $f(x - h)$ is ${p} + h \\le x \\le {q} + h$. For the sum to be defined, $x$ must lie in both domains. The {w[1]} was ${old}$ and is now ${new}$, so ${old} + h = {new}$ and $h = {h}$."),
             ("$f(x - h)$-ийн график $f$-ийн графикаас $h$ нэгж шилжсэн. Хоёр графикийн аль аль нь байгаа $x$-ийг хараарай.", "The graph of $f(x - h)$ is the graph of $f$ shifted by $h$ units. Look for the $x$ where both graphs exist."),
             [f"Eq(Max({p}, {p + h}), {l})", f"Eq(Min({q}, {q + h}), {r})"])


@A.kind("reverse", 2, [(4, 6, 26), (3, 10, -2), (5, -1, 14)])
def _(m, s, t):
    h = Q(t - s, m)
    return P(f"$f(x) = 0$ тэгшитгэл яг ${m}$ шийдтэй, тэдгээрийн нийлбэр ${s}$. $f(x - h) = 0$ тэгшитгэлийн шийдүүдийн нийлбэр ${t}$. $h$-ийг олоорой.", f"The equation $f(x) = 0$ has exactly ${m}$ solutions and their sum is ${s}$. The solutions of $f(x - h) = 0$ have the sum ${t}$. Find $h$.",
             f"$h = {rat(h)}$", [(f"$h = {t-s}$", "count-ignored", (f"Шийд бүр $h$-аар шилждэг тул нийлбэр $h$-аар биш, ${m}h$-аар өөрчлөгдөнө.", f"Every solution moves by $h$, so the sum changes by ${m}h$, not by $h$.")), (f"$h = {rat(-h)}$", "inside-sign"), (f"$h = {rat(Q(t, m))}$", "old-sum-forgotten", ("Анхны нийлбэрийг хасаагүй байна.", "The first sum was not subtracted."))],
             (f"Шийд бүр дээр $h$ нэмэгдэнэ: ${s} + {m}h = {t}$, $h = {rat(h)}$.", f"Every solution grows by $h$: ${s} + {m}h = {t}$, so $h = {rat(h)}$."),
             ("Графикийг $h$ нэгж баруун тийш шилжүүлэхэд нэг шийд яаж өөрчлөгдөх вэ?", "What happens to one solution when the graph moves $h$ units right?"), [f"Eq({s} + {m}*({h}), {t})"])


@A.kind("open", 2, [(1, 3, -2), (-4, -1, 5), (3, 4, 1)])
def _(c, p, q):
    s = "-" if c < 0 else ""
    base = f"{s}\\frac{{{abs(c)}}}{{x}}"
    f = lambda h, k: f"$y = {s}\\frac{{{abs(c)}}}{{{xh(h)}}} {sg(k)}$"
    return P(f"$y = {base}$ графикийг шилжүүлэв. Шинэ график $x = {p}$ шулуунтай ч, $y = {q}$ шулуунтай ч огтлолцохгүй. Шинэ графикийн тэгшитгэлийг бичээрэй.", f"The graph of $y = {base}$ is shifted. The new graph meets neither the line $x = {p}$ nor the line $y = {q}$. Write the equation of the new graph.",
             f(p, q), [(f(-p, q), "inside-sign"), (f(p, -q), "outside-sign"), (f(q, p), "in-out")],
             (f"Анхны график $x = 0$ ба $y = 0$ шулуунтай огтлолцдоггүй. Эдгээр нь $x = {p}$, $y = {q}$ болсон тул {side(p)[0]}, {up(q)[0]} шилжжээ.", f"The first graph never meets $x = 0$ or $y = 0$. These became $x = {p}$ and $y = {q}$, so the shift is {side(p)[1]} and {up(q)[1]}."),
             ("Анхны график ямар босоо, ямар хэвтээ шулуунтай хэзээ ч огтлолцдоггүй вэ?", "Which vertical and which horizontal line does the first graph never meet?"),
             [f"Eq(limit(({c})/(x-({p}))+({q}), x, oo), {q})", f"Eq(limit((x-({p}))*(({c})/(x-({p}))+({q})), x, {p}), {c})"])


@A.kind("multi-step", 3, [("V", 2, 1, 7, 2, 6), ("U", 1, -4, 2, 2, -3), ("V", 3, -2, -6, -2, -1)])
def _(t, m, c, q, h, o):
    v = t == "V"
    line = f"{co(m, 'x')} {sg(c)}"
    base = "|x|" if v else "x^2"
    val = lambda u: (abs(u) if v else u * u) + m * u + c
    assert [u for u in range(-60, 61) if val(Fraction(u, 2)) == q] == ([2 * h] if v else [2 * o, 2 * h])
    N, Ng, Ne = ("булан", "Булангийн", "corner") if v else ("орой", "Оройн", "vertex")
    V = lambda u: f"${pt(u, m*u+c)}$"
    cond = ("", "") if v else (" Орой нь $y$ тэнхлэгийн баруун талд байгаа.", " The vertex is to the right of the $y$-axis.")
    bad = (f"$|h|$-ийг буруу тэмдэгтэй нээжээ. $h = {o}$ үед график $(0,\\ {q})$ цэгийг дайрахгүй.", f"$|h|$ was opened with the wrong sign. With $h = {o}$ the graph does not pass through $(0,\\ {q})$.") if v else ("Энэ орой $y$ тэнхлэгийн зүүн талд байна.", "That vertex is to the left of the $y$-axis.")
    a = "|h|" if v else "h^2"
    eq = f"${a} + {co(m, 'h')} {sg(c)} = {q}$"
    return P(f"$y = {base}$ графикийг шилжүүлэхэд {N} нь $y = {line}$ шулуун дээр очив. Шинэ график $(0,\\ {q})$ цэгийг дайрна.{cond[0]} {Ng} координатыг олоорой.", f"The graph of $y = {base}$ is shifted so that its {Ne} lands on the line $y = {line}$. The new graph passes through $(0,\\ {q})$.{cond[1]} Find the coordinates of the {Ne}.",
             V(h), [(V(o), "wrong-branch", bad), (f"${pt(0, c)}$", "line-intercept", (f"Энэ цэг шулуун дээр оршино. Харин {N} нь энд байвал график $(0,\\ {q})$ цэгийг дайрахгүй.", f"That point is on the line, but with the {Ne} there the graph misses $(0,\\ {q})$.")), (V(-h), "inside-sign", ("$h$-ийн тэмдгийг алджээ.", "The sign of $h$ is wrong."))],
             (f"{N.capitalize()} $(h,\\ {co(m, 'h')} {sg(c)})$. $x = 0$ үед {eq}. Эндээс $h = {h}$, цэг нь {V(h)}.", f"The {Ne} is $(h,\\ {co(m, 'h')} {sg(c)})$. At $x = 0$: {eq}. So $h = {h}$ and the point is {V(h)}."),
             (f"{Ng} $x$-ийг $h$ гээд $y$-ийг нь шулууны тэгшитгэлээс бичээрэй.", f"Call the $x$ of the {Ne} $h$ and get its $y$ from the line."),
             [f"Eq({'Abs' if v else ''}({h}){'' if v else '**2'} + {m}*({h}) + ({c}), {q})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Босоо сунгалт ба тэгш хэм", "Vertical stretch and reflection"),
         ("Гаднах үржүүлэгч зөвхөн өндрийг өөрчилнө. $x$ тэнхлэг дээрх цэгүүд байрандаа үлдэнэ.", "A factor outside changes only heights. Points on the $x$-axis stay where they are."),
         ("Сунгалт ба тэгш хэмд юу хөдөлж, юу хэвээр үлдэхийг ашиглах.", "Use what moves and what stays fixed in a stretch or a reflection."),
         ("$y = -f(x)$ нь $x$ тэнхлэгийн, $y = f(-x)$ нь $y$ тэнхлэгийн хувьд тэгш хэмээр хувиргана. $y = a \\cdot f(x)$ нь өндөр бүрийг $a$-гаар үржүүлнэ.", "$y = -f(x)$ reflects in the $x$-axis and $y = f(-x)$ in the $y$-axis. $y = a \\cdot f(x)$ multiplies every height by $a$."))


@B.kind("figure", 1, [([(-5, 2), (-1, -2), (4, 3)], 3), ([(-4, -4), (0, 4), (5, -1)], -2), ([(-5, -2), (-1, 2), (2, -4), (4, 4)], Q(1, 2))])
def _(p, a):
    z = level(p, 0)
    return P(f"Зурагт $y = f(x)$ функцийн бүтэн графикийг өгчээ. Үүнийг $y = {co(a, 'f(x)')}$ график болгон хувиргахад байрнаасаа хөдлөхгүй бүх цэгийн координатыг бичээрэй.", f"The figure shows the whole graph of $y = f(x)$. It is changed into the graph of $y = {co(a, 'f(x)')}$. Write the coordinates of all the points that do not move.",
             pts(*[(v, 0) for v in z]), [(pts(*[(v, 0) for v in z[:-1]]), "one-missing"), (pts(*[(0, v) for v in z if v]), "in-out", ("$x$ ба $y$ координатыг сольжээ.", "The two coordinates are swapped.")), (pts(*(p[1:-1] if len(p) > 3 else p[:2])), "corners", ("Эдгээр цэгийн өндөр тэг биш тул үржүүлэхэд өөрчлөгдөнө.", "The heights of these points are not zero, so multiplying changes them."))],
             (f"Өндөр нь үржүүлэхэд өөрчлөгдөхгүй: ${co(a, 'y')} = y$, $y = 0$. Энэ нь графикийн $x$ тэнхлэг дээрх цэгүүд.", f"The height must not change when multiplied: ${co(a, 'y')} = y$, so $y = 0$. These are the points of the graph on the $x$-axis."),
             (f"Ямар өндрийг ${rat(a)}$ тоогоор үржүүлэхэд хэвээр үлдэх вэ?", f"Which height stays the same when multiplied by ${rat(a)}$?"),
             [f"Eq({S(ip(p, v))}*{S(a)}, {S(ip(p, v))})" for v in z], fig=gr(p))


# base, curve, its text, sympy, k, mirror line, landmark
B3 = [("\\sqrt{x}", lambda t: t ** .5, "\\sqrt{x}", "sqrt(x)", 1, 3, ("Муруй $(0,\\ 1)$ цэгээс эхэлнэ", "The curve starts at $(0,\\ 1)$")),
      ("x^2", lambda t: (t - 1) ** 2, "(x - 1)^2", "(x-1)**2", -3, -1, ("Орой нь $(1,\\ -3)$", "The vertex is $(1,\\ -3)$")),
      ("|x|", lambda t: abs(t + 2), "|x + 2|", "Abs(x+2)", -4, 1, ("Булан нь $(-2,\\ -4)$", "The corner is $(-2,\\ -4)$"))]


@B.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    base, f, inner, s, k, c, land = B3[i]
    img = lambda m: f"$y = -{inner}{tail(m)}$"
    r = 2 * c - k
    return P(f"Зурагт $y = {base}$ графикийг шилжүүлж гаргасан муруй ба $y = {c}$ тасархай шулууныг өгчээ. Муруйг энэ шулууны хувьд тэгш хэмээр хувиргав. Шинэ муруйн тэгшитгэлийг бичээрэй.", f"The figure shows a shift of the graph of $y = {base}$ and the dashed line $y = {c}$. The curve is reflected in this line. Write the equation of the new curve.",
             img(r), [(img(-k), "wrong-mirror", ("Энэ нь $x$ тэнхлэгийн хувьд тэгш хэмтэй муруй.", "That is the reflection in the $x$-axis.")), (img(c - k), "distance-once", ("Шулуун хүртэлх зайг нэг л удаа тооцжээ. Тэгш хэмтэй цэг шулууны нөгөө талд бас ижил зайд байна.", "The distance to the line was used once only. The image lies just as far on the other side.")), (f"$y = {inner}{tail(r)}$", "a-sign", ("Муруй шилжихээс гадна эргэнэ.", "The curve does not only move, it also turns over."))],
             (f"{land[0]}, тэгшитгэл нь $y = {inner} {sg(k)}$. Тэгш хэмтэй хоёр цэгийн өндрийн дундаж ${c}$ тул шинэ өндөр нь $2 \\cdot {par(c)} - y$. Иймд {img(r)}.", f"{land[1]}, so its equation is $y = {inner} {sg(k)}$. The mean height of a point and its image is ${c}$, so the new height is $2 \\cdot {par(c)} - y$. This gives {img(r)}."),
             ("Эхлээд өгөгдсөн муруйн тэгшитгэлийг олоод, нэг цэгийг нь шулууны нөгөө талд буулгаарай.", "Find the equation of the given curve first, then reflect one of its points."),
             [f"Eq(((({s}) + ({k})) + (-({s}) + ({r}))).subs(x, {v})/2, {c})" for v in (4, 9)],
             fig=plane(paths=curve(lambda t: f(t) + k, (0, 6) if i == 0 else (-6, 6), (-6, 6)), lines=[(0, c, None, True)]))


@B.kind("multi-step", 2, [(1, 0, -9, 2, 3), (1, 2, -16, -1, 4), (-1, 5, 1, 3, 1)])
def _(a, b, c, d, r):
    e = a * X ** 3 + b * X ** 2 + c * X + d
    return P(f"$f(x) = {poly(e)}$. $y = f(x)$ графикийг $y$ тэнхлэгийн хувьд тэгш хэмээр хувиргав. Анхны ба шинэ графикийн бүх огтлолцох цэгийн $x$-ийг бичээрэй.", f"$f(x) = {poly(e)}$. The graph of $y = f(x)$ is reflected in the $y$-axis. Write the $x$ of every point where the old and the new graph meet.",
             xs([-r, 0, r]), [(xs([0]), "others-missed", ("$y$ тэнхлэг дээрх цэгээс гадна өөр цэгүүд бий.", "There are more points besides the one on the $y$-axis.")), (xs([-r, r]), "zero-lost", ("$x$-д хуваахдаа $x = 0$ шийдийг алджээ.", "Dividing by $x$ lost the solution $x = 0$.")), (xs([0, r]), "negative-lost", ("Квадрат язгуурын сөрөг утгыг орхижээ.", "The negative square root was left out."))],
             (f"Шинэ график $y = f(-x)$. $f(-x) = {poly(e.subs(X, -X))}$. $f(x) = f(-x)$ тэгшитгэлээс $2$-т хуваасны дараа ${poly(a*X**3 + c*X)} = 0$. Эндээс $x = 0$ эсвэл $x^2 = {r*r}$.", f"The new graph is $y = f(-x)$. $f(-x) = {poly(e.subs(X, -X))}$. From $f(x) = f(-x)$, after dividing by $2$, ${poly(a*X**3 + c*X)} = 0$. So $x = 0$ or $x^2 = {r*r}$."),
             ("Шинэ графикийн тэгшитгэлийг бичээд, хоёр томьёог тэнцүүлээрэй.", "Write the equation of the new graph and set the two formulas equal."),
             [f"Eq(expand(({e}) - (({e}).subs(x, -x))), expand({2*a}*x*(x-{r})*(x+{r})))"])


_out = ("Энэ нь графикийг тэгш хэмийн тэнхлэгийн хамт $y$ тэнхлэгээс улам холдуулна.", "That moves the graph, with its axis of symmetry, further from the $y$-axis.")
_half = ("Тэгш хэмийн тэнхлэгийг олохдоо $2$-т хуваагаагүй байна.", "Finding the axis of symmetry needs one more division by $2$.")
B5 = [("x^2 - 6x + 2", 3, [(-3, _out), (6, _half)], "x**2-6*x+2"),
      ("|x + 4| - 1", -4, [(4, _out), (-1, ("Энэ нь гаднах шилжилтийн тоо. Босоо шилжилт тэгш хэмд нөлөөлөхгүй.", "That is the number of the outside shift. A vertical shift has no effect on this symmetry."))], "Abs(x+4)-1"),
      ("2x^2 + 10x", Q(-5, 2), [(Q(5, 2), _out), (-5, _half)], "2*x**2+10*x")]


@B.kind("reverse", 2, [(0,), (1,), (2,)])
def _(i):
    f, c, w, s = B5[i]
    return P(f"$f(x) = {f}$. $c$-ийн ямар утганд $y = f(x + c)$ нь тэгш функц болох вэ?", f"$f(x) = {f}$. For which $c$ is $y = f(x + c)$ an even function?",
             f"$c = {rat(c)}$", [*[(f"$c = {rat(v)}$", "inside-sign", t) for v, t in w], ("$c = 0$", "unchanged", ("Анхны график $y$ тэнхлэгийн хувьд тэгш хэмтэй биш.", "The first graph is not symmetric about the $y$-axis."))],
             (f"$f$-ийн график $x = {rat(c)}$ шулууны хувьд тэгш хэмтэй. Шинэ график нь $x + c = {rat(c)}$ шулууны хувьд тэгш хэмтэй. Энэ нь $x = 0$ байхын тулд $c = {rat(c)}$.", f"The graph of $f$ is symmetric about $x = {rat(c)}$. The new graph is symmetric about the line $x + c = {rat(c)}$. For this to be $x = 0$ we need $c = {rat(c)}$."),
             ("Тэгш функцийн график $y$ тэнхлэгийн хувьд тэгш хэмтэй. $f$-ийн график ямар шулууны хувьд тэгш хэмтэй вэ?", "The graph of an even function is symmetric about the $y$-axis. About which line is the graph of $f$ symmetric?"),
             [f"Eq(simplify(({s}).subs(x, {v}+{S(c)}) - ({s}).subs(x, -({v})+{S(c)})), 0)" for v in (1, 5, 11)])


@B.kind("multi-step", 3, [(3, 1), (2, -3), (4, 2)])
def _(m, c):
    g = lambda k: f"$y = {m}f(x){tail(k)}$"
    k = c - m * c
    return P(f"$y = f(x)$ графикийн цэг бүрийг босоогоор зөөж, $y = {c}$ шулуунаас ${m}$ дахин хол болгов. Шулууны дээр талын цэг дээр талдаа, доод талын цэг доод талдаа үлдсэн. Шинэ графикийн тэгшитгэлийг $y = a \\cdot f(x) + k$ хэлбэрээр бичээрэй.", f"Every point of the graph of $y = f(x)$ is moved vertically so that it is ${m}$ times as far from the line $y = {c}$. Points above the line stay above it and points below stay below. Write the equation of the new graph in the form $y = a \\cdot f(x) + k$.",
             g(k), [(g(0), "wrong-axis", ("Энэ нь $x$ тэнхлэгээс хэмжсэн сунгалт.", "That is the stretch measured from the $x$-axis.")), (g(c), "distance-missed", ("Өндрийг бүтнээр нь үржүүлжээ. Зөвхөн шулуун хүртэлх зай л үржигдэнэ.", "The whole height was multiplied. Only the distance to the line is multiplied.")), (g(-m * c), "line-forgotten", ("Зайг үржүүлсэн боловч шулууны өндрийг буцааж нэмээгүй байна.", "The distance was multiplied, but the height of the line was not added back."))],
             (f"Шулуунаас дээш хэмжсэн өндөр $f(x) {sg(-c)}$. Шинэ өндөр ${m}(f(x) {sg(-c)}) {sg(c)} = {m}f(x) {sg(k)}$.", f"Measured upwards from the line, the height is $f(x) {sg(-c)}$. The new height is ${m}(f(x) {sg(-c)}) {sg(c)} = {m}f(x) {sg(k)}$."),
             (f"Цэг $y = {c}$ шулуунаас хэдэн нэгж дээр байгааг $f(x)$-ээр бичээрэй.", f"Write in terms of $f(x)$ how far above the line $y = {c}$ a point lies."),
             [f"Eq(expand({m}*(y-({c}))+({c})), {m}*y+({k}))"])


@B.kind("explain", 3, [("a(x^2 - 9) + 2", -3, 3, 2, "x**2-9", 0), ("a(x - 1)(x - 5) - 4", 1, 5, -4, "(x-1)*(x-5)", 3), ("a(x^2 - 4x) + 7", 0, 4, 7, "x**2-4*x", 2)])
def _(f, p, q, k, s, m):
    v = sp.sympify(s).subs(X, m) + k
    return P(f"$a$ ямар ч утгатай байсан $y = {f}$ график хоёр тодорхой цэгийг заавал дайрна. Тэр хоёр цэгийг олоорой.", f"Whatever the value of $a$, the graph of $y = {f}$ passes through the same two points. Find these two points.",
             pts((p, k), (q, k)), [(pts((p, 0), (q, 0)), "forgot-k", ("Гаднах шилжилтийг мартжээ.", "The outside shift was forgotten.")), (pts((m, k), (m, v)), "vertex", (f"$x = {m}$ үеийн өндөр $a$-гаас хамаарч өөрчлөгдөнө.", f"The height at $x = {m}$ changes with $a$.")), (pts((p, -k), (q, -k)), "outside-sign")],
             (f"$a$-гаар үржигдэж байгаа илэрхийлэл $x = {p}$ ба $x = {q}$ үед тэг тул $a$ нөлөөлөхгүй. Тэнд $y = {k}$.", f"The expression multiplied by $a$ is zero at $x = {p}$ and $x = {q}$, so $a$ has no effect there. At both of them $y = {k}$."),
             ("$a$ нөлөөлөхгүй байхын тулд түүгээр үржигдэж байгаа илэрхийлэл хэдтэй тэнцүү байх ёстой вэ?", "What must the expression multiplied by $a$ equal for $a$ to have no effect?"),
             [f"Eq(expand({s}).subs(x, {p}), 0)", f"Eq(expand({s}).subs(x, {q}), 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Хаалт доторх үржүүлэгч", "The factor inside"),
         ("$b$-г хаалтнаас гаргасны дараа л $h$-ийг уншина.", "Read $h$ only after $b$ has been taken out as a factor."),
         ("$f(bx + c)$ хэлбэрт хэвтээ шахалт ба шилжилтийг ялгах.", "Tell the horizontal squeeze from the shift in $f(bx + c)$."),
         ("$y = f(bx)$: $b > 1$ бол график $y$ тэнхлэг рүү $b$ дахин шахагдана, $0 < b < 1$ бол $\\frac{1}{b}$ дахин сунана.", "$y = f(bx)$: for $b > 1$ the graph is squeezed by a factor of $b$ towards the $y$-axis, for $0 < b < 1$ it is stretched by a factor of $\\frac{1}{b}$."))


@C.kind("stripped-drill", 1, [(2, -6), (3, 12), (5, -20)])
def _(b, c):
    h = -c // b
    assert b * h == -c
    e = f"{b}x {sg(c)}"
    s = side(h)
    return P(f"$f$ ямар ч тэгш функц байсан $y = f({e})$ график нэг тодорхой босоо шулууны хувьд заавал тэгш хэмтэй байна. Тэр шулууны тэгшитгэлийг бичээрэй.", f"Whatever even function $f$ is, the graph of $y = f({e})$ is always symmetric about the same vertical line. Write the equation of that line.",
             f"$x = {h}$", [(f"$x = {-c}$", "b-not-out", (f"{W(b, 'acc')} үржигдэхүүн болгон гаргалгүй уншжээ.", f"This was read without taking out the factor ${b}$.")), (f"$x = {-h}$", "inside-sign"), (f"$x = {-c*b}$", "b-multiplied", ("$x$-ийн коэффициентэд хуваахын оронд үржүүлжээ.", "It was multiplied by the coefficient of $x$ instead of divided."))],
             (f"Тэгш функц $f$-ийн график $x = 0$ шулууны хувьд тэгш хэмтэй. $y = f({b}x)$ график ч мөн адил. ${e} = {b}({xh(h)})$ тул график {s[0]} шилжиж, тэгш хэмийн тэнхлэг нь $x = {h}$ болно.", f"The graph of the even function $f$ is symmetric about $x = 0$, and so is the graph of $y = f({b}x)$. Since ${e} = {b}({xh(h)})$, the graph moves {s[1]} and its axis of symmetry becomes $x = {h}$."),
             ("Тэгш функцийн график ямар шулууны хувьд тэгш хэмтэй вэ? Тэр шулуун хаашаа шилжсэнийг олоорой.", "About which line is the graph of an even function symmetric? Find where that line has moved."),
             [f"Eq(expand({b}*(({h})+x)+({c})), {b}*x)", f"Eq(expand({b}*(({h})-x)+({c})), -{b}*x)"])


@C.kind("reverse", 2, [(2, -10), (3, 6), (4, -12)])
def _(b, c):
    e = f"{b}x {sg(c)}"
    s = side(-c)
    return P(f"$y = f(x)$ графикийг эхлээд хэвтээгээр шилжүүлж, дараа нь $y$ тэнхлэг рүү ${b}$ дахин шахахад $y = f({e})$ график гарав. Эхний алхамд хэдэн нэгж баруун тийш шилжүүлсэн бэ? Зүүн тийш бол сөрөг тоо бичээрэй.", f"The graph of $y = f(x)$ was first moved sideways and then squeezed by a factor of ${b}$ towards the $y$-axis. The result was the graph of $y = f({e})$. How many units to the right was the first move? Write a negative number for a move to the left.",
             n(-c), [(n(Q(-c, b)), "order", ("Шахалтыг эхэлж хийсэн бол ингэж шилжүүлнэ. Энд шилжилт эхэнд байна.", "That is the shift when the squeeze comes first. Here the shift comes first.")), (n(c), "inside-sign"), (n(-c * b), "b-multiplied", ("Шахалтын тоогоор үржүүлэх шаардлагагүй. Хариугаа хоёр алхмаар шалгаарай.", "There is no need to multiply by the squeeze factor. Check the result in the two steps."))],
             (f"{s[0]} шилжүүлэхэд $y = f(x {sg(c)})$. Дараа нь шахахад $x$-ийн оронд ${b}x$ орж $y = f({e})$ болно.", f"A move of {s[1]} gives $y = f(x {sg(c)})$. The squeeze then puts ${b}x$ in place of $x$: $y = f({e})$."),
             (f"Шахалт $x$-ийг ${b}x$ болгоно. Түүний өмнө ямар томьёо байсан бэ?", f"The squeeze turns $x$ into ${b}x$. What was the formula before it?"), [f"Eq((x+({c})).subs(x, {b}*x), {b}*x+({c}))"])


@C.kind("direct", 2, [("4x - 12", 4, -12, 8), ("6 - 2x", -2, 6, -4), ("\\frac{x}{3} + 2", Q(1, 3), 2, 1)])
def _(e, b, c, m):
    r = (m - c) / Q(b)
    return P(f"$f$ функц хамгийн их утгаа зөвхөн $x = {m}$ үед авна. $y = {fn(e)}$ функц хамгийн их утгаа $x$-ийн ямар утганд авах вэ?", f"The function $f$ takes its greatest value only at $x = {m}$. At which $x$ does $y = {fn(e)}$ take its greatest value?",
             f"$x = {rat(r)}$", [(f"$x = {rat(Q(b)*m + c)}$", "forward", (f"$x = {m}$ утгыг илэрхийлэлд орлуулжээ. Харин илэрхийлэл өөрөө ${m}$ болох ёстой.", f"$x = {m}$ was put into the expression. The expression itself has to be ${m}$.")), (f"$x = {rat((m + c) / Q(b))}$", "sign", ("Сул гишүүнийг нөгөө талд гаргахдаа тэмдгийг нь өөрчлөөгүй байна.", "The constant changed sides without changing its sign.")), (f"$x = {rat(m / Q(b) - c)}$", "undo-order", ("Сул гишүүнийг $x$-ийн коэффициентэд хуваагаагүй байна.", "The constant was not divided by the coefficient of $x$."))],
             (f"${e} = {m}$ байх ёстой. Эндээс $x = {rat(r)}$.", f"We need ${e} = {m}$. So $x = {rat(r)}$."),
             ("Хаалт доторх илэрхийлэл хэдтэй тэнцэх ёстой вэ?", "What must the expression in the brackets equal?"), [f"Eq({S(b)}*({S(r)}) + ({c}), {m})"])


@C.kind("explain", 2, [("4x - 1", 4, -1, 3, 15), ("5 - 2x", -2, 5, -2, 8), ("\\frac{x}{3} + 2", Q(1, 3), 2, 1, 7)])
def _(e, b, c, u, v):
    D = v - u
    r = D / abs(Q(b))
    x1, x2 = sorted(((u - c) / Q(b), (v - c) / Q(b)))
    assert x2 - x1 == r
    return P(f"$y = f(x)$ график $x$ тэнхлэгийг зөвхөн $x = {u}$ ба $x = {v}$ дээр огтолно. $y = {fn(e)}$ график $x$ тэнхлэгийг огтлох хоёр цэгийн хоорондох зайг олоорой.", f"The graph of $y = f(x)$ crosses the $x$-axis only at $x = {u}$ and $x = {v}$. Find the distance between the two points where the graph of $y = {fn(e)}$ crosses the $x$-axis.",
             n(r), [(n(D), "b-ignored", ("Хаалт доторх үржүүлэгч хэвтээ зайг өөрчилнө.", "The factor inside changes horizontal distances.")), (n(D * abs(Q(b))), "b-inverted", ("Хэвтээ зай хаалт доторх үржүүлэгчээр үржигдэхгүй, түүнд хуваагдана.", "A horizontal distance is divided by the factor inside, not multiplied.")), (n(abs(D - c) / abs(Q(b))), "shift-counted", ("Шилжилтийг бас тооцжээ. Шилжилт хоёр цэгийн хоорондох зайг өөрчилдөггүй.", "The shift was counted too. A shift does not change the distance between two points."))],
             (f"Огтлох цэгүүд ${e} = {u}$ ба ${e} = {v}$ үед гарна. Эндээс $x$ нь ${rat(x1)}$ ба ${rat(x2)}$. Зай нь ${rat(r)}$.", f"The crossings are where ${e} = {u}$ and ${e} = {v}$. This gives $x$ as ${rat(x1)}$ and ${rat(x2)}$. The distance is ${rat(r)}$."),
             ("Шилжилт зайг өөрчлөхгүй. Хаалт доторх үржүүлэгч зайг хэд дахин өөрчлөх вэ?", "A shift keeps distances. How many times does the factor inside change them?"), [f"Eq(Abs({S(x2)}-({S(x1)})), {S(r)})", f"Eq({S(b)}*({S(x1)})+({c}), {u if b > 0 else v})"])


@C.kind("figure", 3, [([(-5, 4), (-1, 0), (5, 2)], 2, -1, 2), ([(-6, -3), (0, 3), (1, 3), (6, -2)], 3, 2, -1), ([(-5, 3), (-1, -1), (3, 3), (6, 0)], -2, 3, 1)])
def _(p, b, c, v):
    us = level(p, v)
    r = sorted((u - c) / Q(b) for u in us)
    e = f"{b}x {sg(c)}" if b > 0 else f"{c} - {-b}x"
    w = [(xs(us), "halfway", ("Энэ нь хаалт доторх илэрхийллийн утгууд. $x$-ийг олох үлдлээ.", "Those are the values of the expression in the brackets. The $x$ still has to be found.")),
         (xs(sorted((u + c) / Q(b) for u in us)), "sign", ("Сул гишүүнийг нөгөө талд гаргахдаа тэмдгийг нь өөрчлөөгүй байна.", "The constant changed sides without changing its sign.")), (xs(r[1:]), "one-missing"), (xs(r[:1]), "one-missing")]
    return P(f"Зурагт $y = f(x)$ функцийн бүтэн графикийг өгчээ. $f({e}) = {v}$ тэгшитгэлийн бүх шийдийг бичээрэй.", f"The figure shows the whole graph of $y = f(x)$. Write all solutions of the equation $f({e}) = {v}$.",
             xs(r), w, (f"Графикаас $f(u) = {v}$ байх $u$ нь {lst(us)}. ${e} = u$ тэгшитгэлүүдээс {xs(r)}.", f"From the graph the $u$ with $f(u) = {v}$ are {lst(us)}. Solving ${e} = u$ for each gives {xs(r)}."),
             (f"Эхлээд график дээр өндөр нь ${v}$ байх бүх цэгийг олоорой.", f"First find every point of the graph whose height is ${v}$."),
             [f"Eq({S(ip(p, b*x_+c))}, {v})" for x_ in r], fig=gr(p))


@C.kind("multi-step", 3, [(X**2 + 4*X, 2, 1, 0), (X**2 - 6*X, 3, -1, 0), (X**2 + X, 2, 2, 1)])
def _(f, b, h, first):
    m = f.coeff(X, 1)
    sub = lambda e: sp.expand(f.subs(X, e))
    g = lambda e: f"$y = {poly(e)}$"
    good, other = (b * X - h, b * (X - h)) if first else (b * (X - h), b * X - h)
    mv = side(h)
    sq = (f"$y$ тэнхлэг рүү ${b}$ дахин шах", f"squeezed by a factor of ${b}$ towards the $y$-axis")
    st = (f"эхлээд {mv[0]} шилжүүлж, дараа нь {sq[0]}ав", f"first moved {mv[1]} and then {sq[1]}") if first else (f"эхлээд {sq[0]}аж, дараа нь {mv[0]} шилжүүлэв", f"first {sq[1]} and then moved {mv[1]}")
    inn = f"{b}x {sg(-h)}" if first else f"{b}(x {sg(-h)})"
    mid = f"({inn})" if not first else f"({inn})"
    full = f"$y = ({inn})^2 {'+' if m > 0 else '-'} {'' if abs(m) == 1 else str(abs(m)) + ' ' + chr(92) + 'cdot '}{mid if first else inn} = {poly(sub(good))}$"
    return P(f"$y = {poly(f)}$ графикийг {st[0]}. Шинэ тэгшитгэлийг хаалт нээж, хялбарчлан бичээрэй.", f"The graph of $y = {poly(f)}$ is {st[1]}. Write the new equation without brackets and simplify it.",
             g(sub(good)), [(g(sub(other)), "order", ("Хоёр алхмын дарааллыг сольжээ.", "The two steps were done in the other order.")), (g(sub(b * X)), "shift-missed", ("Зөвхөн шахалтыг хийжээ. Шилжилт дутуу байна.", "Only the squeeze was done. The shift is missing.")), (g(sub(b * (X + h)) if not first else sub(b * X + h)), "inside-sign")],
             (f"$x$-ийн оронд ${inn}$ бичнэ: {full}.", f"Write ${inn}$ in place of $x$: {full}."),
             ("Алхам бүрийн дараа томьёог бичээрэй. Алхам бүр зөвхөн $x$-ийг солино.", "Write the formula after each step. Every step replaces only $x$."),
             [f"Eq(expand(({f}).subs(x, {good})), {sub(good)})"])


C7 = [(lambda u: u - 1, 1, -1, 3, -2, 3, "3 - 2x", 5), (lambda u: -u / 2 - 1, .5, -4, 2, 2, 2, "2x + 2", 4), (lambda u: u, .5, -3, 2, Q(1, 2), -1, "\\frac{x}{2} - 1", 4)]


@C.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    g, m, u, v, b, c, e, at = C7[i]
    f = lambda t: g(t) + m * (t - u) * (v - t)
    lo, hi = sorted((Q(u - c, b), Q(v - c, b)))
    for t in range(-200, 201):
        x_ = t / 20
        assert (f(b * x_ + c) - g(b * x_ + c) > 1e-9) == (float(lo) + 1e-9 < x_ < float(hi) - 1e-9)
    w = [(both(u, v), "halfway", ("Энэ нь $f(x) > g(x)$ тэнцэтгэл бишийн шийд. Хаалтанд өөр илэрхийлэл байна.", "That is the solution of $f(x) > g(x)$. The brackets hold another expression.")), (both(*sorted((Q(u + c, b), Q(v + c, b)))), "sign", ("Сул гишүүнийг нөгөө талд гаргахдаа тэмдгийг нь өөрчлөөгүй байна.", "The constant changed sides without changing its sign.")), (both(*sorted((b * u + c, b * v + c))), "forward", ("Захын тоонуудыг илэрхийлэлд орлуулжээ. Харин илэрхийлэл өөрөө тэр тоонуудын хооронд байх ёстой.", "The end numbers were put into the expression. The expression itself has to lie between them.")), (f"$x < {rat(lo)}$, $x > {rat(hi)}$", "flip", ("Яг эсрэг хэсгийг авчээ.", "That is exactly the other part."))]
    ineq = f"{fn(e)} > {fn(e, 'g')}"
    return P(f"Зурагт $f$ параболыг ба $g$ шулууныг өгчээ. Тэдгээр $x = {u}$ ба $x = {v}$ үед огтлолцоно. ${ineq}$ тэнцэтгэл бишийг бодож, хариуг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the parabola $f$ and the straight line $g$. They meet at $x = {u}$ and $x = {v}$. Solve ${ineq}$ and write the answer as a double inequality.",
             both(lo, hi), w, (f"Парабол шулуунаас дээр байх нь ${u} < x < {v}$ үед. Иймд ${u} < {e} < {v}$, эндээс {both(lo, hi)}.", f"The parabola is above the line for ${u} < x < {v}$. So ${u} < {e} < {v}$, which gives {both(lo, hi)}."),
             ("Эхлээд $f(x) > g(x)$ байх $x$-ийг графикаас уншаарай.", "First read from the graph where $f(x) > g(x)$."),
             [f"Eq({S(b)}*({S(lo)})+({c}), {u if b > 0 else v})", f"Eq({S(b)}*({S(hi)})+({c}), {v if b > 0 else u})"],
             fig=plane(**two(curve(f, (-6, 6), (-6, 6)), curve(g, (-6, 6), (-6, 6))), points=[(0, f(0), "f"), (at, g(at), "g")]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Нэгдсэн хэлбэр", "The combined form"),
         ("Дотроос гадагш уншина: эхлээд $x$-д, дараа нь $y$-д юу болсныг хараарай.", "Read from the inside out: first what happens to $x$, then what happens to $y$."),
         ("$y = a \\cdot f(b(x - h)) + k$ хэлбэрийг графикаас уншиж, цэг, налалт, томьёонд хэрэглэх.", "Read $y = a \\cdot f(b(x - h)) + k$ from graphs and use it on points, slopes and formulas."),
         ("$f$-ийн $(u,\\ v)$ цэг $\\left(\\frac{u}{b} + h,\\ av + k\\right)$ цэгт очно.", "The point $(u,\\ v)$ of $f$ goes to $\\left(\\frac{u}{b} + h,\\ av + k\\right)$."))


@D.kind("figure", 2, [(2, 1, -1, 1), (-2, -2, 1, 1), (Q(1, 2), -1, -2, 2)])
def _(a, h, k, s):
    f = lambda a, h, k: f"$y = {co(a, f'({xh(h)})^3')} {sg(k)}$"
    x2, y2 = h + s, a * s ** 3 + k
    pw = "a" if s == 1 else f"{s ** 3}a"
    return P("Зурагт $y = x^3$ графикийг хувиргаж гаргасан муруйг өгчээ. Тэмдэглэсэн хоёр цэгийн зүүн талынх нь муруйн тэгш хэмийн төв. Тэгшитгэлийг $y = a(x - h)^3 + k$ хэлбэрээр бичээрэй.", "The curve in the figure comes from the graph of $y = x^3$. The left one of the two marked points is the centre of symmetry of the curve. Write its equation in the form $y = a(x - h)^3 + k$.",
             f(a, h, k), [(f(a, -h, k), "inside-sign"), (f(-a, h, k), "a-sign", ("Төвөөс баруун тийш явахад муруй эсрэг чиглэлд хөдөлж байна.", "To the right of the centre the curve goes the other way.")), (f(a, h, -k), "outside-sign")],
             (f"Төв нь ${pt(h, k)}$ тул $h = {h}$, $k = {k}$. ${pt(x2, y2)}$ цэгээс ${rat(y2)} = {pw} {sg(k)}$, $a = {rat(a)}$.", f"The centre is ${pt(h, k)}$, so $h = {h}$ and $k = {k}$. From ${pt(x2, y2)}$: ${rat(y2)} = {pw} {sg(k)}$, so $a = {rat(a)}$."),
             ("Төв $h$ ба $k$-г, нөгөө цэг $a$-г өгнө.", "The centre gives $h$ and $k$, the other point gives $a$."), [f"Eq({S(a)}*({x2}-({h}))**3+({k}), {S(y2)})"],
             fig=plane(paths=curve(lambda t: float(a) * (t - h) ** 3 + k, (-6, 6), (-6, 6), 160), points=[(h, k), (float(x2), float(y2))]))


@D.kind("figure", 3, [(1, 4, -2, 0), (-2, 1, 3, 0), (2, 5, -4, 1)])
def _(a, h, k, x2):
    f = lambda a, h, k: f"$y = {co(a, f'\\sqrt{{{h} - x}}')} {sg(k)}$"
    y2 = a * sp.sqrt(h - x2) + k
    ro = f"a\\sqrt{{{h - x2}}} {sg(k)}"
    return P("Зурагт $y = \\sqrt{x}$ графикийг хувиргаж гаргасан муруйг өгчээ. Тэмдэглэсэн цэгүүдийн нэг нь муруйн эхлэл. Тэгшитгэлийг $y = a\\sqrt{h - x} + k$ хэлбэрээр бичээрэй.", "The curve in the figure comes from the graph of $y = \\sqrt{x}$. One of the marked points is where the curve starts. Write its equation in the form $y = a\\sqrt{h - x} + k$.",
             f(a, h, k), [(f"$y = {co(a, f'\\sqrt{{{xh(h)}}}')} {sg(k)}$", "mirror", (f"Энэ муруй $x \\ge {h}$ үед байрлана. Зурагт муруй эхлэлээсээ зүүн тийш явж байна.", f"That curve exists only for $x \\ge {h}$. The one in the figure runs to the left of its start.")), (f(-a, h, k), "a-sign"), (f(a, h, -k), "outside-sign")],
             (f"Эхлэл ${pt(h, k)}$ тул $h = {h}$, $k = {k}$. ${pt(x2, y2)}$ цэгээс ${rat(y2)} = {ro}$, $a = {a}$.", f"The start is ${pt(h, k)}$, so $h = {h}$ and $k = {k}$. From ${pt(x2, y2)}$: ${rat(y2)} = {ro}$, so $a = {a}$."),
             ("Муруйн эхлэлд язгуур доорх илэрхийлэл тэг байна.", "At the start of the curve the expression under the root is zero."), [f"Eq({a}*sqrt({h}-({x2}))+({k}), {S(y2)})", f"Eq({a}*sqrt({h}-({h}))+({k}), {k})"],
             fig=plane(paths=curve(lambda t: a * max(h - t, 0) ** .5 + k, (-6, h), (-6, 6), 160), points=[(h, k), (x2, float(y2))]))


@D.kind("figure", 3, [([(-6, 0), (-4, 2), (0, 0)], 2, 2, 4), ([(-1, 0), (0, -3), (2, 0)], -1, Q(1, 2), -4), ([(0, 0), (4, 4), (6, 0)], Q(-1, 2), 2, -5)])
def _(p, a, b, h):
    q = [(Q(x) / b + h, Q(a) * y) for x, y in p]
    assert all(v.q == 1 and -6 <= v <= 6 for t in q for v in t)
    # an uneven triangle: a mirror image could not fit, so a, b and h are unique
    assert p[1][0] - p[0][0] != p[2][0] - p[1][0]
    g = lambda a, b, h: f"$g(x) = {af(a, f'{rat(b)}({xh(h)})', 0)}$"
    w1, w2 = p[2][0] - p[0][0], q[2][0] - q[0][0]
    return P("Зурагт $f$ ба $g$ функцийн бүтэн графикийг өгчээ. $g(x)$-ийг $f$-ээр илэрхийлж, $b > 0$ байхаар $g(x) = a \\cdot f(b(x - h))$ хэлбэрээр бичээрэй.", "The figure shows the whole graphs of $f$ and $g$. Write $g(x)$ in terms of $f$ in the form $g(x) = a \\cdot f(b(x - h))$ with $b > 0$.",
             g(a, b, h), [(g(a, 1 / Q(b), h), "b-inverted", (f"$g$-ийн график $f$-ийнхээс {'нарийн' if b > 1 else 'өргөн'}. $b$-г урвуугаар авчээ.", f"The graph of $g$ is {'narrower' if b > 1 else 'wider'} than that of $f$. The value of $b$ was turned upside down.")), (g(a, b, -h), "inside-sign"), (g(-a, b, h), "a-sign")],
             (f"Өргөн нь ${w1}$ байснаа ${w2}$ болсон тул $b = {rat(b)}$. Оройн $y$ нь ${p[1][1]}$ байснаа ${q[1][1]}$ болсон тул $a = {rat(a)}$. Зүүн зах: ${rat(b)}({q[0][0]} - h) = {p[0][0]}$, $h = {h}$.", f"The width was ${w1}$ and is now ${w2}$, so $b = {rat(b)}$. The $y$ of the corner was ${p[1][1]}$ and is now ${q[1][1]}$, so $a = {rat(a)}$. The left end: ${rat(b)}({q[0][0]} - h) = {p[0][0]}$, so $h = {h}$."),
             ("Өргөн нь $b$-г, өндөр нь $a$-г өгнө. $h$-ийг хамгийн сүүлд олоорой.", "The widths give $b$ and the heights give $a$. Find $h$ last."),
             [t for (x, y), (u, v) in zip(p, q) for t in (f"Eq({S(b)}*({S(u)}-({h})), {x})", f"Eq({S(a)}*({y}), {S(v)})")], fig=gr(p, q, points=[(*p[1], "f"), (*q[1], "g")]))


D4 = [([(-6, 3), (-4, -1), (2, 2), (5, -4)], 1, -3, 2, 0, 1, "2x"), ([(-5, 0), (-1, 4), (2, -2), (6, 0)], 1, Q(1, 2), -1, 0, 3, "-x"), ([(-5, 2), (-3, -2), (3, 2), (5, -3)], 1, 6, Q(1, 2), -1, 0, "\\frac{x}{2} - 1")]


@D.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    p, j, a, b, c, k, e = D4[i]
    (x1, y1), (x2, y2) = p[j], p[j + 1]
    m = Q(y2 - y1, x2 - x1)
    r = a * Q(b) * m
    gx = [(Q(x) - c) / Q(b) for x in (x1, x2)]
    assert (a * Q(y2) - a * Q(y1)) / (gx[1] - gx[0]) == r
    br = fn(e)
    g = f"{co(a, br)}{tail(k)}"
    w = [(n(a * m), "b-ignored", ("Хаалт доторх үржүүлэгч хэвтээ зайг өөрчилдөг тул налалтад бас нөлөөлнө.", "The factor inside changes the horizontal distance, so it changes the slope too.")), (n(m), "unchanged", ("Энэ нь $AB$ хэрчмийн өөрийнх нь налалт.", "That is the slope of $AB$ itself.")),
         (n(a * m / Q(b)), "b-inverted", ("Хаалт доторх үржүүлэгчийг урвуугаар хэрэглэжээ. " + ("Энд хэвтээ зай багасах тул хэрчим илүү эгц болно." if abs(b) > 1 else "Энд хэвтээ зай ихсэх тул налалт багасна."), "The factor inside was used upside down. " + ("Here the horizontal distance gets smaller, so the segment gets steeper." if abs(b) > 1 else "Here the horizontal distance gets larger, so the slope gets smaller."))), (n(Q(b) * m), "forgot-a")]
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. Графикийг $y = {g}$ график болгон хувиргахад $AB$ хэрчим өөр хэрчим болно. Шинэ хэрчмийн налалтыг олоорой.", f"The figure shows the graph of $y = f(x)$. When it is transformed into the graph of $y = {g}$, the segment $AB$ becomes another segment. Find the slope of the new segment.",
             n(r), w, (f"$AB$-ийн налалт ${rat(m)}$. Босоо өөрчлөлт ${rat(a)}$ тоогоор үржигдэж, хэвтээ өөрчлөлт ${rat(b)}$ тоонд хуваагдана. Налалт ${rat(a)} \\cdot {par(b)} \\cdot {par(m)} = {rat(r)}$.", f"The slope of $AB$ is ${rat(m)}$. The vertical change is multiplied by ${rat(a)}$ and the horizontal change is divided by ${rat(b)}$. The slope is ${rat(a)} \\cdot {par(b)} \\cdot {par(m)} = {rat(r)}$."),
             ("Налалт нь босоо өөрчлөлтийг хэвтээ өөрчлөлтөд хуваасан ногдвор. Хоёуланг нь тус тусад нь бодоорой.", "A slope is the vertical change divided by the horizontal change. Treat the two separately."),
             [f"Eq(({S(a)}*({y2}) - {S(a)}*({y1}))/({S(gx[1])}-({S(gx[0])})), {S(r)})"], fig=gr(p, points=[(x1, y1, "A"), (x2, y2, "B")]))


@D.kind("figure", 3, [([(-4, 1), (-1, 4), (5, -2)], -2, 3, -1, 4), ([(-4, -3), (0, 3), (3, 0)], -1, 2, 0, 3), ([(-5, 3), (-2, -1), (1, 5), (4, 2)], -3, Q(1, 2), 0, -2)])
def _(p, a, b, c, k):
    lo, hi = min(p, key=lambda t: t[1]), max(p, key=lambda t: t[1])
    to = lambda q: ((Q(q[0]) - c) / Q(b), a * q[1] + k)
    r = to(lo)
    assert all(to(q)[1] < r[1] for q in p if q != lo)
    e = f"{rat(b)}x{tail(c)}" if Q(b).q == 1 else "\\frac{x}{2}"
    br = fn(e)
    g = f"{co(a, br)} {sg(k)}"
    V = lambda q: f"${pt(*q)}$"
    ay = f"-{par(lo[1])}" if a == -1 else f"{a} \\cdot {par(lo[1])}"
    return P(f"Зурагт $y = f(x)$ функцийн бүтэн графикийг өгчээ. $y = {g}$ графикийн хамгийн өндөр цэгийн координатыг олоорой.", f"The figure shows the whole graph of $y = f(x)$. Find the coordinates of the highest point of the graph of $y = {g}$.",
             V(r), [(V(to(hi)), "a-sign", ("Гаднах үржүүлэгч сөрөг тул $f$-ийн хамгийн өндөр цэг хамгийн доод цэг болно.", "The factor outside is negative, so the highest point of $f$ becomes the lowest.")), (V((Q(b) * lo[0] + c, r[1])), "forward", ("$f$-ийн цэгийн $x$-ийг илэрхийлэлд орлуулжээ. Илэрхийлэл өөрөө тэр тоотой тэнцэх ёстой.", "The $x$ of the point of $f$ was put into the expression. The expression itself has to equal that number.")), (V((lo[0], r[1])), "inside-ignored", ("Хаалт доторх илэрхийлэл хэвтээ байрлалыг өөрчилнө.", "The expression in the brackets changes the horizontal position."))],
             (f"Үржүүлэгч сөрөг тул $f$-ийн хамгийн доод цэг {V(lo)} хамгийн өндөр цэг болно. ${e} = {lo[0]}$, $x = {rat(r[0])}$. $y = {ay} {sg(k)} = {rat(r[1])}$.", f"The factor is negative, so the lowest point {V(lo)} of $f$ becomes the highest. ${e} = {lo[0]}$ gives $x = {rat(r[0])}$, and $y = {ay} {sg(k)} = {rat(r[1])}$."),
             ("$f$-ийн ямар цэг сөрөг тоогоор үржүүлэхэд хамгийн өндөрт гарах вэ?", "Which point of $f$ ends up highest after multiplying by a negative number?"),
             [f"Eq({S(b)}*({S(r[0])})+({c}), {lo[0]})", f"Eq(Max({', '.join(str(a*q[1]+k) for q in p)}), {r[1]})"], fig=gr(p))


@D.kind("figure", 2, [(3, 1, 2, 28), (-2, 10, -3, 23), (1, -5, 4, 37)])
def _(h, k, a, x_):
    s = int(sp.sqrt(x_ - h))
    r = a * s + k
    ds = (0, 1, 4, 9)
    t = table(["$x$", *[f"${h+d}$" for d in ds]], [["$y$", *[n(a * int(d ** .5) + k) for d in ds]]])
    return P(f"Хүснэгтэд $y = a\\sqrt{{x - h}} + k$ функцийн утгуудыг өгчээ. График нь $x = {h}$ үед эхэлдэг. $x = {x_}$ үеийн $y$-ийг олоорой.{t}", f"The table gives values of a function $y = a\\sqrt{{x - h}} + k$. Its graph starts at $x = {h}$. Find $y$ at $x = {x_}$.{t}",
             n(r), [(n(k + 4 * a), "next-step", ("Дараагийн алхмыг л нэмжээ. $x$-ийн утгууд ижил зайтай биш.", "That only adds the next step. The values of $x$ are not evenly spaced.")), (n(a * s), "forgot-k"), (n(s + k), "forgot-a")],
             (f"Эхний баганаас $h = {h}$, $k = {k}$. Дараагийн баганаас $a {sg(k)} = {a+k}$, $a = {a}$. $x = {x_}$ үед $y = {a}\\sqrt{{{x_-h}}} {sg(k)} = {r}$.", f"The first column gives $h = {h}$ and $k = {k}$. The next one gives $a {sg(k)} = {a+k}$, so $a = {a}$. At $x = {x_}$, $y = {a}\\sqrt{{{x_-h}}} {sg(k)} = {r}$."),
             ("Эхний багана $h$ ба $k$-г шууд өгнө.", "The first column gives $h$ and $k$ at once."), [f"Eq({a}*sqrt({x_}-({h}))+({k}), {r})", f"Eq({a}*sqrt({h+9}-({h}))+({k}), {3*a+k})"])


@D.kind("reverse", 3, [(X**2 - 2*X, 3, -1, 5), (X**2 + X, -1, 2, -4), (X**2 + 4*X, 2, 3, 1)])
def _(f, h, a, k):
    g = sp.expand(a * f.subs(X, X - h) + k)
    how = ("$x$ тэнхлэгийн хувьд тэгш хэмээр хувиргаад", "reflected in the $x$-axis") if a == -1 else (f"босоо чиглэлд ${a}$ дахин сунгаад", f"stretched vertically by a factor of ${a}$")
    s, u = side(h), up(k)
    L = lambda e: f"$f(x) = {poly(e)}$"
    mid = sp.expand((g - k) / a)
    und = (f"${sg(-k)[0]} {abs(k)}$",) * 2
    step = ("Бүх тэмдгийг сольж буцаан тэгш хэмээр хувиргахад", "Undoing the reflection by changing every sign gives") if a == -1 else (f"Босоо чиглэлд ${a}$ дахин шахахад", f"Undoing the stretch by dividing by ${a}$ gives")
    return P(f"$y = f(x)$ графикийг {s[0]} шилжүүлж, {how[0]}, {u[0]} шилжүүлэхэд $y = {poly(g)}$ график гарав. $f(x)$-ийг олж хялбарчлаарай.", f"The graph of $y = f(x)$ was moved {s[1]}, then {how[1]}, then moved {u[1]}. The result is the graph of $y = {poly(g)}$. Find $f(x)$ and simplify it.",
             L(f), [(L((g / a - k).subs(X, X + h)), "undo-order", ("Хамгийн сүүлд хийсэн алхмыг эхэлж буцаах ёстой.", "The step done last has to be undone first.")), (L(mid.subs(X, X - h)), "inside-sign", ("Хэвтээ шилжилтийг буцаахын оронд дахин нэг удаа хийжээ.", "The sideways shift was done once more instead of being undone.")), (L(mid), "shift-missed", ("Хэвтээ шилжилтийг буцаагаагүй байна.", "The sideways shift has not been undone."))],
             (f"Сүүлийн алхмаас эхэлж буцаана. Босоо шилжилтийг буцаахад ${poly(g-k)}$. {step[0]} ${poly(mid)}$. $x$-ийн оронд $x {sg(h)}$ бичихэд ${poly(f)}$.", f"Begin with the last step. Undoing the vertical shift gives ${poly(g-k)}$. {step[1]} ${poly(mid)}$. Writing $x {sg(h)}$ in place of $x$ gives ${poly(f)}$."),
             ("Алхмуудыг төгсгөлөөс нь эхлэн нэг нэгээр нь буцаагаарай.", "Undo the steps one by one, beginning with the last."), [f"Eq(expand({a}*(({f}).subs(x, x-({h})))+({k})), {g})"])


# ---------------------------------------------------------------- E
EE = Part("E", 2, ("Абсолют утга ба график", "Absolute value and graphs"),
          ("Абсолют утга гадна байна уу, дотор байна уу гэдгийг эхлээд хараарай.", "Look first whether the absolute value is outside or inside."),
          ("$|f(x)|$, $f(|x|)$ ба хэд хэдэн абсолют утгатай функцийн графиктай ажиллах.", "Work with the graphs of $|f(x)|$, $f(|x|)$ and sums of absolute values."),
          ("$|f(x)|$: графикийн $x$ тэнхлэгээс доорх хэсэг дээш эргэнэ. $f(|x|)$: $x \\ge 0$ хэсэг $y$ тэнхлэгийн нөгөө талд давтагдана.", "$|f(x)|$: the part below the $x$-axis is turned up. $f(|x|)$: the part with $x \\ge 0$ is repeated on the other side of the $y$-axis."))


@EE.kind("figure", 1, [([(-5, -1), (-3, -5), (1, 3), (4, 0)], 1), ([(-5, 4), (-1, -3), (2, 2), (5, 1)], -1), ([(-4, 2), (-1, -4), (2, 5), (5, -1)], 1)])
def _(p, s):
    hi, lo = max(b for _, b in p), min(b for _, b in p)
    r, o = (2 * hi, -2 * lo) if s > 0 else (-2 * lo, 2 * hi)
    e = "|f(x)| + f(x)" if s > 0 else "|f(x)| - f(x)"
    assert max(abs(ip(p, Q(t, 60))) + s * ip(p, Q(t, 60)) for t in range(60 * p[0][0], 60 * p[-1][0] + 1)) == r
    zero, twice = (("сөрөг", "negative"), ("эерэг", "positive"))[::s]
    wh = ("энэ нийлбэр", "this sum") if s > 0 else ("энэ ялгавар", "this difference")
    return P(f"Зурагт $y = f(x)$ функцийн бүтэн графикийг өгчээ. $y = {e}$ функцийн хамгийн их утгыг олоорой.", f"The figure shows the whole graph of $y = f(x)$. Find the greatest value of $y = {e}$.",
             n(r), [(n(o), "wrong-part", (f"$f(x)$ {zero[0]} үед {wh[0]} тэг болно.", f"Where $f(x)$ is {zero[1]}, {wh[1]} is zero.")), (n(hi - lo), "two-places", ("Хамгийн их ба хамгийн бага утгыг хольжээ. Хоёр гишүүнийг нэг ижил $x$ дээр бодно.", "The greatest and the least value were mixed. Both terms are taken at the same $x$.")), (n(r // 2), "halfway", ("Хоёр гишүүний нэгийг л тооцжээ.", "Only one of the two terms was counted."))],
             (f"$f(x)$ {zero[0]} бол {wh[0]} $0$. $f(x)$ {twice[0]} бол $2|f(x)|$. Хамгийн их нь $2 \\cdot {r//2} = {r}$.", f"Where $f(x)$ is {zero[1]}, {wh[1]} is $0$. Where it is {twice[1]}, we get $2|f(x)|$. The greatest is $2 \\cdot {r//2} = {r}$."),
             ("$f(x)$ эерэг ба сөрөг байх хоёр тохиолдлыг тусад нь бодоорой.", "Treat the cases of positive and negative $f(x)$ separately."),
             [f"Eq(Max({', '.join(str(abs(b)+s*b) for _, b in p)}), {r})"], fig=gr(p))


@EE.kind("figure", 2, [([(-5, -3), (-2, 0), (1, 3), (5, -3)], "|f(x)| = f(x)", "="), ([(-4, 1), (-3, 0), (0, -3), (4, 1), (5, 4)], "|f(x)| = -f(x)", "="), ([(-5, 4), (-1, 0), (2, -3), (4, 3), (5, 2)], "|f(x)| > f(x)", "<")])
def _(p, e, c):
    z = level(p, 0)
    assert len(z) == 2
    r = both(*z, c, c)
    test, sgn = {"|f(x)| = f(x)": (lambda v: abs(v) == v, "$f(x) \\ge 0$"), "|f(x)| = -f(x)": (lambda v: abs(v) == -v, "$f(x) \\le 0$"), "|f(x)| > f(x)": (lambda v: abs(v) > v, "$f(x) < 0$")}[e]
    for t in range(12 * p[0][0], 12 * p[-1][0] + 1):
        t = Q(t, 12)
        assert test(ip(p, t)) == (z[0] <= t <= z[1] if c == "=" else z[0] < t < z[1])
    oc = "<" if c == "=" else "="
    return P(f"Зурагт $y = f(x)$ функцийн бүтэн графикийг өгчээ. ${e}$ байх бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the whole graph of $y = f(x)$. Write every $x$ with ${e}$ as a double inequality.",
             r, [(both(*z, oc, oc), "ends", ("Захын хоёр цэгт $f(x) = 0$. Тэнд нөхцөл биелэх эсэхийг шалгаарай.", "At the two ends $f(x) = 0$. Check whether the condition holds there.")), (both(p[0][0], p[-1][0], "=", "="), "always-true", ("Энэ нь бүтэн тодорхойлогдох муж. Графикийн нэг хэсэгт нөхцөл биелэхгүй.", "That is the whole domain. On a part of the graph the condition fails.")), (f"$x < {rat(z[0])}$, $x > {rat(z[1])}$", "wrong-part", ("Яг эсрэг хэсгийг авчээ.", "That is exactly the other part."))],
             (f"Энэ нөхцөл {sgn} үед л биелнэ. Графикаас {r}.", f"The condition holds only where {sgn}. From the graph {r}."),
             ("Нөхцөл $f(x)$-ийн ямар тэмдэгт биелэхийг эхлээд бодоорой.", "First decide for which sign of $f(x)$ the condition holds."), [f"Eq({S(ip(p, v))}, 0)" for v in z], fig=gr(p))


@EE.kind("multi-step", 3, [(3, 5), (2, 1), (4, 10)])
def _(p, c):
    lo = c - p * p
    f = f"x^2 - {2*p}|x| + {c}"

    def cnt(k):
        d = Q(k) - lo
        r = [t for t in ({p + sp.sqrt(d), p - sp.sqrt(d)} if d >= 0 else set()) if t >= 0]
        return len({t for q in r for t in (q, -q)})
    assert [cnt(k) for k in (lo - 1, lo, lo + Q(1, 3), c - Q(1, 3), c, c + 1)] == [0, 2, 4, 4, 3, 2]
    K = lambda a, b, l="<", r="<": both(a, b, l, r, "k")
    return P(f"${f} = k$ тэгшитгэл яг $4$ өөр шийдтэй байх $k$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Write, as a double inequality, all values of $k$ for which the equation ${f} = k$ has exactly $4$ different solutions.",
             K(lo, c), [(f"$k > {lo}$", "upper-end", (f"$k > {c}$ үед хэвтээ шулуун графикийг хоёр л цэгээр огтолно.", f"For $k > {c}$ the horizontal line cuts the graph at two points only.")), (K(lo, c, "=", "="), "ends", (f"$k = {lo}$ үед $2$, $k = {c}$ үед $3$ шийдтэй.", f"There are $2$ solutions at $k = {lo}$ and $3$ at $k = {c}$.")), (K(0, c), "axis", (f"$k$ сөрөг байж болно. Графикийн хамгийн доод хоёр цэгийн өндөр ${lo}$.", f"$k$ may be negative. The two lowest points of the graph have height ${lo}$."))],
             (f"$x \\ge 0$ үед график $y = (x - {p})^2 {sg(lo)}$, зүүн талд нь түүний тэгш хэмтэй хэсэг бий. Хамгийн доод өндөр ${lo}$, $y$ тэнхлэг дээрх өндөр ${c}$. Хэвтээ шулуун энэ хоёр өндрийн хооронд байвал графикийг $4$ цэгээр огтолно.", f"For $x \\ge 0$ the graph is $y = (x - {p})^2 {sg(lo)}$, and its mirror image is on the left. The lowest height is ${lo}$ and the height on the $y$-axis is ${c}$. Between these two a horizontal line meets the graph at $4$ points."),
             ("$x \\ge 0$ хэсгийг зураад $y$ тэнхлэгийн хувьд тэгш хэмээр хувиргаарай.", "Sketch the part with $x \\ge 0$ and reflect it in the $y$-axis."),
             [f"Eq({p}**2 - {2*p}*{p} + {c}, {lo})", f"Eq(0**2 - {2*p}*0 + {c}, {c})"])


@EE.kind("figure", 3, [(-1, 3, -2), (-4, 1, -3), (-2, 1, -4)])
def _(p, q, c):
    f = lambda t: abs(t - p) + abs(t - q) + c
    bot = q - p + c
    path = [(t, f(t)) for t in sorted({-6, 6, p, q, p - (6 - bot) / 2, q + (6 - bot) / 2}) if -6 <= t <= 6 and f(t) <= 6 + 1e-9]
    return P("Зурагт $y = |x - p| + |x - q| + c$ функцийн графикийг өгчээ. $p < q$. $(p,\\ q,\\ c)$ гурвалыг бичээрэй.", "The figure shows the graph of $y = |x - p| + |x - q| + c$ with $p < q$. Write the triple $(p,\\ q,\\ c)$.",
             tr(p, q, c), [(tr(p, q, bot), "height-as-c", (f"${bot}$ нь хэвтээ хэсгийн өндөр. Тэнд хоёр абсолют утгын нийлбэр тэг биш, $q - p$ байна.", f"${bot}$ is the height of the flat part. There the two absolute values add up to $q - p$, not to zero.")), (tr(-q, -p, c), "inside-sign", ("Хугарах цэгүүдийн тэмдгийг эсрэгээр уншжээ.", "The signs of the bending points were read the wrong way.")), (tr(p, q, p - q), "c-guessed", ("Ийм $c$ авбал хэвтээ хэсэг $x$ тэнхлэг дээр оршино. Зураг дээрх өндрийг хараарай.", "With this $c$ the flat part would lie on the $x$-axis. Look at its height in the figure."))],
             (f"График $x = {p}$ ба $x = {q}$ дээр хугарна. Тэдний хооронд $|x - p| + |x - q| = q - p = {q-p}$. Өндөр нь ${bot}$ тул $c = {bot} - {q-p} = {c}$.", f"The graph bends at $x = {p}$ and $x = {q}$. Between them $|x - p| + |x - q| = q - p = {q-p}$. The height there is ${bot}$, so $c = {bot} - {q-p} = {c}$."),
             ("График хугарах цэгт абсолют утгуудын нэг нь тэг болно.", "Where the graph bends, one of the absolute values is zero."),
             [f"Eq(Abs({t}-({p}))+Abs({t}-({q}))+({c}), {bot})" for t in (p, q)], fig=gr(path))


@EE.kind("figure", 3, [(2, 6), (-1, 5), (3, 7)])
def _(h, k):
    r = Q(k * k - h * h, 2)
    a, b = Q(h + k, 2), Q(h - k, 2)
    V = [(0, 0), (a, abs(a)), (h, k), (b, abs(b))]
    assert all(abs(x) == k - abs(x - h) for x in (a, b))
    assert abs(sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(V, V[1:] + V[:1]))) / 2 == r
    side_ = lambda v: co(v, "\\sqrt{2}")
    return P(f"Зурагт $y = |x|$ ба $y = {k} - |{xh(h)}|$ функцийн графикуудыг өгчээ. Тэдгээр нь тэгш өнцөгт үүсгэнэ. Тэгш өнцөгтийн талбайг олоорой.", f"The figure shows the graphs of $y = |x|$ and $y = {k} - |{xh(h)}|$. They enclose a rectangle. Find the area of the rectangle.",
             n(r), [(n(Q(k * k, 2)), "square", ("Дээд графикийн буланг доод булангийн яг дээр байгаа мэт бодсон байна. Тэр нь хажуу тийш шилжсэн.", "That treats the corner of the upper graph as lying exactly above the lower corner. It is shifted sideways.")), (n((a - b) * k), "bounding-box", ("Энэ нь дүрсийг бүтнээр нь багтаасан, талууд нь тэнхлэгтэй параллел тэгш өнцөгтийн талбай.", "That is the area of the box with sides parallel to the axes around the whole shape.")), (n(Q(k * k + h * h, 2)), "sign", ("Хажуу тийш шилжихэд талбай ихсэхгүй, багасна.", "The sideways shift makes the area smaller, not larger."))],
             (f"Графикууд ${pt(*V[1])}$ ба ${pt(*V[3])}$ цэгт огтлолцоно. Эх цэгээс эдгээр цэг хүртэлх талуудын урт ${side_(abs(a))}$ ба ${side_(abs(b))}$. Талбай ${rat(abs(a))} \\cdot {rat(abs(b))} \\cdot 2 = {rat(r)}$.", f"The graphs meet at ${pt(*V[1])}$ and ${pt(*V[3])}$. The sides from the origin to these points have lengths ${side_(abs(a))}$ and ${side_(abs(b))}$. The area is ${rat(abs(a))} \\cdot {rat(abs(b))} \\cdot 2 = {rat(r)}$."),
             ("Хоёр графикийн огтлолцох цэгүүдийг олоорой. Тэр цэгүүд координатын эхээс ямар зайтай вэ?", "Find where the two graphs meet. How far are those points from the origin?"),
             [f"Eq(Abs({S(t)}), {k}-Abs({S(t)}-({h})))" for t in (a, b)] + [f"Eq({S(abs(a))}*sqrt(2)*{S(abs(b))}*sqrt(2), {S(r)})"],
             fig=gr([(-6, 6), (0, 0), (6, 6)], [(-6, k - abs(-6 - h)), (h, k), (6, k - abs(6 - h))], y=(-4, 8), blue=[1]))


@EE.kind("figure", 3, [(2, -4, -3), (-1, 3, -4), (Q(1, 2), 1, -6)])
def _(m, c, x_):
    r = m * x_ + c
    gx = -m * x_ + c
    f = f"{co(m, 'x')} {sg(c)}"
    ed = min(Q(6), (6 - c) / Q(m) if m > 0 else (-6 - c) / Q(m))
    return P(f"$f$ нь шугаман функц. Зурагт $y = f(|x|)$ функцийн графикийг өгчээ. $f({x_})$ утгыг олоорой.", f"$f$ is a linear function. The figure shows the graph of $y = f(|x|)$. Find the value $f({x_})$.",
             n(r), [(n(gx), "abs-value-read", (f"Графикийг $x = {x_}$ дээр уншвал $f(|{x_}|) = f({-x_})$ гарна.", f"Reading the graph at $x = {x_}$ gives $f(|{x_}|) = f({-x_})$.")), (n(m * x_), "forgot-c", ("Сул гишүүнийг мартжээ.", "The constant term was forgotten.")), (n(-gx), "wrong-symmetry", ("$f$ сондгой функц биш.", "$f$ is not an odd function."))],
             (f"$x \\ge 0$ үед $f(|x|) = f(x)$. Графикийн баруун талаас $f(x) = {f}$. $f$ шугаман тул энэ томьёо бүх $x$-д үнэн: $f({x_}) = {rat(r)}$.", f"For $x \\ge 0$, $f(|x|) = f(x)$. The right half of the graph gives $f(x) = {f}$. As $f$ is linear, this rule holds for every $x$: $f({x_}) = {rat(r)}$."),
             ("Графикийн аль тал нь $f$-ийн өөрийнх нь графиктай давхцах вэ?", "On which side does the graph agree with the graph of $f$ itself?"), [f"Eq({S(m)}*({x_})+({c}), {S(r)})", f"Eq({S(m)}*Abs({x_})+({c}), {S(gx)})"], fig=gr([(-ed, m * ed + c), (0, c), (ed, m * ed + c)]))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Хэсэгчилсэн функцийн график", "Graphs of piecewise functions"),
          ("Хувиргалт хийхэд битүү цэг битүү хэвээр, онгорхой цэг онгорхой хэвээр үлдэнэ.", "In a transformation a closed dot stays closed and an open circle stays open."),
          ("Үсрэлттэй ба хэд хэдэн дүрэмтэй функцийн графикийг хувиргах.", "Transform graphs with jumps and with several rules."),
          ("Оролт аль дүрэмд хамаарахыг эхлээд шийднэ. Битүү цэг графикт орно, онгорхой цэг орохгүй.", "First decide which rule the input belongs to. A closed dot is on the graph, an open circle is not."))

# left piece, right piece, is the right end closed?, g, x, input of f, a, k
F1 = [([(-5, -1), (1, 5)], [(1, -1), (5, 3)], True, "f(x + 2) - 1", -1, "-1+2", 1, -1), ([(-4, 4), (-1, 1)], [(-1, -3), (4, 2)], False, "-2f(x - 3)", 2, "2-3", -2, 0), ([(-5, 1), (2, 4)], [(2, -3), (5, 0)], True, "f(-x) + 2", -2, "-(-2)", 1, 2)]


@FF.kind("figure", 1, [(0,), (1,), (2,)])
def _(i):
    l, r, right, g, x_, inp, a, k = F1[i]
    c = r[0][0]
    good, bad = (r[0][1], l[1][1]) if right else (l[1][1], r[0][1])
    v = a * good + k
    line = f"g({x_}) = " + (f"{good}{tail(k)}" if a == 1 else f"{a} \\cdot {par(good)}") + f" = {v}"
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. $g(x) = {g}$ бол $g({x_})$ утгыг олоорой.", f"The figure shows the graph of $y = f(x)$, and $g(x) = {g}$. Find the value $g({x_})$.",
             n(v), [(n(a * bad + k), "open-end", ("Онгорхой цэгийн өндрийг авчээ. Тэр цэг графикт орохгүй.", "That uses the height of the open circle. That point is not on the graph.")), (n(good), "halfway", (f"Энэ нь $f({c})$. Гаднах үйлдэл үлдлээ.", f"That is $f({c})$. The step outside is still left.")), (n(bad), "open-end-raw", ("Онгорхой цэгийн өндрийг авсан, бас гаднах үйлдлийг хийгээгүй байна.", "That is the height of the open circle, and the step outside was not done."))],
             (f"$x = {x_}$ үед $f$-ийн оролт ${c}$. Битүү цэгээс $f({c}) = {good}$. ${line}$.", f"At $x = {x_}$ the input of $f$ is ${c}$. The closed dot gives $f({c}) = {good}$. ${line}$."),
             ("Эхлээд $f$-д ямар тоо орохыг олоорой.", "First find which number goes into $f$."), [f"Eq({a}*({good})+({k}), {v})", f"Eq({inp}, {c})"],
             fig=gr(l, r, points=[(c, good)], open=[(c, bad)]))


# rules of f, which rule is asked, the inside b x + c, its answer sign
F2 = [("x^2", "x < 2", "5 - x", "x \\ge 2", 0, "1 - x", -1, 1), ("2x + 7", "x \\le -3", "x^2 - 8", "x > -3", 0, "5 - 2x", -2, 5), ("x + 6", "x < 4", "\\sqrt{x}", "x \\ge 4", 1, "1 - 3x", -3, 1)]


@FF.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    e1, c1, e2, c2, which, inner, b, c = F2[i]
    e, cond = ((e1, c1), (e2, c2))[which]
    _x, sign, lim = cond.split()
    lim = int(lim)
    r = Q(lim - c, b)
    s = {"<": ">", "\\le": "\\ge", "\\ge": "\\le"}[sign]
    I = lambda s, v: f"$x {s} {rat(v)}$"
    st = {">": "\\ge", "\\ge": ">", "\\le": "<"}[s]
    ok = lambda u: {"<": u < lim, "\\le": u <= lim, "\\ge": u >= lim}[sign]
    for t in range(-60, 61):
        assert ok(Q(b * t, 6) + c) == {">": Q(t, 6) > r, "\\ge": Q(t, 6) >= r, "\\le": Q(t, 6) <= r}[s]
    f = cs((e1, c1), (e2, c2))
    return P(f"$f(x) = {f}$ ба $g(x) = f({inner})$. $g(x)$-ийг бодоход $f$-ийн ${e}$ дүрмийг $x$-ийн ямар утгуудад хэрэглэх вэ? Тэнцэтгэл бишээр бичээрэй.", f"$f(x) = {f}$ and $g(x) = f({inner})$. For which $x$ is the rule ${e}$ of $f$ used to work out $g(x)$? Write an inequality.",
             I(s, r), [(I(sign, r), "flip", ("Сөрөг тоонд хуваахад тэнцэтгэл бишийн тэмдэг эсрэг болно.", "Dividing by a negative number turns the inequality round.")), (I(sign, lim), "halfway", ("Энэ нь $f$-ийн өөрийнх нь нөхцөл. $g$-д хаалт доторх илэрхийлэл энэ нөхцөлийг хангах ёстой.", "That is the condition of $f$ itself. In $g$ the expression in the brackets has to satisfy it.")), (I(st, r), "ends", (f"$x = {rat(r)}$ үед хаалт доторх илэрхийлэл яг ${lim}$ болно. Тэр тоо аль дүрэмд хамаарах вэ?", f"At $x = {rat(r)}$ the expression in the brackets is exactly ${lim}$. To which rule does that number belong?"))],
             (f"Дүрмийн нөхцөл ${cond}$. Энд $x$-ийн оронд ${inner}$ орно: ${inner} {sign} {lim}$. Сөрөг тоонд хуваахад {I(s, r)}.", f"The condition of the rule is ${cond}$. Here ${inner}$ stands in place of $x$: ${inner} {sign} {lim}$. Dividing by a negative number gives {I(s, r)}."),
             (f"${inner}$ нь тухайн дүрмийн нөхцөлийг хангах ёстой.", f"The number ${inner}$ must satisfy the condition of that rule."), [f"Eq({b}*({S(r)})+({c}), {lim})"])


@FF.kind("figure", 2, [([(-4, -1), (0, 1), (4, 3)], (4, 3), -2, 1), ([(-5, -2), (-2, 1), (3, 2)], (-5, -2), 3, -1), ([(-3, -3), (0, 0), (2, 4)], (2, 4), -1, -2)])
def _(p, o, a, k):
    lo, hi = p[0][1], p[-1][1]
    assert all(u[1] < v[1] for u, v in zip(p, p[1:]))
    img = lambda v: a * v + k
    ends = sorted([(img(lo), o == p[0]), (img(hi), o == p[-1])])
    f = lambda u, v: both(u[0], v[0], "<" if u[1] else "=", "<" if v[1] else "=", "y")
    sw = [(ends[0][0], ends[1][1]), (ends[1][0], ends[0][1])]
    src = [(lo, o == p[0]), (hi, o == p[-1])]
    return P(f"Зурагт $y = f(x)$ функцийн бүтэн графикийг өгчээ. $y = {co(a, 'f(x)')} {sg(k)}$ функцийн утгын мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the whole graph of $y = f(x)$. Write the range of $y = {co(a, 'f(x)')} {sg(k)}$ as a double inequality.",
             f(*ends), [(f(*sw), "ends-swapped", ("Онгорхой ба битүү захын тэмдгийг сольжээ. Онгорхой цэг хаана очсоныг мөрдөөрэй.", "The signs at the open and the closed end are swapped. Follow where the open circle goes.")), (f(*src), "range-of-f", ("Энэ нь $f$-ийн утгын муж.", "That is the range of $f$.")), (both(ends[0][0], ends[1][0], "=", "=", "y"), "ends", ("Онгорхой цэгийн өндөр утгын мужид орохгүй.", "The height of the open circle does not belong to the range."))],
             (f"$f$-ийн утгын муж {f(*src)}. ${lo}$ нь ${img(lo)}$ болно, ${hi}$ нь ${img(hi)}$ болно. Онгорхой захын утга орохгүй: {f(*ends)}.", f"The range of $f$ is {f(*src)}. ${lo}$ becomes ${img(lo)}$ and ${hi}$ becomes ${img(hi)}$. The value at the open end is left out: {f(*ends)}."),
             ("Графикийн хоёр захын өндрийг тус тусад нь хувиргаарай.", "Transform the heights of the two ends one at a time."), [f"Eq({a}*({lo})+({k}), {img(lo)})", f"Eq({a}*({hi})+({k}), {img(hi)})"],
             fig=gr(p, points=[p[0] if o == p[-1] else p[-1]], open=[o]))


F8 = [(-1, -2, 4, 1, 2, -4), (1, -3, -2, -1, -1, 4), (Q(1, 2), -2, -3, 2, -2, 6)]


@FF.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    """Left of c an arc of a(x - h)^2 + k, right of it the line mx + d."""
    a, h, k, c, m, d = F8[i]
    q = lambda t: float(a) * (t - h) ** 2 + k
    L = lambda t: m * t + d
    e = lambda a, h, k: f"${co(a, f'({xh(h)})^2')} {sg(k)}$"
    s = 1 if abs(a) == 1 else 2
    x2, y2 = h + s, a * s * s + k
    assert abs(q(c)) <= 6 and abs(L(c)) <= 6 and abs(q(c) - L(c)) >= 2 and x2 <= c
    R_ = min([6.0] + [(v - d) / m for v in (-6, 6) if (v - d) / m > c])
    pw = "a" if s == 1 else "4a"
    return P(f"Зурагт хэсэгчилсэн $f(x)$ функцийн графикийг өгчээ. $x < {c}$ үед график нь параболын хэсэг бөгөөд орой нь тэмдэглэгдсэн. Энэ хэсгийн томьёог $a(x - h)^2 + k$ хэлбэрээр бичээрэй.", f"The figure shows the graph of a piecewise function $f(x)$. For $x < {c}$ the graph is a part of a parabola, and its vertex is marked. Write the formula of this part in the form $a(x - h)^2 + k$.",
             e(a, h, k), [(e(a, -h, k), "inside-sign"), (e(-a, h, k), "a-sign", ("Парабол нөгөө тийш нээгдэж байна.", "The parabola opens the other way.")), (e(2 * a, h, k), "wrong-stretch", ("Энэ парабол зурагт байгаагаас нарийн. Оройгоос хажуу тийш хөдлөхөд өндөр хэдээр өөрчлөгдөхийг шалгаарай.", "That parabola is narrower than the one in the figure. Check how the height changes when you step sideways from the vertex."))],
             (f"Орой ${pt(h, k)}$ тул $h = {h}$, $k = {k}$. ${pt(x2, y2)}$ цэгээс ${rat(y2)} = {pw} {sg(k)}$, $a = {rat(a)}$.", f"The vertex is ${pt(h, k)}$, so $h = {h}$ and $k = {k}$. From ${pt(x2, y2)}$: ${rat(y2)} = {pw} {sg(k)}$, so $a = {rat(a)}$."),
             ("Орой $h$ ба $k$-г өгнө. $a$-г олоход графикийн өөр нэг цэг хэрэгтэй.", "The vertex gives $h$ and $k$. One more point of the graph gives $a$."), [f"Eq({S(a)}*({x2}-({h}))**2+({k}), {S(y2)})"],
             fig=plane(paths=curve(q, (-6, c), (-6, 6)) + [[(c, L(c)), (R_, L(R_))]], points=[(h, k), (c, L(c))], open=[(c, q(c))]))


@FF.kind("figure", 3, [(2, Q(1, 2)), (1, Q(1, 3)), (-2, Q(1, 2))])
def _(a, b):
    w = int(1 / b)
    f = lambda t: a * int(sp.floor(Q(t) * b))
    st = [t for t in range(-6, 6, w) if abs(f(t)) <= 6]
    assert all(f(t) == f(Q(t) + w - Q(1, 7)) != f(t + w) for t in st)
    dr = ("дээшилж", "up") if a > 0 else ("доошилж", "down")
    return P("$\\lfloor x \\rfloor$ нь $x$-ээс хэтрэхгүй хамгийн их бүхэл тоо. Жишээ нь $\\lfloor 2.7 \\rfloor = 2$. Зурагт $y = a \\cdot \\lfloor bx \\rfloor$ функцийн графикийг өгчээ. $b > 0$. $(a,\\ b)$ хосыг бичээрэй.", "$\\lfloor x \\rfloor$ is the greatest integer that is not more than $x$. For example, $\\lfloor 2.7 \\rfloor = 2$. The figure shows the graph of $y = a \\cdot \\lfloor bx \\rfloor$ with $b > 0$. Write the pair $(a,\\ b)$.",
             tr(a, b), [(tr(a, w), "b-inverted", ("Хэвтээ хэрчим $1$ нэгжээс урт бол $b < 1$. $x$ хэдэн нэгж өсөхөд $bx$ яг $1$-ээр өсөх вэ?", "Steps longer than $1$ unit mean $b < 1$. By how much must $x$ grow for $bx$ to grow by exactly $1$?")), (tr(-a, b), "a-sign", (f"Баруун тийш явахад хэвтээ хэрчмүүд {dr[0]} байна.", f"Going right, the steps go {dr[1]}.")), (tr(a, 1), "b-ignored", (f"$y = \\lfloor x \\rfloor$ графикийн хэвтээ хэрчмийн урт $1$, энд ${w}$ байна.", f"The steps of $y = \\lfloor x \\rfloor$ have length $1$. Here the length is ${w}$."))],
             (f"Хэвтээ хэрчим бүрийн урт ${w}$ тул $b \\cdot {w} = 1$, $b = {rat(b)}$. $0 \\le x < {w}$ үед $y = 0$, дараагийн хэрчим дээр $y = a \\cdot 1 = {a}$.", f"Every step has length ${w}$, so $b \\cdot {w} = 1$ and $b = {rat(b)}$. For $0 \\le x < {w}$ we have $y = 0$, and on the next step $y = a \\cdot 1 = {a}$."),
             ("Хэвтээ хэрчмийн урт $b$-г өгнө. Баруун талын дараагийн хэрчимд шилжихэд өндөр хэдээр өөрчлөгдөх нь $a$-г өгнө.", "The length of a step gives $b$. The change in height on going to the next step on the right gives $a$."), [f"Eq({a}*floor({S(b)}*{w}), {a})", f"Eq({a}*floor({S(b)}*({w}-Rational(1,7))), 0)"],
             fig=gr(*[[(t, f(t)), (t + w, f(t))] for t in st], points=[(t, f(t)) for t in st], open=[(t + w, f(t)) for t in st]))


@FF.kind("multi-step", 3, [("x - 5", "2x + 1", "x < 2", "x \\ge 2", 2, -3, 5, "2-5", "2*2+1"), ("x^2 + 1", "9 - x", "x < 1", "x \\ge 1", 1, 2, 8, "1**2+1", "9-1"), ("3x + 2", "4 - x", "x \\le -1", "x > -1", -1, -1, 5, "3*(-1)+2", "4-(-1)")])
def _(e1, e2, c1, c2, c, L, R, s1, s2):
    k = Q(-(L + R), 2)
    f = cs((e1, c1), (e2, c2))
    return P(f"$f(x) = {f}$. $f$-ийн график $x = {c}$ дээр үсэрдэг. $k$-ийн ямар утганд $y = |f(x) + k|$ график $x = {c}$ дээр үсрэхгүй вэ?", f"$f(x) = {f}$. The graph of $f$ jumps at $x = {c}$. For which $k$ does the graph of $y = |f(x) + k|$ have no jump at $x = {c}$?",
             f"$k = {rat(k)}$", [(f"$k = {rat(-k)}$", "sign", ("Хоёр хэсгийн захын өндөр $k$ нэмсний дараа эсрэг тоо болох ёстой. $k$-ийн тэмдгийг шалгаарай.", "After adding $k$ the end heights of the two pieces have to be opposite numbers. Check the sign of $k$.")), (f"$k = {L-R}$", "jump-size", ("Энэ нь үсрэлтийн хэмжээ. Босоо шилжилт хоёр хэсгийг хамтад нь зөөдөг тул үсрэлт ингэж арилахгүй.", "That is the size of the jump. A vertical shift moves both pieces together, so it does not close the jump.")), (f"$k = {-L}$", "one-end", ("Зөвхөн зүүн хэсгийн захыг тэг болгожээ. Баруун хэсгийн зах тэг биш үлдэнэ.", "This makes only the end of the left piece zero. The end of the right piece is still not zero."))],
             (f"$x = {c}$ дээр зүүн хэсгийн зах ${L}$, баруун хэсгийнх ${R}$ өндөртэй. $|{L} + k| = |{R} + k|$ байх ёстой. ${L} + k$ ба ${R} + k$ тэнцүү биш тул эсрэг тоо: ${L} + k = -({R} + k)$, $k = {rat(k)}$.", f"At $x = {c}$ the left piece ends at height ${L}$ and the right piece at ${R}$. We need $|{L} + k| = |{R} + k|$. The numbers ${L} + k$ and ${R} + k$ are not equal, so they are opposite: ${L} + k = -({R} + k)$, $k = {rat(k)}$."),
             ("Хоёр хэсгийн хил дээрх өндрийг олоорой. $k$ нэмсний дараа тэдний абсолют утга хэзээ тэнцэх вэ?", "Find the heights of the two pieces at the boundary. When do they have the same absolute value after adding $k$?"), [f"Eq({s1}, {L})", f"Eq({s2}, {R})", f"Eq(Abs({L}+({S(k)})), Abs({R}+({S(k)})))"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Бодит хэмжигдэхүүн", "Real quantities"),
         ("Нэгж солих, хожимдох, хурдан тоглуулах бүр нь графикийн хувиргалт.", "A change of units, a delay or a faster playback is a transformation of a graph."),
         ("Өгүүлбэрийг $y = a \\cdot f(b(t - h)) + k$ хэлбэрийн хувиргалт болгож бичих.", "Turn a story into a transformation of the form $y = a \\cdot f(b(t - h)) + k$."),
         ("Шинэ графикийн нэг цэгт анхны графикийн аль цэг харгалзахыг эхлээд асууна.", "First ask which point of the first graph belongs to a point of the new one."))

_time = ("Хугацааны нэгжийг урвуугаар хөрвүүлжээ.", "The time unit was converted the wrong way round.")
_two = ("Хоёр хөрвүүлэлт хоёулаа урвуу болжээ.", "Both conversions went the wrong way round.")
_none = ("Хугацааны нэгжийг хөрвүүлээгүй байна.", "The time unit was not converted.")
G1 = [("Галт тэрэг хөдөлснөөс хойш $t$ цагийн дараа $s(t)$ километр явсан байна. Хөдөлснөөс хойш $m$ минутын дараа явсан замыг метрээр илэрхийлсэн $D(m)$ функцийг $s$-ээр бичээрэй.", "A train has travelled $s(t)$ kilometres $t$ hours after it left. Write in terms of $s$ the function $D(m)$ that gives the distance in metres $m$ minutes after it left.",
       "D(m)", "1000s\\left(\\frac{m}{60}\\right)", [("1000s(60m)", _time), ("\\frac{s(60m)}{1000}", _two), ("1000s(m)", _none)], ("$m$ минут бол $\\frac{m}{60}$ цаг. $1$ километр бол $1000$ метр.", "$m$ minutes is $\\frac{m}{60}$ of an hour. $1$ kilometre is $1000$ metres."), ["Eq(60*Rational(90,60), 90)", "Eq(1000*Rational(3,2), 1500)"], ("$m$ минут хэдэн цаг болохыг", "how many hours there are in $m$ minutes")),
      ("Суулгац тарьснаас хойш $d$ хоногийн дараа $h(d)$ сантиметр өндөртэй байна. Тарьснаас хойш $w$ долоо хоногийн дараах өндрийг метрээр илэрхийлсэн $H(w)$ функцийг $h$-ээр бичээрэй.", "A seedling is $h(d)$ centimetres tall $d$ days after it was planted. Write in terms of $h$ the function $H(w)$ that gives its height in metres $w$ weeks after it was planted.",
       "H(w)", "\\frac{h(7w)}{100}", [("100h\\left(\\frac{w}{7}\\right)", _two), ("\\frac{h\\left(\\frac{w}{7}\\right)}{100}", _time), ("100h(7w)", ("Уртын нэгжийг урвуугаар хөрвүүлжээ.", "The length unit was converted the wrong way round."))], ("$w$ долоо хоног бол $7w$ хоног. $1$ сантиметр бол $\\frac{1}{100}$ метр.", "$w$ weeks is $7w$ days. $1$ centimetre is $\\frac{1}{100}$ of a metre."), ["Eq(7*3, 21)", "Eq(Rational(250,100), Rational(5,2))"], ("$w$ долоо хоног хэдэн хоног болохыг", "how many days there are in $w$ weeks")),
      ("Насос $t$ минутад $V(t)$ куб метр ус шахна. $n$ секундэд шахсан усыг литрээр илэрхийлсэн $L(n)$ функцийг $V$-ээр бичээрэй. $1$ куб метр бол $1000$ литр.", "A pump moves $V(t)$ cubic metres of water in $t$ minutes. Write in terms of $V$ the function $L(n)$ that gives the water moved in $n$ seconds, in litres. $1$ cubic metre is $1000$ litres.",
       "L(n)", "1000V\\left(\\frac{n}{60}\\right)", [("1000V(60n)", _time), ("\\frac{V\\left(\\frac{n}{60}\\right)}{1000}", ("Эзэлхүүний нэгжийг урвуугаар хөрвүүлжээ.", "The volume unit was converted the wrong way round.")), ("1000V(n)", _none)], ("$n$ секунд бол $\\frac{n}{60}$ минут. Куб метрийг литр болгохдоо $1000$-аар үржүүлнэ.", "$n$ seconds is $\\frac{n}{60}$ of a minute. Cubic metres become litres when multiplied by $1000$."), ["Eq(Rational(180,60), 3)", "Eq(1000*Rational(3,2), 1500)"], ("$n$ секунд хэдэн минут болохыг", "how many minutes there are in $n$ seconds"))]


@G.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    mn, en, name, good, bad, why, chk, h = G1[i]
    f = lambda e: f"${name} = {e}$"
    return P(mn, en, f(good), [(f(b), "units", w) for b, w in bad], (f"{why[0]} Иймд {f(good)}.", f"{why[1]} So {f(good)}."),
             (f"Эхлээд {h[0]} бичээрэй. Анхны функцэд тэр тоо орно.", f"First write {h[1]}. That number goes into the first function."), chk)


@G.kind("figure", 2, [([(0, -5), (6, 0), (14, 15), (18, 5), (24, 0)], -5, 15), ([(0, 10), (4, 5), (14, 15), (24, 10)], 5, 15), ([(0, -15), (8, -20), (14, 5), (20, -10), (24, -15)], -20, 5)])
def _(p, lo, hi):
    assert (min(b for _, b in p), max(b for _, b in p)) == (lo, hi)
    d = hi - lo
    r = Q(9, 5) * d
    deg = lambda v: (f"${rat(v)}$ °F",) * 2
    fig = plane(x=(0, 24), y=(min(lo - 5, 0) if lo < 0 else 0, hi + 5), xStep=2, yStep=5, paths=[p], xLabel="t", yLabel="°C")
    return P("Зурагт шөнө дундаас хойш $t$ цагийн дараах агаарын температур $C(t)$-г Цельсийн градусаар өгчээ. Фаренгейтийн градусаар $F(t) = 1.8 \\cdot C(t) + 32$. Энэ хоногийн хамгийн дулаан ба хамгийн хүйтэн үеийн температур Фаренгейтийн хэдэн градусаар ялгаатай вэ?", "The figure shows the air temperature $C(t)$ in degrees Celsius, $t$ hours after midnight. In degrees Fahrenheit it is $F(t) = 1.8 \\cdot C(t) + 32$. By how many degrees Fahrenheit do the warmest and the coldest moments of this day differ?",
             deg(r), [(deg(r + 32), "shift-counted", ("$32$ нэмэх нь хоёр температурыг ижилхэн өөрчилдөг тул ялгаварт нөлөөлөхгүй.", "Adding $32$ changes both temperatures alike, so it does not affect the difference.")), (deg(d), "a-ignored", ("Энэ нь Цельсийн градусаар илэрхийлсэн ялгавар.", "That is the difference in degrees Celsius.")), (deg(Q(9, 5) * hi + 32), "one-end", ("Энэ нь хамгийн дулаан үеийн температур, ялгавар биш.", "That is the temperature of the warmest moment, not the difference."))],
             (f"Цельсийн ялгавар ${hi} - {par(lo)} = {d}$. Босоо шилжилт ялгаврыг өөрчлөхгүй, харин сунгалт $1.8$ дахин ихэсгэнэ: $1.8 \\cdot {d} = {rat(r)}$.", f"In Celsius the difference is ${hi} - {par(lo)} = {d}$. The vertical shift keeps a difference and the stretch multiplies it by $1.8$: $1.8 \\cdot {d} = {rat(r)}$."),
             ("Хоёр өндрийн ялгаварт босоо шилжилт нөлөөлөх үү?", "Does a vertical shift change the difference between two heights?"), [f"Eq(Rational(9,5)*({hi})+32 - (Rational(9,5)*({lo})+32), {S(r)})"], fig=fig)


G3 = [("Сараа", "Сараагаас", "Saraa", "Болд", "Болдын", "Bold", 2, "1.5"), ("Номин", "Номиноос", "Nomin", "Тэмүүлэн", "Тэмүүлэнгийн", "Temuulen", 5, "2"), ("Анужин", "Анужингаас", "Anujin", "Ганаа", "Ганаагийн", "Ganaa", 3, "0.5")]


@G.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    am, aa, ae, bm, bg, be, d, v = G3[i]
    f = lambda e: f"$M(t) = {fn(e, 'L')}$"
    how = ("$0.5$ хурдаар буюу хоёр дахин удаан", "at $0.5$ of the normal speed, that is, half as fast") if v == "0.5" else (f"${v}$ дахин хурдан", f"${v}$ times as fast")
    return P(f"{am} нэг видеог хэвийн хурдаар үзэв. {am} эхлүүлснээс хойш $t$ минутын дараа түүний төхөөрөмжөөс гарах дууны түвшин $L(t)$ байв. {bm} {aa} ${d}$ минутын дараа яг тэр видеог эхлүүлж, {how[0]} үзэв. {am} эхлүүлснээс хойш $t$ минутын дараа {bg} төхөөрөмжөөс гарах дууны түвшин $M(t)$ байв. Хоёр төхөөрөмжийн дууны тохиргоо ижил. $t \\ge {d}$ үед $M(t)$-г $L$-ээр илэрхийлээрэй.",
             f"{ae} watched a video at normal speed. $t$ minutes after {ae} started, the loudness of the sound from her device was $L(t)$. ${d}$ minutes after {ae}, {be} started the same video and watched it {how[1]}. $t$ minutes after {ae} started, the loudness of the sound from {be}’s device was $M(t)$. Both devices are set to the same volume. For $t \\ge {d}$ write $M(t)$ in terms of $L$.",
             f(f"{v}(t - {d})"), [(f(f"{v}t - {d}"), "b-not-out", (f"Хугацаанаас ${d}$ минутыг эхлээд хасаад, дараа нь хурдаар үржүүлнэ.", f"The ${d}$ minutes are taken off the time first, and the speed multiplies what is left.")), (f(f"{v}(t + {d})"), "inside-sign", ("Хожуу эхэлсэн тул үзсэн хугацаа $t$-ээс бага.", "The later start means less watching time than $t$.")), (f(f"\\frac{{t - {d}}}{{{v}}}"), "b-inverted", ("Хурдан тоглуулахад нэг минутад видеоны илүү урт хэсэг, удаан тоглуулахад богино хэсэг өнгөрнө.", "At a higher speed more of the video passes in one minute, at a lower speed less."))],
             (f"{bm} $t - {d}$ минут үзсэн байна. Энэ хугацаанд видеоны ${v}(t - {d})$ минут өнгөрнө. Иймд {f(f'{v}(t - {d})')}.", f"{be} has been watching for $t - {d}$ minutes. In that time ${v}(t - {d})$ minutes of the video have passed. So {f(f'{v}(t - {d})')}."),
             (f"$t$ агшинд {bm} хэдэн минут үзсэн байх вэ? Видеоны хэдэн минут өнгөрсөн бэ?", f"For how many minutes has {be} been watching at time $t$? How much of the video has passed?"),
             [f"Eq({S(v)}*(({d}+4)-{d}), {S(Q(v)*4)})", f"Eq({S(v)}*({d}-{d}), 0)"])


@G.kind("figure", 3, [([(0, 0), (2, 8), (10, 0)], 4, 6), ([(0, 0), (1, 6), (7, 0)], 3, 5), ([(0, 0), (3, 9), (12, 0)], 5, 7)])
def _(p, T, t):
    f = lambda v: int(ip(p, v))
    assert all(ip(p, v).q == 1 for v in (t, T, t - T))
    r = f(t) + f(t - T)
    u = lambda v: (f"${v}$ мг/л", f"${v}$ mg/L")
    fig = tuple(plane(x=(0, 12), y=(0, 10), xStep=1, yStep=1, paths=[p], data=True, xLabel=("цаг", "hours")[j], yLabel=("мг/л", "mg/L")[j]) for j in (0, 1))
    return P(f"Зурагт нэг тун эм уугаад $t$ цаг болсны дараах цусан дахь эмийн агууламж $f(t)$-г өгчээ. Өвчтөн эхний тунгаас ${T}$ цагийн дараа яг ийм хоёр дахь тунг уув. Хоёр тунгийн агууламж нэмэгдэнэ. Эхний тунг уусанаас хойш ${t}$ цагийн дараа нийт агууламж хэд байх вэ?", f"The figure shows $f(t)$, the concentration of a medicine in the blood $t$ hours after one dose. A patient takes a second dose, exactly like the first, ${T}$ hours after it. The concentrations from the two doses add up. What is the total concentration ${t}$ hours after the first dose?",
             u(r), [(u(f(t)), "one-dose", ("Энэ нь зөвхөн эхний тунгийнх.", "That is only from the first dose.")), (u(f(t) + f(T)), "wrong-time", (f"Хоёр дахь тунг уугаад ${T}$ цаг биш, ${t} - {T}$ цаг болсон.", f"The second dose was taken ${t} - {T}$ hours ago, not ${T}$ hours ago.")), (u(2 * f(t)), "delay-ignored", ("Хоёр тунг зэрэг уусан мэт бодсон байна.", "That treats the two doses as taken at the same time."))],
             (f"Хоёр дахь тунгийн график ${T}$ нэгж баруун тийш шилжинэ. Нийт агууламж $f(t) + f(t - {T})$. $t = {t}$ үед $f({t}) + f({t-T}) = {f(t)} + {f(t-T)} = {r}$ мг/л.", f"The graph of the second dose is shifted ${T}$ units right. The total is $f(t) + f(t - {T})$. At $t = {t}$, $f({t}) + f({t-T}) = {f(t)} + {f(t-T)} = {r}$ mg/L."),
             ("Асуусан агшинд хоёр дахь тунг уугаад хэдэн цаг болсон байх вэ?", "At that moment, how many hours have passed since the second dose?"), [f"Eq({S(ip(p, t))} + {S(ip(p, t-T))}, {r})"], fig=fig)


@G.kind("figure", 2, [([(0, 1), (3, 4), (5, 3), (9, 7), (12, 5)],), ([(0, 2), (4, 6), (7, 3), (10, 8)],), ([(0, 6), (2, 4), (5, 7), (8, 1)],)])
def _(p):
    L = p[-1][0]
    f = lambda e: f"$H(d) = {e}$"
    fig = tuple(plane(x=(0, 12), y=(0, 8), xStep=1, yStep=1, paths=[p], data=True, xLabel=("км", "km")[j], yLabel="100 " + "мm"[j]) for j in (0, 1))
    return P("Аялагч уулын замаар явав. Замын эхнээс $d$ километрийн зайд өндөр нь $h(d)$ бөгөөд графикийг нь зурагт өгчээ. Маргааш нь тэр замын төгсгөлөөс эхлэн мөн замаар буцав. Буцахдаа $d$ километр явсны дараах өндөр $H(d)$-г $h$-ээр илэрхийлээрэй.", "A hiker walked a mountain trail. The height at $d$ kilometres from the start of the trail is $h(d)$, and the figure shows its whole graph. The next day the hiker walked back along the same trail from its end. Write the height $H(d)$ after $d$ kilometres of the walk back in terms of $h$.",
             f(f"h({L} - d)"), [(f("h(-d)"), "shift-missed", ("Замын эхнээс сөрөг зайд өндөр байхгүй. Тэгш хэмийн хувиргалтаас гадна шилжилт хэрэгтэй.", "There is no height at a negative distance from the start. Besides the reflection a shift is needed.")), (f(f"h(d - {L})"), "inside-sign", (f"$d = 0$ үед $h(-{L})$ болно, харин аялагч тэр үед замын төгсгөлд байна.", f"At $d = 0$ this is $h(-{L})$, but the hiker is then at the end of the trail.")), (f("-h(d)"), "mirror", ("Ингэвэл өндөр сөрөг болно. Харин явах чиглэл нь эсрэг болох ёстой.", "That makes the heights negative. It is the direction of walking that has to be reversed."))],
             (f"Замын урт ${L}$ км. $d$ километр буцсаны дараа аялагч замын эхнээс ${L} - d$ километрийн зайд байна. Иймд {f(f'h({L} - d)')}. Шалгалт: $H(0) = h({L})$.", f"The trail is ${L}$ km long. After $d$ kilometres back the hiker is ${L} - d$ kilometres from the start. So {f(f'h({L} - d)')}. Check: $H(0) = h({L})$."),
             ("Замын уртыг графикаас уншаарай. $d$ километр буцсан аялагч замын эхнээс ямар зайд байх вэ?", "Read the length of the trail from the graph. How far from its start is the hiker after $d$ kilometres of the walk back?"), [f"Eq(({L}-x).subs(x, 0), {L})", f"Eq(({L}-x).subs(x, {L}), 0)"], fig=fig)


@G.kind("figure", 3, [(9, 4, 50, 6), (4, 4, 100, 4), (8, 2, 50, 4)])
def _(H, q, s, w):
    assert Q(w * w, q) == H
    e = f"y = {H} - \\frac{{x^2}}{{{q}}}"
    f = lambda c, t: f"$y = {c} - {t}$"
    fr = lambda a, b: (F("x^2" if a == 1 else f"{a}x^2", b) if b != 1 else co(a, "x^2"))
    o = Q(s, q)
    big_ = f"$y = {s}\\left({H} - \\frac{{1}}{{{q}}} \\cdot \\left(\\frac{{x}}{{{s}}}\\right)^2\\right) = {H*s} - {fr(1, q*s)}$"
    return P(f"Зурагт гүүрний нуман хаалганы загварыг өгчээ. Тэгшитгэл нь ${e}$, $x$ ба $y$ сантиметрээр. Жинхэнэ хаалга бүх чиглэлд ${s}$ дахин том. Түүний тэгшитгэлийг мөн сантиметрээр, $y$-ийг $x$-ээр илэрхийлж бичээрэй.", f"The figure shows a model of the arch of a bridge. Its equation is ${e}$ with $x$ and $y$ in centimetres. The real arch is ${s}$ times as large in every direction. Write its equation, also in centimetres, with $y$ in terms of $x$.",
             f(H * s, fr(1, q * s)), [(f(H * s, fr(o.p, o.q)), "only-height", ("Зөвхөн өндрийг томруулжээ. Өргөн нь загварынхаар үлдсэн.", "Only the heights were enlarged. The width stayed as in the model.")), (f(H, fr(1, q * s * s)), "only-width", ("Зөвхөн өргөнийг томруулжээ.", "Only the width was enlarged.")), (f(H * s, fr(1, q)), "a-kept", ("Хаалганы өндөр зөв боловч өргөн нь хангалттай томроогүй байна.", "The height is right, but the arch is not wide enough."))],
             (f"$x$ ба $y$ хоёулаа ${s}$ дахин томорно: {big_}. Шалгалт: $x = {w*s}$ үед $y = 0$.", f"Both $x$ and $y$ become ${s}$ times as large: {big_}. Check: at $x = {w*s}$, $y = 0$."),
             (f"Жинхэнэ хаалганы $x$ цэгт загварын $\\frac{{x}}{{{s}}}$ цэг харгалзана.", f"The point $x$ of the real arch belongs to the point $\\frac{{x}}{{{s}}}$ of the model."),
             [f"Eq({H*s} - Rational(({w*s})**2, {q*s}), 0)", f"Eq({H*s} - Rational(({s})**2, {q*s}), {s}*({H} - Rational(1, {q})))"],
             fig=plane(x=(-6, 6), y=(0, 10), paths=curve(lambda t: H - t * t / q, (-w, w), (0, 10))))


# ---------------------------------------------------------------- H
HH = Part("H", 2, ("Алдааг олох, дүгнэлтийг шалгах", "Find the mistake, test the claim"),
          ("Нэг цэг эсвэл энгийн функц авч шалгаарай.", "Test with one point or with a simple function."),
          ("Хувиргалтын буруу алхмыг засах, дүгнэлт хэр олонтаа үнэн болохыг шалгах.", "Correct a wrong step in a transformation and test how often a claim is true."),
          ("Нэг тулгуур цэгийг томьёонд орлуулж шалгах нь хамгийн хурдан арга.", "Putting one landmark into the formula is the fastest check."))


@HH.kind("find-the-mistake", 1, [([3, -1, 0, 4, 2], -2, 1, 2, -1, ("Үржүүлсний дараа нэмэх тооны тэмдгийг шалгаарай.", "Check the sign of the number added after multiplying.")), ([2, 5, -2, 4, 1], 3, -2, 1, 9, ("Энд эхлээд хасаад дараа нь үржүүлжээ. Үржүүлэлт эхэнд хийгдэнэ.", "Here the subtraction was done before the multiplication. The multiplication comes first.")), ([-4, 6, 2, -2, 0], Q(1, 2), 3, 3, 4, ("Сөрөг тоог үржүүлэхдээ хасах тэмдгийг алджээ.", "The minus sign was lost in the multiplication."))])
def _(f, a, k, j, shown, slip):
    g = [a * v + k for v in f]
    r = g[j]
    assert r != shown
    sh = [*g]
    sh[j] = shown
    t = table(["$x$", *[f"${i+1}$" for i in range(5)]], [["$f(x)$", *map(n, f)], ["$g(x)$", *map(n, sh)]])
    return P(f"$g(x) = {co(a, 'f(x)')} {sg(k)}$. Хүснэгтэд $g(x)$-ийн нэг утга буруу байна. Түүний оронд байх ёстой тоог бичээрэй.{t}", f"$g(x) = {co(a, 'f(x)')} {sg(k)}$. One value of $g(x)$ in the table is wrong. Write the number that should be there.{t}",
             n(r), [(n(shown), "as-shown", (f"Энэ нь хүснэгтэд байгаа буруу тоо. {slip[0]}", f"That is the wrong number in the table. {slip[1]}")), (n(a * f[j]), "forgot-k"), (n(f[j]), "unchanged", ("Энэ нь $f(x)$-ийн утга.", "That is the value of $f(x)$.")), (n(a * k), "k-scaled", ("Сүүлд нэмэх тоог үржүүлжээ. Тэр тоо үржүүлсний дараа нэмэгдэнэ.", "The number added at the end was multiplied. It is added after the multiplication.")), (n(-r), "sign", ("Тэмдгийг алджээ.", "The sign is wrong."))],
             (f"$x = {j+1}$ үед $g({j+1}) = {rat(a)} \\cdot {par(f[j])} {sg(k)} = {rat(r)}$, харин хүснэгтэд ${shown}$ гэжээ. Бусад багана зөв.", f"At $x = {j+1}$, $g({j+1}) = {rat(a)} \\cdot {par(f[j])} {sg(k)} = {rat(r)}$, but the table says ${shown}$. The other columns are right."),
             ("Багана бүрийг томьёогоор шалгаарай.", "Check each column with the formula."), [f"Eq({S(a)}*({f[j]})+({k}), {S(r)})", f"Ne({S(r)}, {shown})"] + [f"Eq({S(a)}*({f[i]})+({k}), {S(sh[i])})" for i in range(5) if i != j])


H2 = [("“$y = f(x)$ графикийг $3$ нэгж баруун тийш, дараа нь $5$ нэгж дээш шилжүүлсэн ч, эхлээд $5$ нэгж дээш, дараа нь $3$ нэгж баруун тийш шилжүүлсэн ч ижил график гарна.”", "“Moving the graph of $y = f(x)$ first $3$ units right and then $5$ units up gives the same graph as moving it first $5$ units up and then $3$ units right.”", "y",
       ("Хэвтээ алхам зөвхөн $x$-ийг, босоо алхам зөвхөн $y$-ийг өөрчилдөг тул бие биедээ нөлөөлөхгүй.", "A horizontal step changes only $x$ and a vertical step only $y$, so they do not affect each other."), ["Eq((x-3)**2+5, (x**2+5).subs(x, x-3))", "Eq(sqrt(x-3)+5, (sqrt(x)+5).subs(x, x-3))"]),
      ("“$y = f(2x)$ ба $y = 2f(x)$ функцийн графикууд давхцана.”", "“The graphs of $y = f(2x)$ and $y = 2f(x)$ are the same.”", "s",
       ("$f(x) = x$ бол хоёулаа $y = 2x$. $f(x) = x^2$ бол $y = 4x^2$ ба $y = 2x^2$ гэсэн өөр графикууд гарна.", "For $f(x) = x$ both are $y = 2x$. For $f(x) = x^2$ they are $y = 4x^2$ and $y = 2x^2$, which differ."), ["Eq(x.subs(x, 2*x), 2*x)", "Ne((2*3)**2, 2*3**2)"]),
      ("“$y = f(x)$ графикийг $4$ нэгж дээш шилжүүлэхэд функцийн тодорхойлогдох муж өөрчлөгдөнө.”", "“Moving the graph of $y = f(x)$ up by $4$ units changes the domain of the function.”", "n",
       ("Босоо шилжилт өндрийг л өөрчилнө. $x$-ийн боломжит утгууд хэвээр үлдэнэ.", "A vertical shift changes only heights. The possible values of $x$ stay the same."), ["Eq((sqrt(x-3)+4).subs(x, 3), 4)", "Eq(im((sqrt(x-3)+4).subs(x, 2)), 1)"])]


@HH.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    mn, en, r, why, chk = H2[i]
    fb = {"y": {"s": ("Ямар ч функц авсан ижил график гарна.", "The two graphs are the same for every function."), "n": ("$f(x) = x^2$ функц дээр туршаарай. Хоёр дараалал ижил график өгнө.", "Try $f(x) = x^2$. The two orders give the same graph.")},
          "s": {"y": ("$f(x) = x^2$ функц дээр шалгаарай.", "Test it with $f(x) = x^2$."), "n": ("$f(x) = x$ функц дээр шалгаарай.", "Test it with $f(x) = x$.")},
          "n": {"y": ("$y = \\sqrt{x - 3}$ графикийг дээш шилжүүлэхэд $x \\ge 3$ хэвээр үлдэнэ.", "When $y = \\sqrt{x - 3}$ moves up, $x \\ge 3$ stays the same."), "s": ("Дээш шилжүүлэхэд цэгийн $x$ хэзээ ч өөрчлөгдөхгүй.", "Moving a point up never changes its $x$.")}}[r]
    third = ("$x \\ge 0$ үед л", "only for $x \\ge 0$")
    return P(f"{mn} Энэ нь хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгсийн нэгээр хариулаарай.".replace("“", "«").replace("”", "»"), f"{en} How often is this true? Answer with one of the words “always”, “sometimes”, “never”.",
             WORDS[r], [*[(WORDS[k], "example", v) for k, v in fb.items()], (third, "wrong-reason", ("Дүгнэлт $x$-ийн тэмдгээс хамаарахгүй. Өөр өөр функц авч шалгаарай.", "The claim does not depend on the sign of $x$. Try different functions."))], why,
             ("$f(x) = x$, $f(x) = x^2$, $f(x) = \\sqrt{x}$ зэрэг энгийн функц дээр туршаарай.", "Try simple functions such as $f(x) = x$, $f(x) = x^2$ and $f(x) = \\sqrt{x}$."), chk)


@HH.kind("figure", 3, [([(0, 0), (2, 3), (3, 0)], 2), ([(1, 0), (2, 4), (4, 0)], 1), ([(0, 0), (1, 5), (3, 0)], 3)])
def _(p, c):
    her = [(-x - c, y) for x, y in reversed(p)]
    good = [(c - x, y) for x, y in reversed(p)]
    r = 2 * c
    assert all(u[0] - v[0] == r for u, v in zip(good, her)) and her[0][0] >= -6
    return P(f"Номин $f$-ийн графикаас $y = f({c} - x)$ графикийг гаргах гээд, эхлээд $y$ тэнхлэгийн хувьд тэгш хэмээр хувиргаж, дараа нь ${c}$ нэгж зүүн тийш шилжүүлэв. Гарсан графикийг зурагт $g$ гэж тэмдэглэсэн. Энэ нь буруу. Зөв графикийг гаргахын тулд $g$-г хэдэн нэгж баруун тийш шилжүүлэх вэ?", f"Nomin wanted the graph of $y = f({c} - x)$. She reflected the graph of $f$ in the $y$-axis and then moved it ${c}$ {'unit' if c == 1 else 'units'} left. Her result is $g$ in the figure. It is wrong. How many units to the right must $g$ be moved to give the right graph?",
             n(r), [(n(c), "half-way", ("Ингэвэл Номины шилжилт буцаагдаж, $y = f(-x)$ график л гарна.", "That only undoes her shift and gives the graph of $y = f(-x)$.")), (n(3 * c), "too-far", (f"Ингэвэл $y = f({2*c} - x)$ график гарна.", f"That gives the graph of $y = f({2*c} - x)$.")), (n(0), "no-mistake", (f"$g$ нь $y = f(-x - {c})$ график. Энэ нь $y = f({c} - x)$ биш.", f"$g$ is the graph of $y = f(-x - {c})$, not of $y = f({c} - x)$."))],
             (f"$f({c} - x) = f(-(x - {c}))$ тул тэгш хэмээр хувиргасны дараа ${c}$ нэгж баруун тийш шилжүүлэх ёстой байв. Номин зүүн тийш шилжүүлсэн тул ${c} + {c} = {r}$ нэгж засна.", f"Since $f({c} - x) = f(-(x - {c}))$, the reflected graph should move ${c}$ to the right. She moved it left, so the correction is ${c} + {c} = {r}$ units."),
             (f"${c} - x$-ийг $-(x - h)$ хэлбэрээр бичээрэй.", f"Write ${c} - x$ in the form $-(x - h)$."), [f"Eq({good[1][0]} - ({her[1][0]}), {r})", f"Eq({c} - ({good[1][0]}), {p[1][0]})"], fig=gr(p, her, points=[(*p[1], "f"), (*her[1], "g")]))


@HH.kind("figure", 3, [([(-5, -4), (-1, 0), (2, 3), (5, -3)], -4), ([(-5, 1), (-2, -5), (1, 1), (5, 5)], -4), ([(-5, 3), (-1, -5), (4, 5)], -2)])
def _(p, x_):
    v, b = ip(p, x_), ip(p, -x_)
    a = abs(v)
    r = abs(a - b)
    assert v.q == b.q == 1 and v < 0 and a != b
    ab_ = ("дээр", "above") if b > a else ("доор", "below")
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. Тэмүүлэн $y = |f(x)|$ графикийг зурах ёстой байтал $y = f(|x|)$ графикийг зуржээ. $x = {x_}$ үед түүний график зөв графикаас хэдэн нэгж {ab_[0]} байх вэ?", f"The figure shows the graph of $y = f(x)$. Temuulen had to draw $y = |f(x)|$, but he drew $y = f(|x|)$. At $x = {x_}$, how many units {ab_[1]} the right graph is his?",
             n(r), [(n(abs(b - v)), "abs-missed", (f"Зөв графикийн өндрийг $f({x_})$ гэж авчээ. $|f({x_})|$ байх ёстой.", f"The height of the right graph was taken as $f({x_})$. It should be $|f({x_})|$.")), (n(a), "one-end", ("Энэ нь зөв графикийн өндөр.", "That is the height of the right graph.")), (n(abs(b)), "one-end", ("Энэ нь Тэмүүлэнгийн графикаас $x$ тэнхлэг хүртэлх зай.", "That is the distance of his graph from the $x$-axis.")), (n(0), "same", ("Хоёр графикийн өндөр энд өөр. Хоёуланг нь тусад нь бодоорой.", "The heights of the two graphs differ here. Work out both."))],
             (f"$|f({x_})| = |{rat(v)}| = {rat(a)}$, $f(|{x_}|) = f({-x_}) = {rat(b)}$. Ялгаа ${rat(max(a, b))} - {par(min(a, b))} = {rat(r)}$.", f"$|f({x_})| = |{rat(v)}| = {rat(a)}$ and $f(|{x_}|) = f({-x_}) = {rat(b)}$. The difference is ${rat(max(a, b))} - {par(min(a, b))} = {rat(r)}$."),
             (f"$f({x_})$ ба $f({-x_})$ хоёрыг графикаас уншаарай.", f"Read $f({x_})$ and $f({-x_})$ from the graph."), [f"Eq(Abs(Abs({S(v)}) - ({S(b)})), {S(r)})"], fig=gr(p))


H5 = [("|x - 3|", "|x| - 3", "$x \\ge 3$", ["$x \\ge 0$", "$x \\ge -3$", "$x \\le 3$"], "Abs(x-3)", "Abs(x)-3", lambda t: t >= 3, [1, 0, 0],
       ("$x \\ge 3$ бол хоёр тал $x - 3$. $0 \\le x < 3$ бол $3 - x$ ба $x - 3$. $x < 0$ бол $3 - x$ ба $-x - 3$.", "For $x \\ge 3$ both sides are $x - 3$. For $0 \\le x < 3$ they are $3 - x$ and $x - 3$. For $x < 0$ they are $3 - x$ and $-x - 3$.")),
      ("|x + 2|", "|x| + 2", "$x \\ge 0$", ["$x \\ge -2$", "$x \\le 0$", "$x > 0$"], "Abs(x+2)", "Abs(x)+2", lambda t: t >= 0, [-1, -1, None],
       ("$x \\ge 0$ бол хоёр тал $x + 2$. $-2 \\le x < 0$ бол $x + 2$ ба $-x + 2$. $x < -2$ бол $-x - 2$ ба $-x + 2$.", "For $x \\ge 0$ both sides are $x + 2$. For $-2 \\le x < 0$ they are $x + 2$ and $-x + 2$. For $x < -2$ they are $-x - 2$ and $-x + 2$.")),
      ("|x - 5|", "5 - |x|", "$0 \\le x \\le 5$", ["$x \\le 5$", "$x \\ge 0$", "$-5 \\le x \\le 5$"], "Abs(x-5)", "5-Abs(x)", lambda t: 0 <= t <= 5, [-1, 6, -1],
       ("$0 \\le x \\le 5$ бол хоёр тал $5 - x$. $x > 5$ бол $x - 5$ ба $5 - x$. $x < 0$ бол $5 - x$ ба $5 + x$.", "For $0 \\le x \\le 5$ both sides are $5 - x$. For $x > 5$ they are $x - 5$ and $5 - x$. For $x < 0$ they are $5 - x$ and $5 + x$."))]


@HH.kind("find-the-mistake", 3, [(0,), (1,), (2,)])
def _(i):
    l, r, ans, bad, sl, sr, ok, at, why = H5[i]
    val = lambda s, t: sp.sympify(s).subs(X, t)
    for t in range(-40, 41):
        t = Q(t, 4)
        assert (val(sl, t) == val(sr, t)) == ok(t)
    fb = lambda t: ("$x = 0$ үед хоёр тал тэнцүү. Энэ утга бас орно.", "At $x = 0$ the two sides are equal. That value belongs too.") if t is None else (f"$x = {t}$ үед зүүн тал ${val(sl, t)}$, баруун тал ${val(sr, t)}$.", f"At $x = {t}$ the left side is ${val(sl, t)}$ and the right side is ${val(sr, t)}$.")
    f = ("Давхар тэнцэтгэл бишээр", "a double inequality") if i == 2 else ("Тэнцэтгэл бишээр", "an inequality")
    return P(f"Анар «${l} = {r}$ үргэлж үнэн» гэжээ. Энэ буруу, зөвхөн зарим $x$-д үнэн. Тийм бүх $x$-ийг олоорой. {f[0]} бичээрэй.", f"Anar says “${l} = {r}$ is always true”. That is wrong: it holds only for some $x$. Find all such $x$. Write {f[1]}.",
             ans, [(b, "example", fb(t)) for b, t in zip(bad, at)], why, ("Хоёр талын графикийг нэг зураг дээр зурж, давхцах хэсгийг нь хараарай.", "Draw the graphs of both sides in one picture and see where they coincide."),
             [f"Eq(({sl}).subs(x, {v}), ({sr}).subs(x, {v}))" for v in ((3, 8), (0, 4), (0, 5))[i]] + [f"Ne(({sl}).subs(x, -1), ({sr}).subs(x, -1))"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Цаг гаргаж бодоорой. Нэг зураг эсвэл жижиг тохиолдлоос эхлээрэй.", "Take your time here. Begin with a sketch or a small case."),
         ("Хувиргалтыг давтах, хослуулах, параметртэй бодлогод хэрэглэх.", "Use repeated and combined transformations and problems with a parameter."),
         ("Юу хөдөлж, юу хэвээр байгааг асууна.", "Ask what moves and what stays the same."))


@Z.kind("multi-step", 4, [(3, 2, 1, 5, 7), (-2, 3, 2, 3, 14), (4, -1, 5, 3, 2)])
def _(a, h, x0, v, x1):
    m = (x1 - x0) // h
    assert x0 + m * h == x1 and m > 2
    r = v * a ** m
    s = side(h)
    return P(f"$y = f(x)$ графикийг {s[0]} шилжүүлээд, дараа нь өндөр бүрийг ${a}$ тоогоор үржүүлэхэд анхны график яг өөрөө гарав. $f({x0}) = {v}$ бол $f({x1})$ утгыг олоорой.", f"The graph of $y = f(x)$ is moved {s[1]}, and then every height is multiplied by ${a}$. The result is exactly the first graph again. If $f({x0}) = {v}$, find the value $f({x1})$.",
             n(r), [(n(v * a), "one-step", ("Хувиргалтыг нэг л удаа хийсэн байна.", "The transformation was used only once.")), (n(v * a * m), "added", (f"Алхам бүрт өндөр дахин үржигдэнэ. Нийт үржүүлэгч ${a} \\cdot {m}$ биш, зэрэг байна.".replace(f"{a} \\cdot {m}", f"{a} \\cdot {m}"), f"Every step multiplies the height again. The total factor is a power, not ${a} \\cdot {m}$.")), (n(v * a ** (m + 1)), "one-too-many", ("Нэг алхам илүү хийжээ.", "That is one step too many."))],
             (f"Нөхцөлөөс $f(x) = {a}f({xh(h)})$. $x = {x0}$ утгаас $x = {x1}$ утгад ${m}$ алхмаар хүрнэ. $f({x1}) = {par(a)}^{m} \\cdot {v} = {r}$.", f"The condition says $f(x) = {a}f({xh(h)})$. From $x = {x0}$ to $x = {x1}$ there are ${m}$ steps. $f({x1}) = {par(a)}^{m} \\cdot {v} = {r}$."),
             ("Нөхцөлийг $f(x) = a \\cdot f(x - h)$ хэлбэрээр бичээрэй.", "Write the condition in the form $f(x) = a \\cdot f(x - h)$."), [f"Eq({v}*({a})**{m}, {r})", f"Eq({x0}+{m}*({h}), {x1})"])


@Z.kind("figure", 4, [(1, 4, {1: 2, 2: 7, 3: 4, 4: 9}, 60), (2, 5, {2: 6, 3: -1, 4: 8, 5: 3}, 42), (-1, 3, {-1: 5, 0: 1, 1: 9, 2: 4, 3: -2}, 46)])
def _(p, q, f, x_):
    T = 2 * (q - p)
    # follow the point by the two mirrors only, a second way to the answer
    t0 = x_
    while not p <= t0 <= q:
        t0 = 2 * q - t0 if t0 > q else 2 * p - t0
    y = (x_ - p) % T + p
    z = y if y <= q else 2 * q - y
    assert z == t0 and y != z
    r = f[z]
    y2 = (x_ - p) % (q - p) + p
    assert f[y2] != r
    t = table(["$x$", *[f"${v}$" for v in f]], [["$f(x)$", *[f"${v}$" for v in f.values()]]])
    w = [(n(f[y2]), "period-half", (f"Графикийг ${q-p}$ нэгж шилжүүлэхэд өөртэйгөө давхцана гэж үзжээ. Ингэж шилжүүлэхэд хоёр тэнхлэгийн хоорондох хэсэг эсрэг харна.", f"That assumes that a shift by ${q-p}$ units gives the same graph. After such a shift the part between the two lines faces the other way."))]
    w += [(n(v), "wrong-image", (f"$x = {x_}$ цэг хүснэгтийн ямар $x$-д очихыг дахин шалгаарай.", f"Check again to which $x$ of the table the point $x = {x_}$ goes.")) for v in f.values() if v not in (r, f[y2])]
    return P(f"$y = f(x)$ график $x = {p}$ шулууны хувьд ч, $x = {q}$ шулууны хувьд ч тэгш хэмтэй. Хүснэгтийг ашиглан $f({x_})$ утгыг олоорой.{t}", f"The graph of $y = f(x)$ is symmetric about the line $x = {p}$ and also about the line $x = {q}$. Use the table to find the value $f({x_})$.{t}",
             n(r), w, (f"Хоёр тэгш хэмийн хувиргалтыг дараалан хийхэд $2 \\cdot ({q} - {par(p)}) = {T}$ нэгж шилжилт гарна. Иймд $f({x_}) = f({y})$. $x = {q}$ шулууны хувьд $f({y}) = f({z}) = {r}$.", f"The two reflections one after the other make a shift of $2 \\cdot ({q} - {par(p)}) = {T}$ units. So $f({x_}) = f({y})$. By the line $x = {q}$, $f({y}) = f({z}) = {r}$."),
             ("Хоёр тэгш хэмийн хувиргалтыг дараалан хийхэд ямар шилжилт гарах вэ?", "What shift do the two reflections make when done one after the other?"), [f"Eq(({x_}-({y})) % {T}, 0)", f"Eq({2*q}-({y}), {z})"])


@Z.kind("figure", 4, [(Q(1, 2), 8, [16, 6, 4]), (1, 4, [8, 6, 2]), (0, 5, [8, 6, 3])])
def _(v, r, bad):
    lv = [{Q(v)}]
    for _i in range(3):
        lv.append({t for u in lv[-1] for t in (u / 2, 1 - u / 2)})
    assert len(lv[3]) == r and len(lv[2]) == bad[2]
    cnt = "$, $".join(str(len(s)) for s in lv[1:])
    tent = "x"
    for _i in range(3):
        tent = f"(1-Abs(2*{tent}-1))"
    b0 = ("Нэг давхар илүү тоолжээ.", "One layer too many was counted.") if r == 8 else ("Давхар бүрт хоёр дахин ихсэнэ гэж үзжээ. $f(x) = 1$ тэгшитгэл ганц шийдтэй.", "That assumes doubling in every layer. The equation $f(x) = 1$ has only one solution.")
    return P(f"Зурагт $f(x) = 1 - |2x - 1|$ функцийн $0 \\le x \\le 1$ дээрх графикийг өгчээ. $f(f(f(x))) = {rat(v)}$ тэгшитгэл $0 \\le x \\le 1$ дээр хэдэн шийдтэй вэ?", f"The figure shows the graph of $f(x) = 1 - |2x - 1|$ for $0 \\le x \\le 1$. How many solutions does $f(f(f(x))) = {rat(v)}$ have for $0 \\le x \\le 1$?",
             n(r), [(n(bad[0]), "always-double", b0), (n(bad[1]), "added", ("Давхрууд нэмэгдэхгүй. Дотор талын боломжит утга бүр өөрийн шийдүүдтэй.", "The layers do not add up. Every possible inner value has its own solutions.")), (n(bad[2]), "one-layer-less", ("$f$ гурван удаа давхарласан. Нэг давхрыг орхижээ.", "There are three layers of $f$. One was left out."))],
             (f"$f(x) = u$ тэгшитгэл $0 \\le u < 1$ үед $2$, $u = 1$ үед $1$ шийдтэй. Гаднаас нь дотогш тоолоход боломжит утгын тоо ${cnt}$ болно.", f"The equation $f(x) = u$ has $2$ solutions for $0 \\le u < 1$ and $1$ for $u = 1$. Counting from the outer layer inwards, the numbers of possible values are ${cnt}$."),
             ("Гаднах $f$-ээс эхэлж, дотор талд ямар утгууд байж болохыг бичээрэй.", "Begin with the outer $f$ and write which values can stand inside."),
             [f"Eq(({tent}).subs(x, {S(t)}), {S(v)})" for t in sorted(lv[3])], fig=plane(x=(0, 1), y=(0, 1), xStep=0.5, yStep=0.5, paths=[[(0, 0), (0.5, 1), (1, 0)]]))


@Z.kind("reverse", 4, [(1, 2, 3), (1, -4, 1), (2, 4, 5)])
def _(a, m, x_):
    t0 = Q(x_) - Q(m, 2 * a)
    r = a * (x_ - t0) ** 2 + m * t0
    f = f"{co(a, '(x - t)^2')} {'-' if m < 0 else '+'} {abs(m)}t"
    q = sp.expand(a * (x_ - T_) ** 2 + m * T_)
    assert min(q.subs(T_, Q(u, 4)) for u in range(-80, 81)) == r
    return P(f"$t$ бүх бодит утгыг авахад $y = {f}$ параболууд гарна. Тэдгээрийн ядаж нэг нь $({x_},\\ k)$ цэгийг дайрах хамгийн бага $k$-г олоорой.", f"As $t$ takes every real value, $y = {f}$ gives a family of parabolas. Find the least $k$ for which at least one of these parabolas passes through the point $({x_},\\ k)$.",
             f"$k = {rat(r)}$", [(f"$k = {m*x_}$", "vertex-only", (f"Энэ нь орой нь $x = {x_}$ дээр байх параболын өндөр. Түүнээс доогуур өнгөрөх парабол бий.", f"That is the height of the parabola whose vertex is at $x = {x_}$. Another one passes lower.")), (f"$k = {a*x_*x_}$", "t-zero", ("Зөвхөн $t = 0$ үеийн параболыг авчээ.", "That uses only the parabola with $t = 0$.")), (f"$k = {rat(m*t0)}$", "vertex-height", ("Энэ нь олсон параболын оройн өндөр. Асуусан цэг орой дээр биш байна.", "That is the height of the vertex of the parabola found. The point asked for is not at the vertex."))],
             (f"$x = {x_}$ үед $k = {poly(q)}$. Энэ нь $t$-ийн квадрат функц бөгөөд хамгийн бага утгаа $t = {rat(t0)}$ үед авна: $k = {rat(r)}$.", f"At $x = {x_}$, $k = {poly(q)}$. This is a quadratic in $t$ with its least value at $t = {rat(t0)}$: $k = {rat(r)}$."),
             (f"$x = {x_}$ орлуулаад $k$-г $t$-ийн функц гэж үзээрэй.", f"Put $x = {x_}$ and look at $k$ as a function of $t$."), [f"Eq(expand({a}*({x_}-t)**2+({m})*t - {a}*(t-({S(t0)}))**2), {S(r)})"])


Z5 = [("x", 1, 0, Q(-1, 4), 0), ("x + 1", 1, 1, Q(3, 4), 1), ("\\frac{x}{2}", Q(1, 2), 0, -1, 0)]


@Z.kind("figure", 5, [(0,), (1,), (2,)])
def _(i):
    e, m, c, lo, hi = Z5[i]
    x0 = Q(-c) / m
    sq = sp.expand((m * X + c) ** 2 - X)
    cnt = lambda k: len([r for r in set(sp.roots(sp.Poly(sq - k, X), multiple=True)) if r.is_real and r >= x0])
    assert [cnt(Q(v)) for v in (lo - Q(1, 5), lo, lo + Q(1, 9), hi, hi + Q(1, 9), hi + 3)] == [0, 1, 2, 2, 1, 1]
    K = lambda l, r: both(lo, hi, l, r, "k")
    dom = ("$x \\ge 0$",) * 2 if e == "x" else (f"${e} \\ge 0$, өөрөөр хэлбэл $x \\ge {rat(x0)}$", f"${e} \\ge 0$, that is $x \\ge {rat(x0)}$")
    tang = (1 / (2 * Q(m)) - c) / m
    return P(f"Зурагт $y = {e}$ шулуун ба $k = 3$ үеийн $y = \\sqrt{{x + k}}$ муруйг өгчээ. $k$ өөрчлөгдөхөд муруй хэвтээгээр шилжинэ. $\\sqrt{{x + k}} = {e}$ тэгшитгэл яг $2$ шийдтэй байх $k$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the line $y = {e}$ and the curve $y = \\sqrt{{x + k}}$ for $k = 3$. When $k$ changes, the curve moves sideways. Write, as a double inequality, all values of $k$ for which the equation $\\sqrt{{x + k}} = {e}$ has exactly $2$ solutions.",
             K("<", "="), [(K("<", "<"), "ends", (f"$k = {rat(hi)}$ үед муруйн эхлэл яг шулуун дээр байна. Тэнд хоёр шийд хэвээр.", f"At $k = {rat(hi)}$ the start of the curve lies on the line. There are still two solutions.")), (K("=", "="), "tangent", (f"$k = {rat(lo)}$ үед муруй шулууныг нэг л цэгт шүргэнэ.", f"At $k = {rat(lo)}$ the curve touches the line at one point only.")), (f"$k > {rat(lo)}$", "extra-root", (f"$k > {rat(hi)}$ үед квадрат тэгшитгэлийн хоёр шийдийн нэг нь ${e} \\ge 0$ нөхцөлийг хангахгүй.", f"For $k > {rat(hi)}$ one of the two roots of the quadratic fails ${e} \\ge 0$."))],
             (f"Квадрат зэрэгт дэвшүүлбэл $k = {poly(sq)}$, энд {dom[0]}. Энэ параболын орой $x = {rat(tang)}$ үед $k = {rat(lo)}$, хилийн $x = {rat(x0)}$ үед $k = {rat(hi)}$. Хоёр шийд {K('<', '=')} үед гарна.", f"Squaring gives $k = {poly(sq)}$ with {dom[1]}. This parabola has its vertex at $x = {rat(tang)}$ with $k = {rat(lo)}$, and at the end $x = {rat(x0)}$ it has $k = {rat(hi)}$. There are two solutions for {K('<', '=')}."),
             ("Хоёр онцгой байрлалыг олоорой: муруй шулууныг шүргэх үе ба муруйн эхлэл шулуун дээр байх үе.", "Find two special positions: the curve touching the line, and the start of the curve lying on the line."),
             [f"Eq(({sq}).subs(x, {S(tang)}), {S(lo)})", f"Eq(({sq}).subs(x, {S(x0)}), {S(hi)})", f"Eq(diff({sq}, x).subs(x, {S(tang)}), 0)"],
             fig=plane(paths=curve(lambda t: max(t + 3, 0) ** .5, (-3, 6), (-6, 6), 160), lines=[(float(m), c)], blue=[0]))


PARTS = [A, B, C, D, EE, FF, G, HH, Z]
