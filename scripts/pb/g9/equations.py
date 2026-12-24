# -*- coding: utf-8 -*-
"""Grade 9 · Equations and formulas.

Skill: solve an equation with the variable on both sides, with brackets and
fractions, say when it has no solution or infinitely many, solve a formula for
any of its letters, and write the equation for a story (numbers, shapes, money,
motion, mixtures).
What goes wrong: a term is moved without changing its sign, a whole number is
left out when the fractions are cleared, "0 = 0" is read as x = 0, only one term
of a formula is divided, speeds are added in a chase, percents are averaged
without the amounts, and x is given when the story asked for something else.
Can do it: chooses one unknown for an unfamiliar story, writes everything else
with it, solves, and answers the question that was asked.
"""
import math

from bank_kit import WHY, F, P, Part, W, ang, big, br, dec, geo_fig, lin, plane, rat, S, scatter, seg, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "equations-and-formulas", "g9-eq"
TITLE = ("Тэгшитгэл ба томьёо", "Equations & Formulas")
BLURB = ("Хоёр талдаа хувьсагчтай, хаалт ба бутархайтай тэгшитгэл, шийдийн тоо, томьёоноос үсэг олох, хөдөлгөөн ба холимгийн бодлого.",
         "Equations with the variable on both sides, brackets and fractions, the number of solutions, solving a formula for a letter, motion and mixtures.")
MASTERY = {
    "skill": ("Хоёр талдаа хувьсагчтай тэгшитгэлийг хаалт, бутархайтай нь бодож, шийдийн тоог тодорхойлж, томьёоноос хэрэгтэй үсгээ олж, бодлогын нөхцөлөөр тэгшитгэл зохионо.",
              "Solve equations with the variable on both sides, including brackets and fractions, decide how many solutions there are, solve a formula for a letter, and write an equation from a story."),
    "mistakes": [
        ("Гишүүнийг нөгөө талд шилжүүлэхдээ тэмдгийг нь өөрчлөхгүй орхих.", "Moving a term to the other side without changing its sign."),
        ("Бутархайг арилгахдаа бүхэл гишүүнийг үржүүлэхгүй орхих.", "Leaving a whole-number term out when clearing the fractions."),
        ("$0 = 0$ гарсныг $x = 0$ гэж ойлгох.", "Reading $0 = 0$ as $x = 0$."),
        ("Томьёоны нэг л гишүүнийг хуваах.", "Dividing only one term of a formula."),
        ("Гүйцэх хөдөлгөөнд хурдуудыг нэмэх.", "Adding the speeds when one traveller chases the other."),
        ("Эзэлхүүнийг тооцохгүйгээр хувиудын дунджийг авах.", "Averaging percents without looking at the amounts."),
    ],
    "canDo": ("Шинэ бодлогод нэг үл мэдэгдэгч сонгож, бусдыг түүгээр илэрхийлэн тэгшитгэл зохиож, яг асуусан зүйлд хариулна.",
              "Choose one unknown in an unfamiliar story, write everything else with it, solve, and answer exactly what was asked."),
}
WHY.update({
    "moved-without-sign": ("Гишүүнийг нөгөө талд шилжүүлэхэд тэмдэг нь өөрчлөгдөнө.", "A term changes its sign when it moves to the other side."),
    "sign-lost": ("Тэмдэг алдагдсан байна.", "A sign was lost."),
    "forgot-to-divide": ("$x$-ийн коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient of $x$."),
    "distribute-first-term-only": ("Хаалтын өмнөх тоогоор хоёр гишүүнийг хоёуланг нь үржүүлнэ.", "The number in front multiplies both terms in the bracket."),
    "distribute-sign": ("Хаалт нээхэд хоёр дахь гишүүний тэмдэг буруу гарчээ.", "The sign of the second term is wrong after opening the bracket."),
    "multiplied-one-term": ("Хоёр талын гишүүн бүрийг, бүхэл тоог нь ч үржүүлнэ.", "Every term is multiplied, the whole numbers too."),
    "divided-one-term": ("Гишүүн бүрийг хуваах ёстой.", "Every term has to be divided."),
    "wrong-operation": ("Үйлдлээ буруу сонгожээ.", "The wrong operation was used."),
    "wrong-inverse": ("Урвуу үйлдлийг буруу сонгожээ.", "The wrong inverse operation was used."),
    "partial-answer": ("Энэ бол бодолтын дунд гарсан зүйл. Бодлого өөр зүйл асуусан.", "That is a halfway result. The question asks for something else."),
    "zero-means-no-solution": ("$x = 0$ нь жинхэнэ шийд. Шийдгүй гэдэг нь огт өөр.", "$x = 0$ is a real solution. That is different from having none."),
    "identity-missed": ("Хоёр тал яг ижил илэрхийлэл болж байна уу?", "Do the two sides turn into the same expression?"),
    "contradiction-missed": ("$x$ алга болоод худал тэнцэтгэл үлдвэл шийд байхгүй.", "If $x$ disappears and a false statement is left, there is no solution."),
    "rates-added": ("Нэг зүгт явахад хурдны ялгавар чухал. Хурдуудыг нэмэхгүй.", "In the same direction the difference of the speeds matters. They are not added."),
    "rates-subtracted": ("Бие бие рүүгээ явахад хурдууд нэмэгдэнэ.", "Moving toward each other, the speeds add."),
    "one-traveller": ("Зөвхөн нэг хүний хурдыг ашигласан байна.", "Only one of the speeds was used."),
    "averaged-percents": ("Хэмжээ нь өөр тул хувиудын дунджийг шууд авч болохгүй.", "The amounts differ, so the percents cannot simply be averaged."),
    "missed-fixed": ("Тогтмол хэсгийг тооцоогүй байна.", "The fixed part was left out."),
    "one-step-off": ("Нэг алхмаар зөрсөн байна.", "One step out."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "inverted": ("Хуваалтыг урвуу хийжээ.", "The division is upside down."),
    "half-forgotten": ("Хагасыг авах буюу хоёр дахин авах алхмыг орхижээ.", "A factor of two was left out."),
    "wrong-reason": ("Энэ нь энд гарсан зүйл биш.", "That is not what happens here."),
})
KM = lambda v: (f"${rat(v)}$ км", f"${rat(v)}$ km")


def dr(v):
    """A short decimal where there is one, else a fraction."""
    return dec(v) if Q(v).q in (1, 2, 4, 5, 10) else rat(v)


HR = lambda v: (f"${dr(v)}$ цаг", f"${dr(v)}$ hours")
LT = lambda v: (f"${rat(v)}$ л", f"${rat(v)}$ L")
PC = lambda v: f"${dr(v)}\\%$"
TG = lambda v: (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks")
xe = lambda v: f"$x = {rat(v)}$"


def cnt(mn, en):
    return lambda v: (f"${rat(v)}$ {mn}", f"${rat(v)}$ {en}")


def back(m, b, x="x"):
    """mx + b with the plain number first."""
    return f"{rat(b)} {'-' if m < 0 else '+'} {'' if abs(m) == 1 else rat(abs(Q(m)))}{x}"


def dlin(m, b, x="x"):
    m, b = Q(m), Q(b)
    return f"{'' if m == 1 else dec(m)}{x} {'-' if b < 0 else '+'} {dec(abs(b))}"


def both(a, b, c, d):
    """Wrong solutions of ax + b = cx + d."""
    x = Q(d - b, a - c)
    o = [(xe(Q(d + b, a - c)), "moved-without-sign"), (xe(-x) if x else xe(1), "sign-lost"), (xe(d - b), "forgot-to-divide")]
    if a + c:
        o.insert(0, (xe(Q(d - b, a + c)), "moved-without-sign"))
    return o


def eq(a, b, c, d, x):
    return f"Eq({S(a)}*{S(x)} + {S(b)}, {S(c)}*{S(x)} + {S(d)})"


# --- figures ----------------------------------------------------------------
def strips(top, bottom):
    """Two strips of the same length cut into labelled parts: [(label, width), …]."""
    w = [sum(p[1] for p in r) for r in (top, bottom)]
    assert abs(w[0] - w[1]) < 1e-6, w
    k, pts, objs = 9 / w[0], {}, []
    for j, r in enumerate((top, bottom)):
        lo, hi = (1.7, 2.6) if j == 0 else (0, 0.9)
        out, inn = (hi, lo) if j == 0 else (lo, hi)
        x = 0.0
        for i, (l, wd) in enumerate([*r, (None, 0)]):
            pts[f"o{j}{i}"], pts[f"i{j}{i}"] = (x * k, out), (x * k, inn)
            objs.append(seg(f"o{j}{i}", f"i{j}{i}"))
            if l:
                objs += [seg(f"o{j}{i}", f"o{j}{i+1}", str(l)), seg(f"i{j}{i}", f"i{j}{i+1}")]
            x += wd
    return geo_fig(pts, objs, height=140)


def road(d, v, w, away=False):
    """Two travellers on one road: distance below, a speed above each end."""
    a, b = (f"{v} {{}} →", f"← {w} {{}}")
    pts = {"A": (0, 0), "B": (10, 0), "a": (0, 0.9), "b": (3, 0.9), "c": (7, 0.9), "d": (10, 0.9), "u": (0, -0.6), "w": (10, -0.6), "u1": (0, -0.8), "u2": (0, -0.4), "w1": (10, -0.8), "w2": (10, -0.4)}
    mk = lambda kmh, km: geo_fig(pts, [seg("A", "B"), {"kind": "ray", "from": "a", "to": "b", "label": f"{v} {kmh}", "color": "accent"}, {"kind": "ray", "from": "d", "to": "c", "label": f"{w} {kmh}", "color": "accent"},
                                         seg("u", "w", f"{d} {km}"), seg("u1", "u2"), seg("w1", "w2")], show=("A", "B"), height=140)
    return mk("км/ц", "км"), mk("km/h", "km")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хоёр талдаа хувьсагчтай тэгшитгэл", "Variables on both sides"),
         ("Хувьсагчтай гишүүдийг нэг талд, тоонуудыг нөгөө талд цуглуулна.", "Collect the variable on one side and the numbers on the other."),
         ("Хувьсагч хоёр талд нь байгаа тэгшитгэлийг бодох.", "Solve an equation with the variable on both sides."),
         ("Хоёр талаас коэффициент багатай $x$-тэй гишүүнийг хасна. Дараа нь энгийн хоёр алхамт тэгшитгэл үлдэнэ.", "Subtract the smaller $x$ term from both sides. A two-step equation is left."))


@A.kind("direct", 1, [(7, -4, 3, 12), (2, 9, 5, -6), (-3, 8, 4, -20)])
def _(a, b, c, d):
    x = Q(d - b, a - c)
    lo, k = min(a, c), abs(a - c)
    left = f"{lin(a - lo, b)} = {lin(c - lo, d)}"
    return P(f"${lin(a, b)} = {lin(c, d)}$ тэгшитгэлийг бодоорой.", f"Solve ${lin(a, b)} = {lin(c, d)}$.", xe(x), both(a, b, c, d),
             (f"Хоёр талаас ${lin(lo, 0)}$ хасна: ${left}$. ${k}x = {abs(d - b)}$, $x = {x}$.", f"Subtract ${lin(lo, 0)}$ from both sides: ${left}$. ${k}x = {abs(d - b)}$, so $x = {x}$."),
             ("Аль талын $x$-ийн коэффициент бага вэ?", "Which side has the smaller coefficient of $x$?"), [eq(a, b, c, d, x)])


@A.kind("figure", 1, [(4, 3, 2, 15), (5, 2, 3, 12), (3, 13, 5, 3)])
def _(a, b, c, d):
    x = Q(d - b, a - c)
    f = float(x)
    # widths true to the solution
    fig = strips([("x", f)] * a + [(b, b)], [("x", f)] * c + [(d, d)])
    return P("Хоёр зурвасын нийт урт тэнцүү. $x$-ийг олоорой.", "The two strips have the same total length. Find $x$.", xe(x), both(a, b, c, d),
             (f"${lin(a, b)} = {lin(c, d)}$. ${abs(a - c)}x = {abs(d - b)}$, $x = {x}$.",) * 2,
             ("Хоёр зурвасаас ижил тооны $x$ хэсгийг таслаад үзээрэй.", "Cut the same number of $x$ parts off both strips."), [eq(a, b, c, d, x)], fig=fig)


@A.kind("figure", 2, [(2, -1, -1, 5), (1, 3, -2, 0), (3, -2, 1, -4)])
def _(a, b, c, d):
    x = Q(d - b, a - c)
    y = a * x + b
    return P(f"Зурагт $y = {lin(a, b)}$ ба $y = {lin(c, d)}$ шулуунуудыг зуржээ. Зургийг ашиглан ${lin(a, b)} = {lin(c, d)}$ тэгшитгэлийн шийдийг бичээрэй.", f"The lines $y = {lin(a, b)}$ and $y = {lin(c, d)}$ are drawn. Use the picture to write the solution of ${lin(a, b)} = {lin(c, d)}$.", xe(x),
             [(xe(y), "partial-answer", ("Энэ нь огтлолцлын цэгийн $y$. Тэгшитгэлийн шийд нь $x$.", "That is the $y$ of the crossing point. The solution is its $x$.")), (xe(b), "wrong-reason", ("Энэ нь нэг шулууны $y$ тэнхлэгийг огтлох газар.", "That is where one line meets the $y$-axis.")), (xe(d), "wrong-reason", ("Энэ нь нэг шулууны $y$ тэнхлэгийг огтлох газар.", "That is where one line meets the $y$-axis.")), (xe(-x), "sign-lost")],
             (f"Хоёр шулуун $x = {x}$ үед огтлолцоно. Тэнд хоёр тал хоёулаа ${y}$.", f"The lines cross where $x = {x}$. There both sides equal ${y}$."),
             ("Хоёр тал тэнцүү байх цэгийг хайгаарай.", "Look for the point where both sides have the same value."), [eq(a, b, c, d, x)], fig=plane(lines=[(a, b), (c, d)]))


@A.kind("figure", 2, [(5, 3, 2, 27), (7, -5, 3, 15), (-4, 40, 2, 4)])
def _(a, b, c, d):
    x = Q(d - b, a - c)
    xs = range(4)
    t = lambda l, r: table(["$x$", *[f"${i}$" for i in xs]], [[l, *[f"${a*i+b}$" for i in xs]], [r, *[f"${c*i+d}$" for i in xs]]])
    g = abs(d - b)
    return P(f"Тэгшитгэлийн хоёр талын утгыг хүснэгтээр өгөв. Утгууд цаашид мөн ижил алхмаар өөрчлөгдөнө.{t('Зүүн тал', 'Баруун тал')}$x$-ийн ямар утганд хоёр тал тэнцэх вэ?", f"The table gives the values of the two sides of an equation. They go on changing in the same steps.{t('Left side', 'Right side')}For which $x$ are the two sides equal?", xe(x),
             [(xe(x - 1), "one-step-off"), (xe(x + 1), "one-step-off"), (xe(g), "forgot-to-divide", ("Энэ нь $x = 0$ үеийн ялгавар. Нэг алхамд хэдээр багасахыг олоорой.", "That is the gap at $x = 0$. See how much it shrinks in one step."))],
             (f"$x = 0$ үед ялгавар нь ${g}$, алхам бүрд ${abs(a-c)}$ нэгжээр багасна. ${g} \\div {abs(a-c)} = {x}$.", f"The gap is ${g}$ at $x = 0$ and shrinks by ${abs(a-c)}$ each step. ${g} \\div {abs(a-c)} = {x}$."),
             ("Хоёр мөрийн ялгавар алхам бүрд хэдээр багасаж байна вэ?", "By how much does the gap between the rows shrink each step?"), [eq(a, b, c, d, x)])


@A.kind("reverse", 2, [(6, 2, 13, 4), (-2, 3, -7, -3), (4, 9, -5, 2)])
def _(a, c, d, x):
    k = c * x + d - a * x
    return P(f"${lin(a, 0)} + k = {lin(c, d)}$ тэгшитгэлийн шийд $x = {x}$. $k$-г олоорой.", f"The solution of ${lin(a, 0)} + k = {lin(c, d)}$ is $x = {x}$. Find $k$.", f"$k = {k}$",
             [(f"$k = {c*x + d + a*x}$", "moved-without-sign"), (f"$k = {c*x + d}$", "partial-answer", ("Энэ нь баруун талын утга.", "That is the value of the right side.")), (f"$k = {-k}$", "sign-lost"), (f"$k = {k + 1}$", "arith")],
             (f"${a} \\cdot {br(x)} + k = {c} \\cdot {br(x)} {sg(d)}$, ${a*x} + k = {c*x+d}$, $k = {k}$.",) * 2, ("Шийдийг хоёр талд нь орлуулаарай.", "Substitute the solution into both sides."), [eq(a, k, c, d, x)])


@A.kind("compare", 2, [(3, 10, 7, -2), (2, -9, 6, 11), (4, 5, 9, -10)])
def _(a, b, c, d):
    m, n = a - c, c - a
    return P(f"${lin(a, b)} = {lin(c, d)}$. Анужин хоёр талаас ${a}x$ хасаад ${b} = {lin(n, d)}$ гэж бичив. Билгүүн хоёр талаас ${c}x$ хассан. Билгүүн ямар тэгшитгэл бичсэн бэ?", f"${lin(a, b)} = {lin(c, d)}$. Anujin subtracted ${a}x$ from both sides and wrote ${b} = {lin(n, d)}$. Bilguun subtracted ${c}x$ from both sides. What equation did Bilguun write?", f"${lin(m, b)} = {d}$",
             [(f"${lin(n, b)} = {d}$", "sign-lost"), (f"${lin(m, d)} = {b}$", "wrong-reason", ("Тогтмол тоонууд байрандаа үлдэнэ.", "The plain numbers stay where they are.")), (f"${lin(a + c, b)} = {d}$", "moved-without-sign"), (f"${lin(m, b)} = {-d}$", "sign-lost")],
             (f"${a}x - {c}x = {lin(m, 0)}$ тул ${lin(m, b)} = {d}$. Хоёулаа ижил шийд гаргана: $x = {rat(Q(d-b, m))}$.", f"${a}x - {c}x = {lin(m, 0)}$, so ${lin(m, b)} = {d}$. Both ways give the same solution: $x = {rat(Q(d-b, m))}$."),
             ("Баруун талд $x$ үлдэх үү?", "Is there any $x$ left on the right?"), [eq(a, b, c, d, Q(d - b, m)), f"Eq({m}*{S(Q(d-b, m))} + ({b}), {d})"])


@A.kind("multi-step", 2, [(4, -5, 1, 7, 6, 1), (5, 2, 3, 9, 4, -3), (8, -1, 3, 6, 10, 5)])
def _(a, b, c, d, m, n):
    k, r = a - c, d - b
    v = Q(r * m, k) + n
    return P(f"${lin(a, b)} = {lin(c, d)}$ бол ${lin(m, n)}$ илэрхийллийн утгыг олоорой.", f"If ${lin(a, b)} = {lin(c, d)}$, find the value of ${lin(m, n)}$.", f"${rat(v)}$",
             [(f"${rat(Q(r, k))}$", "partial-answer", ("Энэ нь $x$-ийн утга.", "That is the value of $x$.")), (f"${rat(v - n)}$", "partial-answer", (f"Энэ нь ${m}x$. Сүүлийн тоог тооцоогүй байна.", f"That is ${m}x$. The last number is still missing.")), (f"${rat(r + n)}$", "arith"), (f"${rat(v - 2*n)}$", "sign-lost")],
             (f"${k}x = {r}$. ${m}x$ нь ${k}x$-ээс ${m//k}$ дахин их: ${m}x = {rat(v-n)}$, хариу ${rat(v)}$.", f"${k}x = {r}$. ${m}x$ is ${m//k}$ times ${k}x$: ${m}x = {rat(v-n)}$, so the value is ${rat(v)}$.") if m % k == 0 else
             (f"$x = {rat(Q(r, k))}$. ${m} \\cdot {br(Q(r, k))} {sg(n)} = {rat(v)}$.",) * 2,
             ("$x$-ийг заавал олох шаардлагатай юу?", "Do you really need $x$ on its own?"), [eq(a, b, c, d, Q(r, k)), f"Eq({m}*{S(Q(r, k))} + ({n}), {S(v)})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Тэгшитгэл бодох шаардлагагүй. Зөвхөн асуусан алхмыг бичнэ.", "Do not solve anything. Write only the step asked for."),
         ("Бутархайг арилгах, хэмжигдэхүүнийг нэг хувьсагчаар илэрхийлэх.", "Clear fractions and write quantities with one variable."),
         ("Гишүүн бүрийг үржүүлнэ. Өгүүлбэрээс эхлээд нэг үл мэдэгдэгчээ нэрлэнэ.", "Multiply every term. In a story, name one unknown first."))


@B.kind("stripped-drill", 1, [(4, 6, 3, 1), (6, 9, 2, 5), (10, 4, 5, 3)])
def _(p, q, r, n):
    L = math.lcm(p, q, r)
    e = f"{F('x', p)} - {n} = {F('x + 1', q)} + {F(1, r)}"
    return P(f"${e}$ тэгшитгэлийн бутархайг арилгахын тулд хоёр талыг үржүүлэх хамгийн бага натурал тоог бичээрэй.", f"Write the smallest positive integer by which both sides of ${e}$ can be multiplied to clear the fractions.", f"${L}$",
             [(f"${p*q*r}$", "wrong-reason", ("Арилгана, гэхдээ хамгийн бага нь биш.", "It clears them, but it is not the smallest.")), (f"${p+q+r}$", "wrong-operation"), (f"${max(p, q, r)}$", "partial-answer", ("Энэ тоо бүх хуваарьт хуваагдахгүй.", "Not every denominator divides this number.")), (f"${2*L}$", "wrong-reason", ("Арилгана, гэхдээ хамгийн бага нь биш.", "It clears them, but it is not the smallest."))],
             (f"${p}$, ${q}$, ${r}$ гурвын хамгийн бага ерөнхий хуваагдагч нь ${L}$.", f"The least common multiple of ${p}$, ${q}$ and ${r}$ is ${L}$."),
             ("Хуваарь бүрд хуваагдах тоо хэрэгтэй.", "You need a number that every denominator divides."), [f"Eq(ilcm({p}, {q}, {r}), {L})"])


@B.kind("stripped-drill", 2, [(4, 2, 6, 1), (3, 5, 2, -3), (5, 1, 10, 7)])
def _(p, n, q, b):
    L = math.lcm(p, q)
    u, v = L // p, L // q
    e = f"{F('x', p)} - {n} = {F(lin(1, b), q)}"
    return P(f"${e}$ тэгшитгэлийн хоёр талыг {W(L, 'ins')} үржүүлж, бутархай ба хаалтгүй бичээрэй. Бодох шаардлагагүй.", f"Multiply both sides of ${e}$ by ${L}$ and write the result without fractions or brackets. Do not solve it.", f"${lin(u, -n*L)} = {lin(v, v*b)}$",
             [(f"${lin(u, -n)} = {lin(v, v*b)}$", "multiplied-one-term"), ((f"${lin(u, -n*L)} = {lin(v, b)}$", "distribute-first-term-only") if v > 1 else (f"${lin(u, -n*L)} = {lin(1, b*L)}$", "wrong-operation", (f"${L}$ нь хуваарьтайгаа хураагдана, иймд хүртвэр ${lin(1, b)}$ хэвээр үлдэнэ.", f"The ${L}$ cancels the denominator, so ${lin(1, b)}$ stays as it is."))), (f"${lin(u, n*L)} = {lin(v, v*b)}$", "sign-lost"), (f"${lin(L, -n*L)} = {lin(L, L*b)}$", "multiplied-one-term", ("Хуваарьтай нь хураах үлджээ.", "The denominators were not cancelled."))],
             (f"${L} \\cdot {F('x', p)} = {lin(u, 0)}$, ${L} \\cdot {n} = {n*L}$, ${L} \\cdot {F(lin(1, b), q)} = {lin(v, v*b)}$.",) * 2,
             (f"${n}$ гэсэн бүхэл тоо ч бас үржигдэнэ.", f"The whole number ${n}$ is multiplied too."), [f"Eq(expand({L}*(x/{p} - {n}) - ({u}*x - {n*L})), 0)", f"Eq(expand({L}*(x + ({b}))/{q} - ({v}*x + ({v*b}))), 0)"])


@B.kind("stripped-drill", 1, [("odd3", 3, 6), ("int4", 4, 6), ("even3", 3, -6)])
def _(k, m, c):
    T = {"odd3": ("Дараалсан гурван сондгой тооны хамгийн бага нь $n$.", "The smallest of three consecutive odd numbers is $n$.", "n + (n + 2) + (n + 4)"),
         "int4": ("Дараалсан дөрвөн бүхэл тооны хамгийн бага нь $n$.", "The smallest of four consecutive integers is $n$.", "n + (n + 1) + (n + 2) + (n + 3)"),
         "even3": ("Дараалсан гурван тэгш тооны хамгийн их нь $n$.", "The largest of three consecutive even numbers is $n$.", "n + (n - 2) + (n - 4)")}[k]
    return P(f"{T[0]} Нийлбэрийг нь $n$-ээр илэрхийлж хялбарчлаарай.", f"{T[1]} Write their sum in terms of $n$ and simplify.", f"${lin(m, c, 'n')}$",
             [(f"${lin(m, 3 if k != 'int4' else 4, 'n')}$", "wrong-reason", ("Дараагийн тоонууд хоорондоо хэдээр зөрөхийг дахин шалгаарай.", "Check again how far apart the numbers are.")), (f"${lin(m, -c, 'n')}$", "sign-lost"), (f"${lin(m, 0, 'n')}$", "partial-answer", ("Тоонууд хоорондоо тэнцүү биш.", "The numbers are not all equal.")), (f"${lin(1, c, 'n')}$", "arith")],
             (f"${T[2]} = {lin(m, c, 'n')}$.",) * 2, ("Тоонуудыг нэг нэгээр нь $n$-ээр бичээрэй.", "Write each number using $n$."), [f"Eq(expand({T[2].replace('n', 'x')} - ({m}*x + ({c}))), 0)"])


@B.kind("stripped-drill", 2, [(40, 500, 1000), (25, 1000, 5000), (60, 100, 500)])
def _(n, a, b):
    t = b * n
    return P(f"Хайрцагт ${n}$ ширхэг мөнгөн дэвсгэрт байна. $x$ ширхэг нь ${big(a)}$ төгрөгийнх, бусад нь ${big(b)}$ төгрөгийнх. Нийт дүнг $x$-ээр илэрхийлж хялбарчлаарай.", f"A box holds ${n}$ banknotes. $x$ of them are ${big(a)}$ tugrik notes and the rest are ${big(b)}$ tugrik notes. Write the total value in terms of $x$ and simplify.", f"${big(t)} - {b-a}x$",
             [(f"${a+b}x$", "wrong-reason", (f"Үлдсэн нь $x$ биш, ${n} - x$ ширхэг.", f"The rest is not $x$ notes, it is ${n} - x$.")), (f"${big(t)} + {b-a}x$", "sign-lost"), (f"${big(a*n)} + {b-a}x$", "wrong-reason", ("Хоёр төрлийн дэвсгэртийг сольжээ.", "The two kinds of notes are swapped.")), (f"${n} + {a}x$", "missed-fixed")],
             (f"${big(a)}x + {big(b)}({n} - x) = {big(t)} - {b-a}x$.",) * 2, (f"${big(b)}$ төгрөгийн дэвсгэрт хэдэн ширхэг вэ?", f"How many ${big(b)}$ tugrik notes are there?"), [f"Eq(expand({a}*x + {b}*({n} - x) - ({t} - {b-a}*x)), 0)"])


@B.kind("stripped-drill", 1, [(15, 60, 2), (12, 45, 1), (18, 50, 3)])
def _(v, w, h):
    t = lambda a, b, c, d, e: table([a, b, c], [[d, f"${v}$", f"$t + {h}$"], [e, f"${w}$", "$t$"]])
    return P(f"Хоёр аялагч нэг замаар явав.{t('Аялагч', 'Хурд (км/ц)', 'Хугацаа (ц)', 'Дугуйчин', 'Машин')}Дугуйчны явсан замыг $t$-ээр илэрхийлж, хаалтгүй бичээрэй.", f"Two travellers use the same road.{t('Traveller', 'Speed (km/h)', 'Time (h)', 'Cyclist', 'Car')}Write the distance the cyclist covers in terms of $t$, without brackets.", f"${lin(v, v*h, 't')}$",
             [(f"${lin(v, h, 't')}$", "distribute-first-term-only"), (f"${lin(v, 0, 't')}$", "missed-fixed", ("Дугуйчин эрт хөдөлсөн.", "The cyclist started earlier.")), (f"${lin(1, v*h, 't')}$", "distribute-first-term-only"), (f"${lin(w, w*h, 't')}$", "wrong-reason", ("Машины хурдыг ашигласан байна.", "The speed of the car was used."))],
             (f"Зам нь хурд үржих хугацаа: ${v}(t + {h}) = {lin(v, v*h, 't')}$.", f"Distance is speed times time: ${v}(t + {h}) = {lin(v, v*h, 't')}$."), ("Зам, хурд, хугацаа ямар холбоотой вэ?", "How are distance, speed and time connected?"), [f"Eq(expand({v}*(x + {h}) - ({v}*x + {v*h})), 0)"])


@B.kind("stripped-drill", 2, [(20, 12, 50), (40, 5, 10), (15, 8, 25)])
def _(p, n, q):
    c, d = Q(p, 100), Q(q * n, 100)
    return P(f"$x$ л ${p}\\%$ шүүстэй ундаанд ${n}$ л ${q}\\%$ шүүстэй ундаа нэмэв. Холимогт хэдэн литр цэвэр шүүс байгааг $x$-ээр илэрхийлээрэй. Аравтын бутархай ашиглана.", f"${n}$ L of a ${q}\\%$ juice drink is added to $x$ L of a ${p}\\%$ juice drink. Write the number of litres of pure juice in the mixture in terms of $x$. Use decimals.", f"${dlin(c, d)}$",
             [(f"${dlin(c, n)}$", "partial-answer", (f"${n}$ л нь бүгд цэвэр шүүс биш.", f"The ${n}$ L is not all pure juice.")), (f"${p}x + {q*n}$", "arith", ("Хувийг аравтын бутархайд шилжүүлээгүй байна.", "The percents were not turned into decimals.")), (f"${dec(c + Q(q, 100))}(x + {n})$", "averaged-percents", ("Хувиудыг шууд нэмж болохгүй. Ундаа бүрийн цэвэр шүүсийг тусад нь олоорой.", "The percents cannot simply be added. Find the pure juice in each drink separately.")), (f"${dlin(1, n)}$", "partial-answer", ("Энэ нь холимгийн нийт эзэлхүүн.", "That is the total volume of the mixture."))],
             (f"${dec(c)}x$ ба ${dec(Q(q, 100))} \\cdot {n} = {dec(d)}$ нийлээд ${dlin(c, d)}$.", f"${dec(c)}x$ and ${dec(Q(q, 100))} \\cdot {n} = {dec(d)}$ together give ${dlin(c, d)}$."), ("Ундаа тус бүрд хэдэн литр цэвэр шүүс байна вэ?", "How much pure juice does each drink hold?"), [f"Eq({S(d)}, Rational({q}, 100)*{n})", f"Eq({S(c)}*100, {p})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Хаалт ба бутархайтай тэгшитгэл", "Brackets and fractions"),
         ("Хаалт нээнэ, бутархайг арилгана, хувьсагчийг нэг талд цуглуулна.", "Open brackets, clear fractions, collect the variable on one side."),
         ("Хаалт, бутархай, аравтын бутархайтай тэгшитгэлийг алхам алхмаар бодох.", "Solve equations with brackets, fractions and decimals step by step."),
         ("Мөр бүрийг бичнэ. Олсон шийдээ анхны тэгшитгэлд орлуулж шалгана.", "Write every line. Substitute the solution into the original equation to check."))


@C.kind("direct", 1, [(3, -2, 5, 8), (-4, 1, -7, 11), (2, 7, -3, -11)])
def _(a, b, c, d):
    x = Q(d - a * b, a - c)
    e = f"{a}({lin(1, b)}) = {lin(c, d)}"
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", xe(x),
             [(xe(Q(d - b, a - c)), "distribute-first-term-only"), (xe(Q(d + a * b, a - c)), "distribute-sign"), (xe(-x), "sign-lost"), (xe(d - a * b), "forgot-to-divide")],
             (f"${lin(a, a*b)} = {lin(c, d)}$, ${lin(a-c, 0)} = {d - a*b}$, $x = {rat(x)}$.",) * 2, ("Эхлээд хаалтыг нээгээрэй.", "Open the bracket first."), [f"Eq({a}*({S(x)} + ({b})), {c}*{S(x)} + ({d}))"])


@C.kind("direct", 2, [(4, 2, -1, 3, 1, 2, 5), (5, 1, 2, 3, 2, -1, 9), (2, 4, 3, 5, 1, -2, 1)])
def _(a, p, q, b, r, s, n):
    # a(px + q) - b(rx + s) = n
    m, k = a * p - b * r, a * q - b * s
    x = Q(n - k, m)
    e = f"{a}({lin(p, q)}) - {b}({lin(r, s)}) = {n}"
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", xe(x),
             [(xe(Q(n - a * q - b * s, m)), "distribute-sign"), (xe(Q(n - a * q + s, m)), "distribute-first-term-only"), (xe(-x), "sign-lost"), (xe(Q(n + k, m)), "moved-without-sign")],
             (f"${lin(a*p, a*q)} {sg(-b*r)}x {sg(-b*s)} = {n}$, ${lin(m, k)} = {n}$, $x = {rat(x)}$.",) * 2, (f"$-{b}$ нь хоёр дахь хаалтын хоёр гишүүнийг үржүүлнэ.", f"$-{b}$ multiplies both terms of the second bracket."), [f"Eq({a}*({p}*{S(x)} + ({q})) - {b}*({r}*{S(x)} + ({s})), {n})"])


@C.kind("direct", 2, [(1, 6, 4, 3, -2, 7), (1, -2, 4, 1, 1, 7), (3, 1, 5, 1, -3, 2)])
def _(a, b, m, c, d, n):
    # (ax + b)/m = (cx + d)/n
    x = Q(m * d - n * b, n * a - m * c)
    e = f"{F(lin(a, b), m)} = {F(lin(c, d), n)}"
    w = [(xe(Q(n * d - m * b, m * a - n * c)) if m * a != n * c else xe(0), "inverted", ("Хүртвэрүүдийг өөрсдийнх нь хуваариар үржүүлжээ. Нөгөө талын хуваариар үржүүлнэ.", "Each numerator was multiplied by its own denominator. Use the other one."))]
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", xe(x),
             w + [(xe(Q(d - b, n * a - m * c)), "distribute-first-term-only"), (xe(-x), "sign-lost"), (xe(Q(m * d + n * b, n * a - m * c)), "moved-without-sign")],
             (f"${n}({lin(a, b)}) = {m}({lin(c, d)})$, ${lin(n*a, n*b)} = {lin(m*c, m*d)}$, $x = {rat(x)}$.",) * 2, (f"Хоёр талыг {W(m*n, 'ins')} үржүүлээрэй.", f"Multiply both sides by ${m*n}$."), [f"Eq(({a}*{S(x)} + ({b}))/Integer({m}), ({c}*{S(x)} + ({d}))/Integer({n}))"])


@C.kind("direct", 2, [(2, 5, 6, 1), (3, -2, 4, -3), (4, 1, 10, 4)])
def _(p, b, q, d):
    # x/p - b = x/q + d
    L = math.lcm(p, q)
    k = L // p - L // q
    x = Q(L * (d + b), k)
    e = f"{F('x', p)} {sg(-b)} = {F('x', q)} {sg(d)}"
    mid = f"${lin(k, 0)} = {L*(d+b)}$, " if k > 1 else ""
    mid_en = mid + "so "
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", xe(x),
             [(xe(Q(d + b, k)), "multiplied-one-term"), (xe(Q(L * (d - b), k)), "moved-without-sign"), (xe(-x), "sign-lost"), (xe(L * (d + b)) if k > 1 else xe(d + b + L), "forgot-to-divide")],
             (f"{W(L, 'ins')} үржүүлнэ: ${lin(L//p, -b*L)} = {lin(L//q, d*L)}$, {mid}$x = {rat(x)}$.", f"Multiply by ${L}$: ${lin(L//p, -b*L)} = {lin(L//q, d*L)}$, {mid_en}$x = {rat(x)}$."), ("Бүхэл тоонуудыг ч үржүүлэхээ бүү мартаарай.", "Do not forget to multiply the whole numbers."), [f"Eq({S(x)}/{p} - ({b}), {S(x)}/{q} + ({d}))"])


@C.kind("direct", 2, [("0.3", "1.2", "0.5", "-0.4"), ("1.5", "-0.7", "0.9", "1.7"), ("0.25", "2", "0.75", "0.5")])
def _(a, b, c, d):
    a, b, c, d = map(Q, (a, b, c, d))
    x = (d - b) / (a - c)
    n = 10 if all((10 * v).q == 1 for v in (a, b, c, d)) else 100
    o = lambda v: f"$x = {dec(v)}$"
    big_ = f"{lin(n*a, n*b)} = {lin(n*c, n*d)}"
    return P(f"${dlin(a, b)} = {dlin(c, d)}$ тэгшитгэлийг бодоорой.", f"Solve ${dlin(a, b)} = {dlin(c, d)}$.", o(x),
             [(o(-x), "sign-lost"), (o(x / 10), "arith", ("Аравтын орныг буруу тоолжээ.", "The decimal place was miscounted.")), (o(x * 10), "arith", ("Аравтын орныг буруу тоолжээ.", "The decimal place was miscounted.")), (o(d - b), "forgot-to-divide")],
             (f"{W(n, 'ins')} үржүүлнэ: ${big_}$, $x = {dec(x)}$.", f"Multiply by ${n}$: ${big_}$, so $x = {dec(x)}$."), (f"Хоёр талыг {W(n, 'ins')} үржүүлбэл бүхэл тоотой болно.", f"Multiplying both sides by ${n}$ gives whole numbers."), [eq(a, b, c, d, x)])


@C.kind("figure", 2, [((3, -2), (1, 8), (1, 1)), ((4, 1), (2, 11), (1, -2)), ((5, -6), (3, 2), (2, -1))])
def _(p, q, r):
    x = Q(q[1] - p[1], p[0] - q[0])
    l, h = p[0] * x + p[1], r[0] * x + r[1]
    per = 2 * (l + h)
    mi = lambda t: t.replace("-", "−")
    fig = geo_fig({"a": (0, 0), "b": (5, 0), "c": (5, 2.6), "d": (0, 2.6)}, [seg("a", "b", mi(lin(*p))), seg("b", "c", mi(lin(*r))), seg("c", "d", mi(lin(*q))), seg("d", "a")], height=150)
    u = cnt("см", "cm")
    return P("Тэгш өнцөгтийн талуудыг см-ээр тэмдэглэжээ. Периметрийг нь олоорой.", "The sides of the rectangle are marked in cm. Find its perimeter.", u(per),
             [(u(x), "partial-answer", ("Энэ нь зөвхөн $x$-ийн утга.", "That is only the value of $x$.")), (u(l + h), "half-forgotten"), (u(l * h), "wrong-reason", ("Энэ бол талбай.", "That is the area.")), (u(l), "partial-answer")],
             (f"Эсрэг талууд тэнцүү: ${lin(*p)} = {lin(*q)}$, $x = {x}$. Талууд нь ${l}$ ба ${h}$ см. $2({l} + {h}) = {per}$.", f"Opposite sides are equal: ${lin(*p)} = {lin(*q)}$, so $x = {x}$. The sides are ${l}$ and ${h}$ cm. $2({l} + {h}) = {per}$."),
             ("Тэгш өнцөгтийн аль талууд нь тэнцүү вэ?", "Which sides of a rectangle are equal?"), [eq(p[0], p[1], q[0], q[1], x), f"Eq(2*({l} + {h}), {per})"], fig=fig)


@C.kind("compare", 2, [(4, -2, 8, 12), (6, 5, 18, -12), (3, -7, 15, 9)])
def _(k, b, c, d):
    e = f"{k}({lin(1, b)}) = {lin(c, d)}"
    m, n = c // k, d // k
    x = Q(n - b, 1 - m)
    return P(f"${e}$. Номин хаалт нээлгүйгээр эхлээд хоёр талыг {W(k, 'dat')} хуваав. Номины гаргасан тэгшитгэл ба түүний шийдийг бичээрэй.", f"${e}$. Instead of opening the bracket, Nomin first divided both sides by ${k}$. Write the equation Nomin got and its solution.", f"${lin(1, b)} = {lin(m, n)},\\ x = {rat(x)}$",
             [(f"${lin(1, b)} = {lin(m, d)},\\ x = {rat(Q(d - b, 1 - m))}$", "divided-one-term"), (f"${lin(1, b)} = {lin(c, n)},\\ x = {rat(Q(n - b, 1 - c))}$", "divided-one-term"), (f"${lin(1, b)} = {lin(m, n)},\\ x = {rat(-x)}$", "sign-lost")],
             (f"${lin(c, d)}$ илэрхийллийн хоёр гишүүн хоёулаа {W(k, 'dat')} хуваагдана: ${lin(1, b)} = {lin(m, n)}$. ${b - n} = {lin(m-1, 0)}$, $x = {rat(x)}$.", f"Both terms of ${lin(c, d)}$ are divided by ${k}$: ${lin(1, b)} = {lin(m, n)}$. ${b - n} = {lin(m-1, 0)}$, so $x = {rat(x)}$."),
             ("Баруун талын хоёр гишүүнийг хоёуланг нь хуваана.", "Divide both terms on the right."), [f"Eq({k}*({S(x)} + ({b})), {c}*{S(x)} + ({d}))", f"Eq({S(x)} + ({b}), {m}*{S(x)} + ({n}))"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тэгшитгэл хэдэн шийдтэй вэ?", "How many solutions?"),
         ("Хувьсагч алга болбол үлдсэн тэнцэтгэл үнэн үү, худал уу гэдгийг харна.", "If the variable disappears, look at what is left: is it true or false?"),
         ("Нэг шийдтэй, шийдгүй, төгсгөлгүй олон шийдтэй тэгшитгэлийг ялгах.", "Tell apart equations with one solution, no solution and infinitely many."),
         ("Үнэн тэнцэтгэл үлдвэл бүх тоо шийд болно. Худал тэнцэтгэл үлдвэл шийдгүй.", "A true statement means every number is a solution. A false one means there is none."))
NONE, ALL = ("шийдгүй", "no solution"), ("төгсгөлгүй олон шийдтэй", "infinitely many solutions")
ONE = lambda v: (f"нэг шийдтэй, $x = {rat(v)}$", f"one solution, $x = {rat(v)}$")


@D.kind("direct", 1, [(3, 2, 3, 6), (4, -1, 4, 3), (5, 2, 2, 10)])
def _(a, b, c, d):
    e = f"{a}({lin(1, b)}) = {lin(c, d)}"
    same = a == c
    x = None if same else Q(d - a * b, a - c)
    good = (ALL if a * b == d else NONE) if same else ONE(x)
    w = [(ALL, "identity-missed", ("Хаалт нээгээд хоёр талыг дахин жишээрэй.", "Open the bracket and compare the two sides again.")), (NONE, "contradiction-missed" if a * b != d and same else "zero-means-no-solution" if not same else "identity-missed"), (ONE(0), "zero-means-no-solution", ("Хувьсагч алга болсныг $x = 0$ гэж ойлгож болохгүй.", "The variable disappearing does not mean $x = 0$.")), (ONE(1), "arith")]
    return P(f"${e}$ тэгшитгэл хэдэн шийдтэй вэ? Ганц шийдтэй бол шийдийг нь бичээрэй.", f"How many solutions does ${e}$ have? If there is just one, write it.", good, [q for q in w if q[0] != good],
             ((f"Хаалт нээхэд зүүн тал ${lin(a, a*b)}$ болж, баруун талтай яг ижил байна. Иймд бүх тоо шийд болно.", f"With the bracket opened the left side is ${lin(a, a*b)}$, exactly the same as the right side, so every number is a solution.") if good is ALL else
              (f"${lin(a, a*b)} = {lin(c, d)}$. ${lin(a, 0)}$ хасахад ${a*b} = {d}$ үлдэнэ. Энэ нь худал, иймд шийдгүй.", f"${lin(a, a*b)} = {lin(c, d)}$. Taking away ${lin(a, 0)}$ leaves ${a*b} = {d}$, which is false, so there is no solution.") if same else
              (f"${lin(a, a*b)} = {lin(c, d)}$, ${a-c}x = {d-a*b}$, $x = {x}$. Тэг бол жинхэнэ шийд.", f"${lin(a, a*b)} = {lin(c, d)}$, ${a-c}x = {d-a*b}$, $x = {x}$. Zero is a real solution.")),
             ("Хаалт нээгээд хувьсагчтай гишүүдийг нэг талд гаргаарай.", "Open the bracket and collect the variable."), [f"Eq(expand({a}*(x + ({b})) - ({c}*x + ({d}))), {0 if good is ALL else a*b-d if same else f'{a-c}*x'})"])


@D.kind("figure", 1, [((2, 1), (2, -3)), ((-1, 2), (1, -2)), ((Q(-1, 2), 3), (Q(-1, 2), -1))])
def _(p, q):
    par = p[0] == q[0]
    x = None if par else Q(q[1] - p[1], p[0] - q[0])
    good = NONE if par else ONE(x)
    w = [(ALL, "identity-missed", ("Хоёр шулуун давхцаагүй байна.", "The two lines do not lie on top of each other.")), (NONE, "contradiction-missed", ("Шулуунууд огтлолцож байна.", "The lines do cross.")), (ONE(p[1]), "wrong-reason", ("Энэ нь нэг шулууны $y$ тэнхлэгийг огтлох газар.", "That is where one line meets the $y$-axis.")), (ONE(0), "zero-means-no-solution", ("$x = 0$ үед хоёр шулуун өөр өөр өндөрт байна.", "At $x = 0$ the lines are at different heights."))]
    return P("Нэг тэгшитгэлийн хоёр талыг хоёр шулуунаар дүрсэлжээ. Тэгшитгэл хэдэн шийдтэй вэ? Ганц шийдтэй бол шийдийг нь бичээрэй.", "The two lines show the two sides of an equation. How many solutions does the equation have? If there is just one, write it.", good, [z for z in w if z[0] != good],
             ("Шулуунууд параллель, хэзээ ч огтлолцохгүй. Хоёр тал хэзээ ч тэнцэхгүй.", "The lines are parallel and never meet, so the two sides are never equal.") if par else (f"Шулуунууд нэг цэгт, $x = {x}$ үед огтлолцоно.", f"The lines meet at one point, where $x = {x}$."),
             ("Огтлолцлын цэг юуг илэрхийлэх вэ?", "What does a crossing point mean?"), [f"Eq({S(p[0])}, {S(q[0])})", f"Ne({p[1]}, {q[1]})"] if par else [eq(p[0], p[1], q[0], q[1], x)], fig=plane(lines=[p, q]))


@D.kind("reverse", 2, [(3, 2, -1, 7), (2, -4, 5, 1), (5, 3, 2, -8)])
def _(a, p, q, c):
    # kx + c = a(px + q) has no solution
    k = a * p
    return P(f"$kx {sg(c)} = {a}({lin(p, q)})$ тэгшитгэл шийдгүй. $k$-г олоорой.", f"The equation $kx {sg(c)} = {a}({lin(p, q)})$ has no solution. Find $k$.", f"$k = {k}$",
             [(f"$k = {p}$", "distribute-first-term-only", ("Хаалтын өмнөх тоогоор үржүүлээгүй байна.", "The number in front of the bracket was not used.")), (f"$k = {-k}$", "sign-lost"), (f"$k = {a*q - c}$", "wrong-reason", ("Тогтмол тоонуудаас $k$ хамаарахгүй.", "$k$ does not depend on the plain numbers.")), (f"$k = {a + p}$", "wrong-operation")],
             (f"Баруун тал ${lin(k, a*q)}$. $k = {k}$ үед $x$ алга болж, ${c} = {a*q}$ гэсэн худал тэнцэтгэл үлдэнэ.", f"The right side is ${lin(k, a*q)}$. With $k = {k}$ the $x$ disappears and the false statement ${c} = {a*q}$ is left."),
             ("$x$ алга болохын тулд хоёр талын юу нь ижил байх вэ?", "What must match on both sides for $x$ to disappear?"), [f"Eq(expand(({k})*x + ({c}) - {a}*({p}*x + ({q}))), {c - a*q})", f"Ne({c - a*q}, 0)"])


@D.kind("reverse", 3, [(2, 3, 10), (3, -4, 9), (4, 2, -20)])
def _(k, a, c):
    # ax*? + c = k(…x + b) true for all x : ax + c = k(3x + b)
    m, b = k * a, c // k
    return P(f"$ax {sg(c)} = {k}({lin(a, 0)} + b)$ тэнцэтгэл $x$-ийн бүх утганд үнэн. $a$ ба $b$-г олоорой.", f"The equation $ax {sg(c)} = {k}({lin(a, 0)} + b)$ is true for every $x$. Find $a$ and $b$.", f"$a = {m},\\ b = {b}$",
             [(f"$a = {m},\\ b = {c}$", "distribute-first-term-only"), (f"$a = {a},\\ b = {b}$", "distribute-first-term-only"), (f"$a = {m},\\ b = {-b}$", "sign-lost"), (f"$a = {a},\\ b = {c}$", "distribute-first-term-only")],
             (f"${k}({lin(a, 0)} + b) = {lin(m, 0)} + {k}b$. Иймд $a = {m}$, ${k}b = {c}$, $b = {b}$.", f"${k}({lin(a, 0)} + b) = {lin(m, 0)} + {k}b$. So $a = {m}$ and ${k}b = {c}$, $b = {b}$."),
             ("Хоёр тал яг ижил илэрхийлэл байх ёстой.", "The two sides must be the same expression."), [f"Eq(expand({m}*x + ({c}) - {k}*({a}*x + ({b}))), 0)"])


AL, SO, NE = ("үргэлж үнэн", "always true"), ("зөвхөн $0$-ийн хувьд үнэн", "true only for $0$"), ("хэзээ ч үнэн биш", "never true")


@D.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    mn, en, good, l, r, ck, w = [
        ("Тоог $2$ дахин ихэсгээд $6$-г нэмсэн нь уг тоон дээр $3$-ыг нэмээд $2$ дахин ихэсгэсэнтэй тэнцүү.", "$2$ times a number plus $6$ equals $2$ times the sum of the number and $3$.", AL, "2n + 6", "2(n + 3)", ["Eq(expand(2*x + 6 - 2*(x + 3)), 0)"], ("$2(n + 3) = 2n + 6$ тул хоёр тал ижил.", "$2(n + 3) = 2n + 6$, so the two sides are identical.")),
        ("Тооны $5$ дахин их утга түүний $2$ дахин их утгатай тэнцүү.", "$5$ times a number equals $2$ times the same number.", SO, "5n", "2n", ["Eq(5*0, 2*0)", "Ne(5*1, 2*1)", "Eq(expand(5*x - 2*x), 3*x)"], ("$3n = 0$, эндээс $n = 0$.", "$3n = 0$, so $n = 0$.")),
        ("Тоог $4$ дахин ихэсгээд $1$-ийг нэмсэн нь тэр тооны $4$ дахин их утгаас $3$-ыг хассантай тэнцүү.", "$4$ times a number plus $1$ equals $4$ times the number minus $3$.", NE, "4n + 1", "4n - 3", ["Eq(expand(4*x + 1 - (4*x - 3)), 4)"], ("$4n$ хасахад $1 = -3$ үлдэнэ, энэ нь худал.", "Taking away $4n$ leaves $1 = -3$, which is false."))][i]
    return P(f"«{mn}» Энэ нь үргэлж үнэн үү, зөвхөн нэг тооны хувьд үнэн үү, эсвэл хэзээ ч үнэн биш үү? Нэг тоо байвал бичээрэй.", f"“{en}” Is this always true, true for just one number, or never true? If it is one number, write it.", good,
             [(q, t, y) for q, t, y in [(AL, "identity-missed", ("Хоёр өөр тоогоор шалгаж үзээрэй.", "Try it with two different numbers.")), (SO, "zero-means-no-solution", ("$n = 0$ ба өөр нэг тоогоор шалгаарай.", "Try $n = 0$ and another number.")), (NE, "contradiction-missed", ("$0$-ийг орлуулж шалгаарай.", "Substitute $0$ to check.")), ((("зөвхөн $1$-ийн хувьд үнэн", "true only for $1$")), "arith", ("$1$-ийг орлуулж шалгаарай.", "Substitute $1$ to check."))] if q is not good],
             (f"Тоог $n$ гэвэл ${l} = {r}$. {w[0]}", f"Call the number $n$: ${l} = {r}$. {w[1]}"), ("Тоог $n$ гээд хоёр талыг бичээрэй.", "Call the number $n$ and write both sides."), ck)


@D.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    a, b, m = [(1500, 2000, 900), (24, 30, 2), (3, 8, 5)][i]
    mn, en, um, ue, who, whoe = [
        (f"А такси суухад ${a}$, Б такси суухад ${b}$ төгрөг авна. Хоёулаа километр тутамд ${m}$ төгрөг нэмнэ.", f"Taxi A costs ${a}$ tugriks to start and taxi B costs ${b}$. Both add ${m}$ tugriks per kilometre.", "төгрөгөөр", "tugriks", ("Хэдэн километрийн дараа төлбөр нь тэнцэх вэ?", "After how many kilometres are the fares equal?"), ("А хямд", "A is cheaper")),
        (f"Нэг лаа ${a}$ см, нөгөө нь ${b}$ см өндөр. Хоёуланг нь зэрэг асаахад цагт тус бүр ${m}$ см богиносно.", f"One candle is ${a}$ cm tall and another ${b}$ cm. They are lit together and each gets ${m}$ cm shorter every hour.", "см-ээр", "cm", ("Хоёулаа шатаж байх хугацаанд хэдэн цагийн дараа өндөр нь тэнцэх вэ?", "While both are burning, after how many hours are they the same height?"), ("эхнийх нь намхан", "the first is shorter")),
        (f"Сараа гараанаас ${a}$ км, Дорж ${b}$ км урагш зогсож байв. Хоёулаа цагт ${m}$ км хурдтай нэг зүгт явлаа.", f"Saraa stands ${a}$ km past the start and Dorj ${b}$ km past it. They walk the same way, both at ${m}$ km an hour.", "км-ээр", "km", ("Сараа хэдэн цагийн дараа Доржийг гүйцэх вэ?", "After how many hours does Saraa catch up with Dorj?"), ("Сараа хойно", "Saraa is behind"))][i]
    g = b - a
    sgn = "-" if i == 1 else "+"
    n = lambda v: (f"${rat(v)}$ {['км', 'цаг', 'цаг'][i]}", f"${rat(v)}$ {['km', 'hours', 'hours'][i]}")
    return P(f"{mn} {who[0]} Тайлбарлаарай.", f"{en} {who[1]} Explain.", (f"Хэзээ ч үгүй, үргэлж ${g}$ {um} зөрнө", f"never, they always differ by ${g}$ {ue}"),
             [(n(Q(g, m)), "contradiction-missed", ("Ялгавар нь огт өөрчлөгдөхгүй байна.", "The difference never changes.")), (n(Q(b, m)), "contradiction-missed", ("Ялгавар нь огт өөрчлөгдөхгүй байна.", "The difference never changes.")), (n(0), "zero-means-no-solution", ("Эхлэхэд ч хоёр хэмжээ тэнцүү биш.", "They are not equal at the start either."))],
             (f"${a} {sgn} {m}x = {b} {sgn} {m}x$ тэгшитгэлээс ${a} = {b}$ гарна. Энэ нь худал тул шийдгүй.", f"${a} {sgn} {m}x = {b} {sgn} {m}x$ leads to ${a} = {b}$, which is false, so there is no solution."), ("Тэгшитгэл зохиогоод $x$-ийг нэг талд гаргаарай.", "Write the equation and collect $x$."), [f"Eq(expand(({b} {sgn} {m}*x) - ({a} {sgn} {m}*x)), {g})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Томьёоноос үсэг олох", "Solving a formula for a letter"),
         ("Бусад үсгийг тоо мэтээр үзэж, асуусан үсгийг ганцааранг нь үлдээнэ.", "Treat the other letters as numbers and get the asked letter alone."),
         ("Томьёог хэрэгтэй үсгийн хувьд бодож ашиглах.", "Rearrange a formula for the letter you need and use it."),
         ("Тоотой тэгшитгэл шиг урвуу үйлдлийг ээлжлэн хийнэ.", "Undo the operations one by one, just as with numbers."))
FORM = {  # formula, letter, answer, wrongs, sympy: (lhs, rhs, letter, answer), working
    "v": ("v = u + at", "t", F("v - u", "a"), [(F("v", "a") + " - u", "divided-one-term"), ("v - u - a", "wrong-operation"), (F("v + u", "a"), "wrong-inverse"), (F("a", "v - u"), "inverted")], "Eq((v - u)/a*a + u, v)", "v - u = at"),
    "P": ("P = 2a + 2b", "b", F("P - 2a", "2"), [("P - a", "divided-one-term"), ("P - 2a", "forgot-to-divide", ("$2$-т хуваах үлджээ.", "It still has to be divided by $2$.")), (F("P + 2a", "2"), "wrong-inverse"), (F("P", "2") + " - 2a", "divided-one-term")], "Eq(expand(2*a + 2*((P - 2*a)/2)), P)", "P - 2a = 2b"),
    "y": ("y = kx + b", "x", F("y - b", "k"), [(F("y", "k") + " - b", "divided-one-term"), (F("y + b", "k"), "wrong-inverse"), ("k(y - b)", "wrong-operation"), ("y - b - k", "wrong-operation")], "Eq(expand(k*((y - b)/k) + b), y)", "y - b = kx"),
    "S": ("S = \\frac{ah}{2}", "h", F("2S", "a"), [(F("S", "2a"), "half-forgotten", ("$2$-т хуваасныг үржүүлж буцаана.", "Undo dividing by $2$ with multiplying.")), (F("S", "a"), "half-forgotten"), ("2S - a", "wrong-operation"), (F("a", "2S"), "inverted")], "Eq(a*(2*S/a)/2, S)", "2S = ah"),
    "V": ("V = \\frac{1}{3}Sh", "S", F("3V", "h"), [(F("V", "3h"), "wrong-operation", ("$\\frac{1}{3}$-ийг $3$-аар үржүүлж арилгана.", "Clear $\\frac{1}{3}$ by multiplying by $3$.")), (F("V", "h"), "forgot-to-divide", ("$\\frac{1}{3}$-ийг тооцоогүй байна.", "The $\\frac{1}{3}$ was left out.")), ("3V - h", "wrong-operation"), (F("h", "3V"), "inverted")], "Eq(Rational(1,3)*(3*V/h)*h, V)", "3V = Sh"),
    "T": ("S = \\frac{(a + b)h}{2}", "a", F("2S", "h") + " - b", [(F("2S - b", "h"), "divided-one-term", ("Эхлээд $h$-д хуваана, дараа нь $b$-г хасна.", "Divide by $h$ first, then subtract $b$.")), (F("S", "h") + " - b", "half-forgotten"), (F("2S", "h") + " + b", "wrong-inverse"), (F("S", "2h") + " - b", "half-forgotten")], "Eq(expand(((2*S/h - b) + b)*h/2), S)", "\\frac{2S}{h} = a + b"),
    "vt": ("v = \\frac{s}{t}", "t", F("s", "v"), [("sv", "wrong-operation"), (F("v", "s"), "inverted"), ("s - v", "wrong-operation")], "Eq(s/(s/v), v)", "vt = s"),
    "ro": ("\\rho = \\frac{m}{V}", "V", F("m", "\\rho"), [("m\\rho", "wrong-operation"), (F("\\rho", "m"), "inverted"), ("m - \\rho", "wrong-operation")], "Eq(m/(m/v), v)", "\\rho V = m"),
    "D": ("D = \\frac{m}{n - 1}", "n", F("m", "D") + " + 1", [(F("m", "D") + " - 1", "wrong-inverse"), (F("m + 1", "D"), "divided-one-term"), ("mD + 1", "wrong-operation")], "Eq(m/((m/d + 1) - 1), d)", "D(n - 1) = m,\\ n - 1 = \\frac{m}{D}"),
}


def _formula(k):
    f, x, a, w, ck, mid = FORM[k]
    return P(f"${f}$ томьёоноос ${x}$ үсгийг олох томьёо гаргаарай.", f"Solve the formula ${f}$ for ${x}$.", f"${x} = {a}$", [(f"${x} = {t[0]}$", *t[1:]) for t in w],
             (f"${mid}$, эндээс ${x} = {a}$.", f"${mid}$, so ${x} = {a}$."), (f"${x}$ дээр ямар үйлдлүүд хийгдсэн бэ? Сүүлийнхээс нь эхэлж буцаагаарай.", f"What was done to ${x}$? Undo the last step first."), [ck.replace("S", "s")])


E.kind("direct", 1, [("P",), ("v",), ("y",)])(_formula)
E.kind("direct", 2, [("S",), ("V",), ("T",)])(_formula)
E.kind("direct", 2, [("vt",), ("ro",), ("D",)])(_formula)


@E.kind("figure", 2, [(39, 6, 5), (56, 7, 6), (27, 4, 5)])
def _(s, h, b):
    a = Q(2 * s, h) - b
    assert a > b
    fig = geo_fig({"A": (0, 0), "B": (float(a), 0), "C": (b, h), "D": (0, h)}, [seg("A", "B", "a"), seg("B", "C"), seg("C", "D", str(b)), seg("D", "A", str(h)), ang("A", "B", "D", right=True)], height=170)
    u = cnt("см", "cm")
    v = lambda q: (f"${dec(q)}$ см", f"${dec(q)}$ cm") if Q(q).q in (1, 2, 4, 5, 10) else u(q)
    return P(f"Трапецын талбай ${s}$ см². Зурагт өндөр ба нэг суурийг см-ээр өгөв. Нөгөө суурь $a$-г олоорой.", f"The area of the trapezoid is ${s}$ cm². The height and one base are marked in cm. Find the other base $a$.", v(a),
             [(v(a + b), "partial-answer", ("Энэ нь хоёр суурийн нийлбэр.", "That is the sum of the two bases.")), (u(Q(s, h) - b) if Q(s, h) > b else u(Q(s, h)), "half-forgotten"), (v(a + 2 * b), "wrong-inverse"), (u(Q(2 * s - b, h)), "divided-one-term")],
             (f"$\\frac{{(a + {b}) \\cdot {h}}}{{2}} = {s}$, $a + {b} = {dec(a+b)}$, $a = {dec(a)}$.",) * 2, ("Талбай нь суурийн нийлбэрийн хагасыг өндрөөр үржүүлсэнтэй тэнцүү.", "The area is half the sum of the bases times the height."), [f"Eq(({S(a)} + {b})*{h}/2, {s})"], fig=fig)


@E.kind("figure", 3, [(4, 3, 61), (3, 4, 51), (6, 3, 91)])
def _(k, n, m):
    # n shapes with k sides in a row: (k-1)n + 1 sticks
    pts, objs, c = {}, [], [0]

    def stick(p, q):
        i, t = c[0], 0.1
        pts[f"p{i}"] = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        pts[f"q{i}"] = (q[0] + t * (p[0] - q[0]), q[1] + t * (p[1] - q[1]))
        objs.append(seg(f"p{i}", f"q{i}"))
        c[0] += 1
    if k == 4:
        for i in range(n + 1):
            stick((i * 2, 0), (i * 2, 2))
        for i in range(n):
            stick((i * 2, 0), (i * 2 + 2, 0)), stick((i * 2, 2), (i * 2 + 2, 2))
    elif k == 3:
        z = [(i, 0 if i % 2 == 0 else 1.732) for i in range(n + 2)]
        for i in range(n + 1):
            stick(z[i], z[i + 1])
        for i in range(n):
            stick(z[i], z[i + 2])
    else:
        w, d = math.sqrt(3), 1
        for i in range(n + 1):
            stick((i * w, 0), (i * w, d))
        for i in range(n):
            for s, y in ((-1, 0), (1, d)):
                stick((i * w, y), (i * w + w / 2, y + s * 0.5)), stick((i * w + w / 2, y + s * 0.5), (i * w + w, y))
    assert c[0] == (k - 1) * n + 1
    x = Q(m - 1, k - 1)
    nm = {4: ("квадрат", "squares"), 3: ("гурвалжин", "triangles"), 6: ("зургаан өнцөгт", "hexagons")}[k]
    u = lambda v: (f"${rat(v)}$ {nm[0]}", f"${rat(v)}$ {nm[1]}")
    return P(f"Шүдэнзээр {nm[0]} эгнүүлэн хийв. Зурагт ${n}$ {nm[0]} байна. ${m}$ шүдэнзээр ийм хэдэн {nm[0]} эгнүүлж болох вэ?", f"Matchsticks make a row of {nm[1]}. The picture shows ${n}$ {nm[1]}. How many {nm[1]} are there in a row made with ${m}$ matchsticks?", u(x),
             [(u(math.floor(Q(m, k))), "missed-fixed", ("Хөрш хоёр дүрс нэг шүдэнзийг хуваалцана.", "Neighbours share a matchstick.")), (u(x + 1), "one-step-off"), (u(x - 1), "one-step-off"), (u(m - 1), "forgot-to-divide")],
             (f"Дүрс бүр ${k-1}$ шүдэнз нэмнэ, эхэнд нэг илүү: $M = {k-1}n + 1$. $n = \\frac{{{m} - 1}}{{{k-1}}} = {x}$.", f"Each shape adds ${k-1}$ matchsticks, plus one at the start: $M = {k-1}n + 1$. $n = \\frac{{{m} - 1}}{{{k-1}}} = {x}$."), ("Дахиад нэг дүрс нэмэхэд хэдэн шүдэнз хэрэгтэй вэ?", "How many matchsticks does one more shape need?"), [f"Eq({k-1}*{x} + 1, {m})", f"Eq({k} + {k-1}*{n-1}, {c[0]})"], fig=geo_fig(pts, objs, height=130))


@E.kind("compare", 2, [(0,), (60,), (12,)])
def _(k):
    x = (Q(k) - 32) / Q(4, 5)
    t = lambda v: f"${rat(v)}^\\circ$"
    q = ("Цельсийн ямар температурт хоёр хэмжүүр ижил тоо заах вэ?", "At what Celsius temperature do both scales show the same number?") if k == 0 else (f"Фаренгейтийн тоо Цельсийн тооноос ${k}$ нэгжээр их байх Цельсийн температурыг олоорой.", f"At what Celsius temperature is the Fahrenheit number ${k}$ more than the Celsius number?")
    r = "C" if k == 0 else f"C + {k}"
    return P(f"Цельс, Фаренгейтийн температурын хамаарал $F = \\frac{{9}}{{5}}C + 32$. {q[0]}", f"Celsius and Fahrenheit temperatures are related by $F = \\frac{{9}}{{5}}C + 32$. {q[1]}", t(x),
             [(t(-x), "sign-lost"), (t(x * Q(9, 5) + 32) if k else t(32), "partial-answer", ("Энэ нь Фаренгейтийн тоо." if k else "Энэ нь $C = 0$ үеийн Фаренгейтийн тоо.", "That is the Fahrenheit number." if k else "That is the Fahrenheit number for $C = 0$.")), (t((Q(k) - 32) * Q(5, 9)), "moved-without-sign", ("Баруун талын $C$-г шилжүүлээгүй байна.", "The $C$ on the right was not moved.")), (t(k - 32), "forgot-to-divide", ("$\\frac{4}{5}$-т хуваах үлджээ.", "It still has to be divided by $\\frac{4}{5}$."))],
             (f"$\\frac{{9}}{{5}}C + 32 = {r}$, $\\frac{{4}}{{5}}C = {k-32}$, $C = {x}$.",) * 2, ("$F$-ийн оронд юу бичиж болох вэ?", "What can you write in place of $F$?"), [f"Eq(Rational(9,5)*({x}) + 32, {x} + {k})"])


@E.kind("explain", 3, [("h = \\frac{2S}{a}", "S", 3, "a", 2, "h", 6), ("t = \\frac{s}{v}", "s", 6, "v", 2, "t", 3), ("m = \\rho V", "\\rho", 2, "V", 4, "m", 8)])
def _(f, p, k, q, n, r, v):
    div = "S" in f and "a" in f or "v" in f
    down = r == "h"  # a gets smaller, so h grows
    chg = (f"${q}$ нь ${n}$ дахин багасав", f"${q}$ becomes ${n}$ times smaller") if down else (f"${q}$ нь ${n}$ дахин ихсэв", f"${q}$ becomes ${n}$ times larger")
    o = lambda w: (f"${rat(w)}$ дахин", f"${rat(w)}$ times")
    alt = Q(k, n) if v == k * n else Q(k * n)
    return P(f"${f}$ томьёонд ${p}$ нь ${k}$ дахин ихсэж, {chg[0]}. ${r}$ хэд дахин ихсэх вэ?", f"In ${f}$, ${p}$ becomes ${k}$ times larger and {chg[1]}. How many times larger does ${r}$ become?", o(v),
             [(o(alt), "inverted", ("Хуваарь өөрчлөгдөхөд бутархай эсрэгээрээ өөрчлөгдөнө." if div else "Хоёр өөрчлөлт хоёулаа ихэсгэж байна.", "When the denominator changes, the fraction changes the opposite way." if div else "Both changes make it larger.")), (o(k + n), "wrong-operation"), (o(k), "partial-answer", ("Зөвхөн нэг өөрчлөлтийг тооцжээ.", "Only one of the changes was used.")), (o(n), "partial-answer", ("Зөвхөн нэг өөрчлөлтийг тооцжээ.", "Only one of the changes was used."))],
             (f"${k} \\cdot {n} = {v}$ дахин ихэснэ." if v == k * n else f"${k} \\div {n} = {v}$ дахин ихэснэ.", f"It becomes ${k} \\cdot {n} = {v}$ times larger." if v == k * n else f"It becomes ${k} \\div {n} = {v}$ times larger."), ("Энгийн тоо орлуулж туршаад үзээрэй.", "Try it with simple numbers."),
             [f"Eq({'2*(3*5)/(Rational(4)/2) / (2*Rational(5)/4)' if down else '(6*Rational(12))/(2*4) / (Rational(12)/4)' if v == 3 else '(2*5)*(4*3) / Rational(5*3)'}, {v})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Бодлогоос тэгшитгэл зохиох", "Writing the equation"),
          ("Нэг үл мэдэгдэгчийг $x$ гэж үзээд, бусдыг нь түүгээр илэрхийлнэ.", "Call one unknown $x$ and write everything else with it."),
          ("Тоо, дүрс, нас, мөнгөний бодлогод тэгшитгэл зохиож бодох.", "Write and solve equations about numbers, shapes, ages and money."),
          ("Бодсоны дараа асуултыг дахин уншина: $x$ асуусан уу, өөр зүйл асуусан уу?", "After solving, read the question again: does it ask for $x$ or for something else?"))


@G_.kind("modelling", 1, [(5, 1, 215, "mid"), (3, 2, 81, "max"), (4, 2, -52, "min")])
def _(n, d, s, which):
    f = Q(s - d * n * (n - 1) // 2, n)
    ns = [f + d * i for i in range(n)]
    assert f.q == 1
    kind = {(5, 1): ("Дараалсан таван бүхэл тооны", "five consecutive integers"), (3, 2): ("Дараалсан гурван сондгой тооны", "three consecutive odd numbers"), (4, 2): ("Дараалсан дөрвөн тэгш тооны", "four consecutive even numbers")}[(n, d)]
    w = {"mid": ("дундахыг", "middle one"), "max": ("хамгийн ихийг", "largest one"), "min": ("хамгийн багыг", "smallest one")}[which]
    a = {"mid": ns[n // 2], "max": ns[-1], "min": ns[0]}[which]
    oth = [v for v in (ns[0], ns[-1], ns[1]) if v != a]
    return P(f"{kind[0]} нийлбэр ${s}$. {w[0].capitalize()} нь олоорой.", f"The sum of {kind[1]} is ${s}$. Find the {w[1]}.", f"${a}$",
             [(f"${oth[0]}$", "partial-answer", ("Энэ нь тоонуудын нэг, гэхдээ асуусан нь биш.", "It is one of the numbers, but not the one asked for.")), (f"${oth[1]}$", "partial-answer", ("Энэ нь тоонуудын нэг, гэхдээ асуусан нь биш.", "It is one of the numbers, but not the one asked for.")), (f"${-a}$", "sign-lost"), (f"${a + 2*d}$", "one-step-off")],
             (f"${' + '.join('n' if i == 0 else f'(n + {d*i})' for i in range(n))} = {s}$, ${n}n + {d*n*(n-1)//2} = {s}$, $n = {f}$. Тоонууд: ${',\\ '.join(map(str, ns))}$.", f"${' + '.join('n' if i == 0 else f'(n + {d*i})' for i in range(n))} = {s}$, ${n}n + {d*n*(n-1)//2} = {s}$, $n = {f}$. The numbers are ${',\\ '.join(map(str, ns))}$."),
             ("Хамгийн багыг нь $n$ гээд бусдыг нь бичээрэй.", "Call the smallest $n$ and write the others."), [f"Eq({'+'.join(f'({v})' for v in ns)}, {s})", f"Eq({ns[1]} - ({ns[0]}), {d})", f"Eq(Mod({ns[0]}, 2), {1 if (n, d) == (3, 2) else 0 if d == 2 else ns[0] % 2})"])


@G_.kind("figure", 1, [((1, 12), (2, 0), (3, 0)), ((4, 0), (1, 30), (1, 0)), ((2, -30), (3, 0), (1, 0))])
def _(a, b, c):
    m, k = a[0] + b[0] + c[0], a[1] + b[1] + c[1]
    x = Q(180 - k, m)
    g = [p[0] * x + p[1] for p in (a, b, c)]
    mx = max(g)
    assert g.count(mx) == 1 and x.q == 1
    t = [math.tan(math.radians(float(v))) if v != 90 else None for v in g[:2]]
    w = 8
    if t[0] and t[1]:
        px = w * t[1] / (t[0] + t[1])
        py = px * t[0]
    elif t[0] is None:
        px, py = 0, w * t[1]
    else:
        px, py = w, w * t[0]
    L = lambda p: (f"({lin(*p)})°".replace(" ", "").replace("-", "−") if p[1] else f"{lin(*p)}°")
    fig = geo_fig({"A": (0, 0), "B": (w, 0), "C": (px, py)}, [seg("A", "B"), seg("B", "C"), seg("C", "A"), ang("A", "B", "C", L(a)), ang("B", "C", "A", L(b)), ang("C", "A", "B", L(c))], height=190)
    d = lambda v: f"${rat(v)}^\\circ$"
    return P("Гурвалжны өнцгүүдийг зурагт тэмдэглэжээ. Хамгийн их өнцгийг олоорой.", "The angles of the triangle are marked in the figure. Find the largest angle.", d(mx),
             [(d(x), "partial-answer", ("Энэ нь зөвхөн $x$-ийн утга.", "That is only the value of $x$.")), (d(sorted(g)[1]), "partial-answer", ("Гурван өнцгийг бүгдийг нь бодоод жишээрэй.", "Work out all three angles and compare.")), (d(min(g)), "partial-answer", ("Гурван өнцгийг бүгдийг нь бодоод жишээрэй.", "Work out all three angles and compare.")), (d(mx + 10), "arith")],
             (f"${lin(m, k)} = 180$, $x = {x}$. Өнцгүүд: ${',\\ '.join(f'{v}^\\circ' for v in g)}$.", f"${lin(m, k)} = 180$, $x = {x}$. The angles are ${',\\ '.join(f'{v}^\\circ' for v in g)}$."),
             ("Гурвалжны өнцгүүдийн нийлбэр хэд вэ?", "What do the angles of a triangle add up to?"), [f"Eq({'+'.join(f'({v})' for v in g)}, 180)", f"Eq(Max({','.join(map(str, g))}), {mx})"], fig=fig)


@G_.kind("modelling", 2, [(38, 10, 2), (45, 7, 3), (52, 24, 5)])
def _(m, c, k):
    # (m + x) = k (c + x); negative x means years ago
    x = Q(m - k * c, k - 1)
    assert x.q == 1
    past = x < 0
    y = abs(x)
    u = cnt("жил", "years")
    q = (f"Хэдэн жилийн өмнө эхийн нас хүүхдийнхээс ${k}$ дахин их байсан бэ?", f"How many years ago was the mother ${k}$ times as old as the child?") if past else (f"Хэдэн жилийн дараа эхийн нас хүүхдийнхээс ${k}$ дахин их болох вэ?", f"In how many years will the mother be ${k}$ times as old as the child?")
    s = "-" if past else "+"
    return P(f"Эх ${m}$ настай, хүүхэд нь ${c}$ настай. {q[0]}", f"A mother is ${m}$ and her child is ${c}$. {q[1]}", u(y),
             [(u(abs(Q(m, k) - c)), "distribute-first-term-only", ("Эхийн нас ч мөн өөрчлөгдөнө.", "The mother's age changes too.")), (u(c + s.count('+') * x - (y if past else 0)), "partial-answer", ("Энэ нь тэр үеийн хүүхдийн нас.", "That is the child's age at that time.")), (u(abs(m - k * c)) if k > 2 else u(m - c), "forgot-to-divide"), (u(y + 2), "arith")],
             (f"${m} {s} x = {k}({c} {s} x)$, $x = {y}$. Тэр үед эх ${m+x}$, хүүхэд ${c+x}$ настай.", f"${m} {s} x = {k}({c} {s} x)$, $x = {y}$. At that time they are ${m+x}$ and ${c+x}$ years old."), ("Тэр үеийн хоёр насыг $x$-ээр илэрхийлээрэй.", "Write both ages at that time using $x$."), [f"Eq({m} + ({x}), {k}*({c} + ({x})))"])


@G_.kind("figure", 2, [(30, 9000, 5000, 198000), (45, 12000, 7000, 440000), (36, 15000, 8000, 407000)])
def _(n, a, b, t):
    x = Q(t - b * n, a - b)
    assert x.q == 1 and 0 < x < n
    tb = lambda h1, h2, r1, r2: table([h1, h2], [[r1, f"${big(a)}$"], [r2, f"${big(b)}$"]])
    u = cnt("хүүхэд", "children")
    return P(f"Музейд ${n}$ хүн орж, нийт ${big(t)}$ төгрөг төлөв.{tb('Тасалбар', 'Үнэ (төгрөг)', 'Том хүн', 'Хүүхэд')}Тэдний хэд нь хүүхэд байсан бэ?", f"${n}$ people entered a museum and paid ${big(t)}$ tugriks in all.{tb('Ticket', 'Price (tugriks)', 'Adult', 'Child')}How many of them were children?", u(n - x),
             [(u(x), "partial-answer", ("Энэ нь том хүний тоо.", "That is the number of adults.")), (u(n - x + 1), "one-step-off"), (u(n - x - 1), "one-step-off"), (u(Q(n, 2)), "wrong-reason", ("Хоёр бүлэг тэнцүү гэж хэлээгүй.", "Nothing says the two groups are equal."))],
             (f"Хүүхэд $x$, том хүн ${n} - x$. ${big(b)}x + {big(a)}({n} - x) = {big(t)}$, ${big(a*n)} - {big(a-b)}x = {big(t)}$, $x = {n-x}$.", f"Let there be $x$ children and ${n} - x$ adults. ${big(b)}x + {big(a)}({n} - x) = {big(t)}$, ${big(a*n)} - {big(a-b)}x = {big(t)}$, $x = {n-x}$."),
             ("Хүүхдийг $x$ гэвэл том хүн хэд вэ?", "If there are $x$ children, how many adults are there?"), [f"Eq({b}*{n-x} + {a}*{x}, {t})"])


@G_.kind("figure", 3, [(6, 1, 0, 3, 10, 3), (8, 1, 0, 3, 9, 4), (6, 2, 2, 4, 12, 2)])
def _(b, m, c, n, q, ys):
    # club A: b + m x ; club B: c + n x, thousands
    x0 = Q(b - c, n - m)
    va, vb = b + m * q, c + n * q
    y0 = b + m * x0
    assert x0.q == 1 and y0 % ys == 0
    top = ys * 6 if ys * 6 >= c + n * 5 else ys * 7
    end = 6
    f = scatter([(int(x0), int(y0))], (0, end), (0, top), ("Цаг", "Hours"), ("Мянган төгрөг", "Thousand tugriks"), 1, ys, lines=[(m, b, "A"), (n, c, "B")])
    fig = tuple({**g, "plane": {**g["plane"], "lines": [{**l, "label": z} for l, z in zip(g["plane"]["lines"], L)]}} for g, L in zip(f, (("А", "Б"), ("A", "B"))))
    d = vb - va
    o = lambda who, v: (f"{'А' if who == 'A' else 'Б'}, ${v}$ мянган төгрөгөөр", f"{who}, by ${v}$ thousand tugriks")
    return P(f"График А ба Б заалны түрээсийн төлбөрийг харуулна. ${q}$ цаг түрээслэхэд аль нь хэдэн мянган төгрөгөөр хямд вэ?", f"The graph shows the cost of hiring hall A and hall B. For ${q}$ hours, which is cheaper, and by how many thousand tugriks?", o("A", d),
             [(o("B", d), "wrong-reason", ("Огтлолцлын дараа аль шулуун доогуур байна вэ?", "Which line is lower after they cross?")), (o("A", d + b - c), "missed-fixed"), (o("B", b - c), "wrong-reason", ("Энэ нь эхний төлбөрийн зөрүү.", "That is the difference at the start.")), (o("A", vb), "partial-answer", ("Энэ нь зөвхөн нэг заалны төлбөр.", "That is the cost of only one hall."))],
             (f"А: ${back(m, b)}$, Б: ${lin(n, c)}$. $x = {q}$ үед ${va}$ ба ${vb}$. Зөрүү нь ${d}$.", f"A costs ${back(m, b)}$ and B costs ${lin(n, c)}$. For $x = {q}$ that is ${va}$ and ${vb}$. The difference is ${d}$."),
             ("Шулуун бүр $0$ цагт хэдээс эхэлж, цагт хэдээр өсөж байна вэ?", "Where does each line start, and how much does it rise per hour?"), [f"Eq({b} + {m}*{x0}, {c} + {n}*{x0})", f"Eq(({c} + {n}*{q}) - ({b} + {m}*{q}), {d})"], fig=fig)


@G_.kind("modelling", 2, [(2, 3, 5000), (4, 3, 15000), (2, 5, 12000)])
def _(p, q, r):
    k = 1 - Q(1, p) - Q(1, q)
    x = r / k
    half = {2: ("тал", "half"), 3: ("гуравны нэг", "a third"), 4: ("дөрөвний нэг", "a quarter"), 5: ("тавны нэг", "a fifth")}
    hm = {2: "талыг", 3: "гуравны нэгийг", 4: "дөрөвний нэгийг", 5: "тавны нэгийг"}
    return P(f"Марал мөнгөнийхөө {hm[p]} номонд, анх байсан мөнгөний {hm[q]} хоолонд зарцуулаад ${big(r)}$ төгрөг үлдээв. Анх хэдэн төгрөгтэй байсан бэ?", f"Maral spent {half[p][1]} of her money on a book and {half[q][1]} of what she had at first on food, and ${big(r)}$ tugriks were left. How much did she have at first?", TG(x),
             [(TG(x - r), "partial-answer", ("Энэ нь зарцуулсан мөнгө.", "That is the money she spent.")), (TG(r * (p + q)), "wrong-operation", ("Хуваариудыг шууд нэмж болохгүй.", "The denominators cannot simply be added.")), (TG(r * p * q), "forgot-to-divide"), (TG(r * q), "partial-answer", ("Энэ нь номонд зарцуулсан мөнгө.", "That is the money spent on the book.") if r * q == x / p else ("Зөвхөн нэг зарлагыг тооцжээ.", "Only one of the purchases was used.")), (TG(r * p), "partial-answer", ("Зөвхөн нэг зарлагыг тооцжээ.", "Only one of the purchases was used."))],
             (f"${F('x', p)} + {F('x', q)} + {big(r)} = x$. {W(p*q, 'ins')} үржүүлнэ: ${p+q}x + {big(r*p*q)} = {p*q}x$, $x = {big(x)}$.", f"${F('x', p)} + {F('x', q)} + {big(r)} = x$. Multiply by ${p*q}$: ${p+q}x + {big(r*p*q)} = {p*q}x$, $x = {big(x)}$."), ("Зарцуулсан хоёр хэсэг ба үлдсэн нь нийлээд хэд болох вэ?", "What do the two parts and the rest add up to?"), [f"Eq({S(x)}/{p} + {S(x)}/{q} + {r}, {S(x)})"])


@G_.kind("reverse", 3, [(0,), (1,), (2,)])
def _(i):
    mn, en, e, a, ae, ws, cks = [
        ("Бассейны карттай хүн $20\\,000$ төгрөг төлж карт аваад, орох бүрдээ $3000$ төгрөг төлнө. Картгүй хүн орох бүрдээ $8000$ төгрөг төлнө.", "With a card, which costs $20\\,000$ tugriks, each swim costs $3000$ tugriks. Without a card each swim costs $8000$ tugriks.", "20\\,000 + 3000x = 8000x",
         "төлбөр тэнцэх хүртэл бассейнд орох удаагийн тоо", "the number of swims after which the costs are equal", [("нэг удаа ороход төлөх мөнгө", "the price of one swim"), ("картын үнэ", "the price of the card"), ("картаар хэмнэх нийт мөнгө", "the total money saved with the card")], ["Eq(20000 + 3000*4, 8000*4)"]),
        ("Хоёр савны нэгэнд $90$ л ус байгаа, минутад $4$ л-ээр багасна. Нөгөөд нь $20$ л ус байгаа, минутад $6$ л-ээр нэмэгдэнэ.", "One tank holds $90$ L and loses $4$ L a minute. The other holds $20$ L and gains $6$ L a minute.", "90 - 4x = 20 + 6x",
         "хоёр савны ус тэнцэх хүртэлх минутын тоо", "the number of minutes until both tanks hold the same amount", [("тэнцэх үеийн усны литр", "the litres of water when they are equal"), ("эхний сав хоосрох минутын тоо", "the minutes until the first tank is empty"), ("нэг минутад нэмэгдэх литр", "the litres added in one minute")], ["Eq(90 - 4*7, 20 + 6*7)"]),
        ("Хонины тоо ямааны тооноос $2$ дахин их. $15$ хонь зарж, $10$ ямаа авбал тоо нь тэнцэнэ.", "There are $2$ times as many sheep as goats. If $15$ sheep are sold and $10$ goats are bought, the numbers become equal.", "2x - 15 = x + 10",
         "анх байсан ямааны тоо", "the number of goats at first", [("анх байсан хонины тоо", "the number of sheep at first"), ("одоо байгаа ямааны тоо", "the number of goats now"), ("зарсан хонины тоо", "the number of sheep sold")], ["Eq(2*25 - 15, 25 + 10)"])][i]
    return P(f"{mn} Энэ бодлогод ${e}$ тэгшитгэл зохиов. $x$ юуг илэрхийлж байна вэ?", f"{en} The equation ${e}$ was written for this story. What does $x$ stand for?", (a, ae),
             [(w, "partial-answer", ("$x$-ийн өмнөх тоонууд юу болохыг хараарай.", "Look at what the numbers in front of $x$ mean.")) for w in ws],
             (f"Тэгшитгэлийн гишүүн бүрийг бодлоготой нь тулгана. $x$ бол {a}.", f"Match each term with the story. $x$ is {ae}."), ("$x$ ямар тоогоор үржигдэж байна вэ? Тэр тоо юуг илэрхийлж байна вэ?", "What number multiplies $x$, and what does that number mean?"), cks)


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Хөдөлгөөн ба холимог", "Motion and mixtures"),
         ("Хурдыг хугацаагаар, хувийг хэмжээгээр үржүүлнэ. Дараа нь тэнцэтгэл зохионо.", "Multiply speed by time, or percent by amount. Then write the equation."),
         ("Хөдөлгөөн, ажил, холимгийн бодлогыг нэг тэгшитгэлээр бодох.", "Solve motion, work and mixture problems with one equation."),
         ("Уулзах бол замууд нийлээд хоорондын зайтай, гүйцэх бол замууд хоорондоо тэнцүү.", "When they meet, the distances add to the gap. When one catches the other, the distances are equal."))


@G.kind("figure", 1, [(260, 60, 70), (315, 50, 90), (24, 4, 12)])
def _(d, v, w):
    t = Q(d, v + w)
    return P("Хоёр аялагч замын хоёр үзүүрээс нэгэн зэрэг бие бие рүүгээ хөдлөв. Хэдэн цагийн дараа уулзах вэ?", "Two travellers start at the same time from the two ends of the road and move toward each other. After how many hours do they meet?", HR(t),
             [(HR(Q(d, abs(w - v))), "rates-subtracted"), (HR(Q(d, w)), "one-traveller"), (HR(Q(d, v)), "one-traveller"), (HR(t * 2), "arith")],
             (f"${v}t + {w}t = {d}$, ${v+w}t = {d}$, $t = {dr(t)}$.",) * 2, ("Тэд нийлээд цагт хэдэн километр ойртох вэ?", "How many kilometres closer do they get each hour?"), [f"Eq({v}*{S(t)} + {w}*{S(t)}, {d})"], fig=road(d, v, w))


@G.kind("modelling", 2, [(15, 60, 2, "h"), (5, 20, 3, "h"), (60, 90, 1, "h")])
def _(v, w, h, _u):
    t = Q(v * h, w - v)
    d = w * t
    nm = {15: (("Дугуйчин", "A cyclist"), ("машин", "a car")), 5: (("Явган аялагч", "A hiker"), ("дугуйчин", "a cyclist")), 60: (("Ачааны машин", "A truck"), ("суудлын машин", "a car"))}[v]
    return P(f"{nm[0][0]} цагт ${v}$ км хурдтай хөдлөв. ${h}$ цагийн дараа тэр газраас {nm[1][0]} араас нь цагт ${w}$ км хурдтай гарав. Гүйцэх хүртлээ {nm[1][0]} хэдэн километр явах вэ?", f"{nm[0][1]} leaves at ${v}$ km/h. ${h}$ hour{"s" if h > 1 else ""} later {nm[1][1]} leaves the same place and follows at ${w}$ km/h. How many kilometres does the second one travel to catch up?", KM(d),
             [(KM(t), "partial-answer", ("Энэ нь цаг, зай биш.", "That is the time in hours, not the distance.")), (KM(v * h), "partial-answer", ("Энэ нь хөдлөх үеийн хоорондын зай.", "That is the gap when the second one starts.")), (KM(w * Q(v * h, w + v)), "rates-added"), (KM(d + v), "arith")],
             (f"${w}t = {v}(t + {h})$, ${w-v}t = {v*h}$, хугацаа нь ${rat(t)}$ ц. ${w} \\cdot {rat(t)} = {rat(d)}$ км.", f"${w}t = {v}(t + {h})$, ${w-v}t = {v*h}$, so it takes ${rat(t)}$ h. ${w} \\cdot {rat(t)} = {rat(d)}$ km."), ("Гүйцэх үед хоёрынх нь явсан зам ямар байх вэ?", "What is true of the two distances when one catches the other?"), [f"Eq({w}*{S(t)}, {v}*({S(t)} + {h}))", f"Eq({w}*{S(t)}, {d})"])


@G.kind("figure", 3, [(40, 2, 60, 4, 20), (30, 3, 60, 5, 30), (15, 2, 20, 6, 10)])
def _(v, h, w, e, ys):
    t = Q(w * h, w - v)
    d = v * t
    A_, B_ = [(0, 0), (e, v * e)], [(h, 0), (e, w * (e - h))]
    top = (v * e // ys + 1) * ys
    mk = lambda xl, yl, a, b: plane(x=(0, e + 1), y=(0, top), data=True, xStep=1, yStep=ys, xLabel=xl, yLabel=yl, paths=[A_, B_], points=[(e, v * e, a), (e, w * (e - h), b)])
    return P("График А ба Б хоёрын явсан замыг харуулна. Хоёулаа хурдаа өөрчлөхгүй. Б хэдэн километр яваад А-г гүйцэх вэ?", "The graph shows the distances covered by A and B. Neither changes speed. How many kilometres has B gone when it catches A?", KM(d),
             [(KM(t), "partial-answer", ("Энэ нь А хөдөлснөөс хойших цаг.", "That is the time in hours since A started.")), (KM(v * e), "partial-answer", ("Энэ үед Б хараахан гүйцээгүй байна.", "B has not caught up yet at that moment.")), (KM(d - v), "one-step-off"), (KM(d + w), "one-step-off")],
             (f"А цагт ${v}$ км, Б цагт ${w}$ км явна, Б ${h}$ цагийн дараа хөдөлсөн. ${v}t = {w}(t - {h})$, $t = {t}$, зам нь ${v} \\cdot {t} = {d}$ км.", f"A goes ${v}$ km an hour and B ${w}$ km an hour, and B starts ${h}$ hours later. ${v}t = {w}(t - {h})$, $t = {t}$, and the distance is ${v} \\cdot {t} = {d}$ km."),
             ("Хурд бүрийг графикаас уншаарай.", "Read each speed from the graph."), [f"Eq({v}*{t}, {w}*({t} - {h}))", f"Eq({v}*{t}, {d})"], fig=(mk("Цаг", "Км", "А", "Б"), mk("Hours", "Km", "A", "B")))


@G.kind("modelling", 2, [(60, 40, 5), (12, 6, 3), (90, 60, 4)])
def _(v, w, T):
    d = Q(T * v * w, v + w)
    dd = lambda q: (f"${dec(q)}$ км", f"${dec(q)}$ km")
    return P(f"Очихдоо цагт ${v}$ км, буцахдаа цагт ${w}$ км хурдтай явж, нийт ${T}$ цаг зарцуулав. Нэг талын зам хэдэн километр вэ?", f"A traveller goes there at ${v}$ km/h and comes back on the same road at ${w}$ km/h. The two trips take ${T}$ hours in all. How long is the road one way?", dd(d),
             [(dd(Q(v + w, 2) * T / 2), "averaged-percents", ("Хоёр хурдны дунджийг авч болохгүй: удаан явсан нь илүү цаг зарцуулна.", "The speeds cannot be averaged: the slower trip takes longer.")), (dd(2 * d), "half-forgotten", ("Энэ нь нийт зам.", "That is the whole way there and back.")), (dd(v * T), "one-traveller", ("Бүх хугацаанд нэг хурдтай явсан гэж үзжээ.", "One speed was used for the whole time.")), (dd(w * T), "one-traveller")],
             (f"${F('d', v)} + {F('d', w)} = {T}$. {W(math.lcm(v, w), 'ins')} үржүүлнэ: ${lin(math.lcm(v,w)//v + math.lcm(v,w)//w, 0, 'd')} = {T*math.lcm(v,w)}$, $d = {rat(d)}$.", f"${F('d', v)} + {F('d', w)} = {T}$. Multiply by ${math.lcm(v, w)}$: ${lin(math.lcm(v,w)//v + math.lcm(v,w)//w, 0, 'd')} = {T*math.lcm(v,w)}$, $d = {rat(d)}$."),
             ("Нэг талын замыг $d$ гээд хоёр хугацааг бичээрэй.", "Call the road $d$ and write both times."), [f"Eq({S(d)}/{v} + {S(d)}/{w}, {T})"])


@G.kind("modelling", 2, [(6, 3), (12, 4), (10, 15)])
def _(a, b):
    t = Q(a * b, a + b)
    return P(f"Хашааг Дорж ганцаараа ${a}$ цагт, Сүхээ ганцаараа ${b}$ цагт будна. Хамт будвал хэдэн цагт дуусгах вэ?", f"Dorj can paint a fence alone in ${a}$ hours and Sukhee alone in ${b}$ hours. How many hours does it take them together?", HR(t),
             [(HR(a + b), "wrong-operation", ("Хамт хийвэл хурдан дуусна.", "Working together must be faster.")), (HR(Q(a + b, 2)), "averaged-percents", ("Дундаж нь аль нэгнийх нь ганцаараа хийх хугацаанаас их байна.", "The average is longer than one of them needs alone.")), (HR(abs(a - b)), "wrong-operation"), (HR(t + 1), "arith")],
             (f"Нэг цагт хашааны ${F(1, a)}$ ба ${F(1, b)}$ хэсгийг будна. ${F('t', a)} + {F('t', b)} = 1$, $t = {rat(t)}$.", f"In one hour they paint ${F(1, a)}$ and ${F(1, b)}$ of the fence. ${F('t', a)} + {F('t', b)} = 1$, so $t = {rat(t)}$."), ("Хүн бүр нэг цагт хашааны хэдэн хэсгийг будах вэ?", "What part of the fence does each paint in one hour?"), [f"Eq({S(t)}/{a} + {S(t)}/{b}, 1)"])


@G.kind("figure", 3, [(20, 60, 30, 12), (10, 40, 25, 8), (15, 60, 45, 9)])
def _(p, q, r, n):
    x = Q(n * (q - r), q - p)
    y = n - x
    t = lambda a, b, c, d: table([a, "$1$", "$2$", c], [[b, f"${p}\\%$", f"${q}\\%$", f"${r}\\%$"], [d, "$x$", "?", f"${n}$"]])
    return P(f"Хоёр ундааг хольж шинэ ундаа хийнэ.{t('Ундаа', 'Шүүсний хувь', 'Холимог', 'Литр')}$x$-ийг олоорой.", f"Two drinks are mixed to make a new one.{t('Drink', 'Percent juice', 'Mixture', 'Litres')}Find $x$.", xe(x),
             [(xe(y), "partial-answer", ("Энэ нь хоёр дахь ундааны хэмжээ.", "That is the amount of the second drink.")), (xe(Q(n, 2)), "averaged-percents", ("Тэнцүү хольвол хувь нь яг дундаж болно.", "Equal amounts would give exactly the average percent.")), (xe(Q(n * r, 100)), "partial-answer", ("Энэ нь холимог дахь цэвэр шүүс.", "That is the pure juice in the mixture.")), (xe(x + 1), "arith"), (xe(x - 1), "arith")],
             (f"${dec(Q(p,100))}x + {dec(Q(q,100))}({n} - x) = {dec(Q(r,100))} \\cdot {n}$, ${dec(Q(q*n,100))} - {dec(Q(q-p,100))}x = {dec(Q(r*n,100))}$, $x = {x}$.",) * 2, (f"Хоёр дахь ундаа ${n} - x$ литр. Цэвэр шүүсийг тооцоорой.", f"There are ${n} - x$ litres of the second drink. Count the pure juice."), [f"Eq({p}*{x} + {q}*({n} - {x}), {r}*{n})"])


@G.kind("modelling", 3, [(5, 12, 4, 0), (10, 20, 50, 100), (15, 20, 12, 0)])
def _(n, p, r, add):
    x = Q(n * (p - r), r - add)
    assert x > 0
    wh = ("цэвэр ус", "pure water") if add == 0 else ("цэвэр шүүс", "pure juice")
    ob = ("давсны уусмал", "salt solution") if add == 0 else ("шүүстэй ундаа", "juice drink")
    s = lambda v: LT(v)
    lhs = f"{dec(Q(p*n,100))}" + ("" if add == 0 else " + x")
    return P(f"${n}$ л ${p}\\%$-ийн {ob[0]} байна. Үүнийг ${r}\\%$-ийнх болгохын тулд хэдэн литр {wh[0]} нэмэх вэ?", f"There are ${n}$ L of a ${p}\\%$ {ob[1]}. How many litres of {wh[1]} must be added to make it ${r}\\%$?", s(x),
             [(s(n + x), "partial-answer", ("Энэ нь холимгийн нийт хэмжээ.", "That is the total amount of the mixture.")), (s(Q(n * p, r)) if add == 0 and Q(n * p, r) != n + x else s(Q(n * (r - p), 100) if add else Q(n, 2)), "distribute-first-term-only", ("Нэмсний дараа нийт хэмжээ өөрчлөгдөнө.", "The total amount changes when something is added.")), (s(abs(p - r)), "wrong-operation"), (s(x + 1), "arith")],
             (f"${lhs} = {dec(Q(r,100))}({n} + x)$, $x = {rat(x)}$.",) * 2, ("Нэмэхийн өмнө ба дараа цэвэр бодис хэдэн литр байх вэ?", "How many litres of the pure substance are there before and after?"), [f"Eq({p}*{n} + {add}*{S(x)}, {r}*({n} + {S(x)}))"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтын алдааг олж, зөв хариуг бичнэ.", "Find the mistake in the working and write the right answer."),
         ("Хоёр талдаа хувьсагчтай тэгшитгэл, томьёо, бодлогын түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with equations, formulas and stories."),
         ("Мөр бүрд хоёр талд ижил үйлдэл хийсэн эсэхийг шалгана.", "Check that each line does the same to both sides."))


@H.kind("find-the-mistake", 1, [(5, 3, 2, 18), (8, -7, 3, 13), (6, 5, 4, -9)])
def _(a, b, c, d):
    x, w = Q(d - b, a - c), Q(d - b, a + c)
    return P(f"Билгүүн ${lin(a, b)} = {lin(c, d)}$ тэгшитгэлээс ${a+c}x = {d-b}$ гэж бичив. Алдааг засаад шийдийг олоорой.", f"From ${lin(a, b)} = {lin(c, d)}$ Bilguun wrote ${a+c}x = {d-b}$. Correct the mistake and find the solution.", xe(x), [(xe(w), "moved-without-sign"), *[q for q in both(a, b, c, d) if q[0] != xe(w)]],
             (f"${c}x$ нөгөө талд шилжихдээ хасагдана: ${a}x - {c}x = {a-c}x$. ${a-c}x = {d-b}$, $x = {rat(x)}$.", f"${c}x$ is subtracted when it moves: ${a}x - {c}x = {a-c}x$. ${a-c}x = {d-b}$, so $x = {rat(x)}$."), (f"${c}x$ хаашаа, ямар тэмдэгтэй шилжсэн бэ?", f"What sign should ${c}x$ have after moving?"), [eq(a, b, c, d, x)])


@H.kind("find-the-mistake", 2, [(3, 2, 6, 7), (2, 5, 8, -2), (4, 1, 6, 3)])
def _(p, n, q, d):
    # x/p + n = x/q + d  -> lone integers forgotten
    L = math.lcm(p, q)
    u, v = L // p, L // q
    x, w = Q(L * (d - n), u - v), Q(d - n, u - v)
    e = f"{F('x', p)} + {n} = {F('x', q)} {sg(d)}"
    return P(f"Анужин ${e}$ тэгшитгэлийг {W(L, 'ins')} үржүүлж ${lin(u, n)} = {lin(v, d)}$ гэж бичээд $x = {rat(w)}$ гаргав. Зөв шийдийг олоорой.", f"Anujin multiplied ${e}$ by ${L}$, wrote ${lin(u, n)} = {lin(v, d)}$ and got $x = {rat(w)}$. Find the right solution.", xe(x),
             [(xe(w), "multiplied-one-term"), (xe(-x), "sign-lost"), (xe(Q(L * d - n, u - v)), "multiplied-one-term"), (xe(Q(L * (d + n), u - v)), "moved-without-sign")],
             (f"${n}$ ба ${d}$ үржигдээгүй. Зөв нь ${lin(u, n*L)} = {lin(v, d*L)}$, $x = {rat(x)}$.", f"${n}$ and ${d}$ were not multiplied. It should be ${lin(u, n*L)} = {lin(v, d*L)}$, so $x = {rat(x)}$."), ("Бүхэл тоонууд юу болсон бэ?", "What happened to the whole numbers?"), [f"Eq({S(x)}/{p} + {n}, {S(x)}/{q} + ({d}))", f"Ne({S(w)}/{p} + {n}, {S(w)}/{q} + ({d}))"])


@H.kind("find-the-mistake", 1, [(9, 2, 4, 3), (5, 3, 1, -2), (12, 5, 2, 4)])
def _(c, k, b, m):
    # c - k(x - b) = m x
    x, w = Q(c + k * b, m + k), Q(c - k * b, m + k)
    e = f"{c} - {k}(x - {b}) = {lin(m, 0)}"
    return P(f"Сүхээ ${e}$ тэгшитгэлийн хаалтыг нээж ${c} - {k}x - {k*b} = {lin(m, 0)}$ гэж бичив. Алдааг засаад шийдийг олоорой.", f"Sukhee opened the bracket in ${e}$ and wrote ${c} - {k}x - {k*b} = {lin(m, 0)}$. Correct the mistake and find the solution.", xe(x),
             [(xe(w), "distribute-sign"), (xe(-x), "sign-lost"), (xe(Q(c + b, m + k)), "distribute-first-term-only"), (xe(Q(c + k * b, m - k)) if m != k else xe(c), "moved-without-sign")],
             (f"$-{k} \\cdot (-{b}) = {k*b}$ тул ${c} - {k}x + {k*b} = {lin(m, 0)}$, ${c+k*b} = {m+k}x$, $x = {rat(x)}$.", f"$-{k} \\cdot (-{b}) = {k*b}$, so ${c} - {k}x + {k*b} = {lin(m, 0)}$, ${c+k*b} = {m+k}x$ and $x = {rat(x)}$."), ("Сөрөг тоог сөрөг тоогоор үржүүлбэл ямар тэмдэгтэй вэ?", "What sign does a negative times a negative have?"), [f"Eq({c} - {k}*({S(x)} - {b}), {m}*{S(x)})"])


@H.kind("find-the-mistake", 2, [(3, 4), (5, -2), (2, 7)])
def _(a, b):
    e = f"{a}({lin(1, b)}) - {abs(a*b)}" if b > 0 else f"{a}({lin(1, b)}) + {abs(a*b)}"
    return P(f"Марал ${e} = {a}x$ тэгшитгэлийг бодоод $0 = 0$ гэж гаргаад «шийд нь $x = 0$» гэв. Маралын дүгнэлтийг засаарай.", f"Maral solved ${e} = {a}x$, reached $0 = 0$ and said “the solution is $x = 0$”. Correct her conclusion.", ("дурын тоо шийд болно", "every number is a solution"),
             [(("шийдгүй", "there is no solution"), "contradiction-missed", ("$0 = 0$ бол үнэн тэнцэтгэл.", "$0 = 0$ is a true statement.")), (("зөвхөн $1$ шийд болно", "only $1$ is a solution"), "arith", ("Өөр тоогоор ч шалгаад үзээрэй.", "Try some other numbers too.")), (("дүгнэлт зөв", "the conclusion is right"), "identity-missed", ("$x = 1$ үед ч тэнцэтгэл үнэн байна.", "The equation is also true for $x = 1$."))],
             (f"Зүүн талыг хялбарчлахад ${a}x$ гарна, хоёр тал ижил. Гарсан тэнцэтгэл үргэлж үнэн тул $x$ ямар ч тоо байж болно.", f"The left side simplifies to ${a}x$, so both sides are the same. The statement that is left is always true, so $x$ can be any number."), ("$x = 1$ утгыг анхны тэгшитгэлд орлуулаарай.", "Put $x = 1$ into the original equation."), [f"Eq(expand({a}*(x + ({b})) - ({a*b}) - {a}*x), 0)"])


@H.kind("find-the-mistake", 2, [(7, 4), (-2, 5), (9, 3)])
def _(a, b):
    return P(f"Тэмүүлэн ${a}x = {b}x$ тэгшитгэлийн хоёр талыг $x$-д хуваагаад ${a} = {b}$ гэж гаргаж, шийдгүй гэж хэлэв. Зөв шийдийг бичээрэй.", f"Temuulen divided both sides of ${a}x = {b}x$ by $x$, got ${a} = {b}$ and said there is no solution. Write the right solution.", xe(0),
             [(xe(1), "arith", ("$x = 1$ утгыг орлуулж шалгаарай.", "Substitute $x = 1$ to check.")), (xe(Q(a, b)), "wrong-operation"), (xe(a - b), "wrong-operation"), (("дурын тоо", "any number"), "identity-missed")],
             (f"${a}x {sg(-b)}x = 0$, ${a-b}x = 0$, $x = 0$. $x$ нь тэг байж болох тул түүнд хувааж болохгүй.", f"${a}x {sg(-b)}x = 0$, ${a-b}x = 0$, so $x = 0$. $x$ may be zero, so we must not divide by it."), ("$x$ ямар үед хоёр талыг $x$-д хувааж болохгүй вэ?", "For which $x$ is dividing by $x$ not allowed?"), [f"Eq({a}*0, {b}*0)", f"Ne({a}, {b})"])


@H.kind("find-the-mistake", 2, [("P = 2a + 2b", "a", "P - b", F("P - 2b", "2"), ["P - 2b", F("P + 2b", "2")], "Eq(expand(2*((P - 2*b)/2) + 2*b), P)", "P", "2"), ("v = u + at", "a", F("v", "t") + " - u", F("v - u", "t"), ["v - u - t", F("v + u", "t")], "Eq(expand(u + (v - u)/t*t), v)", "u", "t"), ("y = 3x + 6", "x", F("y", "3") + " - 6", F("y - 6", "3"), ["y - 18", F("y + 6", "3")], "Eq(expand(3*((y - 6)/3) + 6), y)", "6", "3")])
def _(f, x, bad, good, ws, ck, term, by):
    return P(f"Номин ${f}$ томьёоноос ${x} = {bad}$ гэж гаргав. Зөв томьёог бичээрэй.", f"From ${f}$ Nomin got ${x} = {bad}$. Write the right formula.", f"${x} = {good}$",
             [(f"${x} = {bad}$", "divided-one-term"), (f"${x} = {ws[0]}$", "forgot-to-divide", ("$2$-т хуваах үлджээ.", "It still has to be divided by $2$.")) if term == "P" else (f"${x} = {ws[0]}$", "wrong-operation"), (f"${x} = {ws[1]}$", "wrong-inverse")],
             (f"${term}$ гишүүнийг мөн {W(int(by), 'dat') if by.isdigit() else f'${by}$-д'} хуваах ёстой: ${x} = {good}$.", f"The term ${term}$ has to be divided by ${by}$ as well: ${x} = {good}$."), ("Хуваахад гишүүн бүр хуваагдсан уу?", "Was every term divided?"), [ck])


@H.kind("find-the-mistake", 2, [(2, 10, 6, 50), (9, 20, 3, 60), (4, 15, 6, 40)])
def _(a, p, b, q):
    r = Q(a * p + b * q, a + b)
    w = Q(p + q, 2)
    assert r != w and r.q == 1
    return P(f"${a}$ л ${p}\\%$-ийн уусмалыг ${b}$ л ${q}\\%$-ийн уусмалтай холив. Билгүүн холимгийг ${dr(w)}\\%$-ийн уусмал гэв. Зөв хувийг олоорой.", f"${a}$ L of a ${p}\\%$ solution is mixed with ${b}$ L of a ${q}\\%$ solution. Bilguun says the mixture is a ${dr(w)}\\%$ solution. Find the right percent.", PC(r),
             [(PC(w), "averaged-percents"), (PC(p + q), "wrong-operation"), (PC(Q(a * q + b * p, a + b)), "wrong-reason", ("Хоёр уусмалын хэмжээг сольжээ.", "The amounts of the two solutions are swapped.")), (PC(r + 5), "arith")],
             (f"Цэвэр бодис: ${dec(Q(p,100))} \\cdot {a} + {dec(Q(q,100))} \\cdot {b} = {dec(Q(a*p+b*q,100))}$ л. ${dec(Q(a*p+b*q,100))} \\div {a+b} = {dec(r/100)}$, өөрөөр хэлбэл ${r}\\%$.", f"Pure substance: ${dec(Q(p,100))} \\cdot {a} + {dec(Q(q,100))} \\cdot {b} = {dec(Q(a*p+b*q,100))}$ L. ${dec(Q(a*p+b*q,100))} \\div {a+b} = {dec(r/100)}$, that is ${r}\\%$."), ("Аль уусмал нь илүү их вэ? Хариу аль хувьд ойр байх вэ?", "Which solution is there more of? Which percent should the answer be nearer to?"), [f"Eq({a}*{p} + {b}*{q}, {r}*({a} + {b}))"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхамтай, арга олж бодох бодлого.", "Stretch problems that need a plan and several steps."),
         ("Тэгшитгэл, томьёоны бүх аргыг хамтад нь ашиглах.", "Use everything about equations and formulas together."),
         ("Юуг нэг үсгээр тэмдэглэвэл бусад нь амархан бичигдэхийг эхлээд бодно.", "Think first which quantity to name so that the rest is easy to write."))


@X.kind("multi-step", 5, [(320, 70, 90, 80), (240, 50, 70, 30), (200, 45, 55, 30)])
def _(d, v, w, g):
    s, t = Q(d - g, v + w), Q(d + g, v + w)
    j = lambda a, b: (f"${rat(a) if a.q == 3 else dec(a)}$ ба ${rat(b) if b.q == 3 else dec(b)}$ цаг", f"${rat(a) if a.q == 3 else dec(a)}$ and ${rat(b) if b.q == 3 else dec(b)}$ hours")
    m = Q(d, v + w)
    return P(f"Хоорондоо ${d}$ км зайтай хоёр хотоос хоёр машин зэрэг бие бие рүүгээ цагт ${v}$ ба ${w}$ км хурдтай хөдлөөд, уулзсаны дараа ч зогсолгүй явав. Хэдэн цагийн дараа тэдний хоорондын зай ${g}$ км байх вэ? Хоёр хариуг хоёуланг нь бичээрэй.", f"Two cars leave two cities ${d}$ km apart at the same time and drive toward each other at ${v}$ and ${w}$ km/h. They do not stop when they meet. After how many hours are they ${g}$ km apart? Give both answers.", j(s, t),
             [(j(s, m), "partial-answer", ("Хоёр дахь нь уулзах мөч.", "The second one is the moment they meet.")), (j(m, t), "partial-answer", ("Эхнийх нь уулзах мөч.", "The first one is the moment they meet.")), (j(s, 2 * s), "wrong-reason", (f"Хоёр дахь удаад тэд нийлээд ${d} + {g}$ км явсан байна.", f"The second time they have driven ${d} + {g}$ km together."))],
             (f"Уулзахын өмнө: ${v+w}t = {d} - {g}$, $t = {dr(s)}$. Уулзсаны дараа: ${v+w}t = {d} + {g}$, $t = {dr(t)}$.", f"Before they meet: ${v+w}t = {d} - {g}$, $t = {dr(s)}$. After they meet: ${v+w}t = {d} + {g}$, $t = {dr(t)}$."), ("Энэ зай уулзахын өмнө ч, дараа нь ч үүснэ.", "It happens once before they meet and once after."), [f"Eq({d} - {v+w}*{S(s)}, {g})", f"Eq({v+w}*{S(t)} - {d}, {g})"])


@X.kind("multi-step", 5, [("ax = bx + c", "x", F("c", "a - b"), [F("c", "a + b"), F("bx + c", "a"), F("c - b", "a")], "Eq(simplify(a*(c/(a - b)) - b*(c/(a - b)) - c), 0)", "ax - bx = c,\\ x(a - b) = c", "a \\ne b"), ("S = 2ab + 2ac", "a", F("S", "2b + 2c"), [F("S", "4bc"), F("S - 2ac", "2b"), "S - 2b - 2c"], "Eq(simplify(2*b*(s/(2*b + 2*c)) + 2*c*(s/(2*b + 2*c)) - s), 0)", "S = a(2b + 2c)", "b + c \\ne 0"), ("m = nx - x", "x", F("m", "n - 1"), [F("m", "n + 1"), F("m + x", "n"), F("m", "n") + " - 1"], "Eq(simplify(n*(m/(n - 1)) - m/(n - 1) - m), 0)", "m = x(n - 1)", "n \\ne 1")])
def _(f, x, a, ws, ck, mid, cond):
    return P(f"${f}$ томьёоноос ${x}$ үсгийг олох томьёо гаргаарай (${cond}$). Баруун талд ${x}$ үлдэх ёсгүй.", f"Solve ${f}$ for ${x}$ (${cond}$). There must be no ${x}$ on the right side.", f"${x} = {a}$",
             [(f"${x} = {ws[0]}$", "wrong-operation"), (f"${x} = {ws[1]}$", "partial-answer", (f"Баруун талд ${x}$ үлдсэн эсвэл буруу хуваасан байна.", f"There is still ${x}$ on the right, or the division is wrong.")), (f"${x} = {ws[2]}$", "wrong-inverse")],
             (f"${x}$-тэй гишүүдээс ${x}$ үсгийг хаалтын гадна гаргана: ${mid}$, ${x} = {a}$.", f"Take ${x}$ out of the terms that contain it: ${mid}$, so ${x} = {a}$."), (f"${x}$-тэй бүх гишүүнийг нэг талд цуглуулаад, ${x}$ үсгийг хаалтын гадна гаргаарай.", f"Collect the terms with ${x}$ and take ${x}$ out of them."), [ck])


@X.kind("reverse", 5, [(12, 2, 12), (10, 3, 8), (9, 5, 6)])
def _(n, m, k):
    divs = [e for e in range(1, n + 1) if n % e == 0]
    assert 2 * len(divs) == k
    return P(f"$kx = {lin(m, n)}$ тэгшитгэлийн шийд бүхэл тоо байх бүхэл тоо $k$ нийт хэдэн ширхэг байх вэ?", f"For how many integers $k$ is the solution of $kx = {lin(m, n)}$ an integer?", f"${k}$",
             [(f"${len(divs)}$", "sign-lost", ("Сөрөг хуваагчдыг тоолоогүй байна.", "The negative divisors were not counted.")), (f"${k-1}$", "one-step-off"), (f"${n}$" if n != k else f"${k+1}$", "wrong-reason", (f"$k - {m}$ нь ${n}$ тооны хуваагч байх ёстой.", f"$k - {m}$ has to be a divisor of ${n}$.")), (f"${k+2}$", "one-step-off")],
             (f"$(k - {m})x = {n}$. $k - {m}$ нь ${n}$ тооны хуваагч: $\\pm {',\\ \\pm '.join(map(str, divs))}$. Нийт ${k}$.", f"$(k - {m})x = {n}$, so $k - {m}$ divides ${n}$: $\\pm {',\\ \\pm '.join(map(str, divs))}$. That makes ${k}$."), (f"$x$-ийг нэг талд гаргавал коэффициент нь $k - {m}$ болно.", f"Collect $x$ on one side. Its coefficient is $k - {m}$."), [f"Eq(2*divisor_count({n}), {k})"])


@X.kind("modelling", 5, [(11, 27), (12, 36), (9, -45)])
def _(s, d):
    # 10t + u, t + u = s, swapped - original = d = 9(u - t)
    t = Q(s - d // 9, 2)
    u = s - t
    assert t.q == 1 and 0 < t < 10 and 0 < u < 10
    n = 10 * t + u
    ch = (f"${d}$ нэгжээр их", f"${d}$ more than") if d > 0 else (f"${-d}$ нэгжээр бага", f"${-d}$ less than")
    return P(f"Хоёр оронтой тооны цифрүүдийн нийлбэр ${s}$. Цифрүүдийн байрыг солиход гарсан тоо анхныхаасаа {ch[0]}. Анхны тоог олоорой.", f"The digits of a two-digit number add up to ${s}$. When the digits are swapped, the new number is {ch[1]} the original. Find the original number.", f"${n}$",
             [(f"${10*u+t}$", "partial-answer", ("Энэ нь цифрүүдийн байрыг сольсны дараах тоо.", "That is the number after the swap.")), (f"${n+9}$", "one-step-off", ("Цифрүүдийн нийлбэр таарч байна. Зөрүүг нь шалгаарай.", "The digits add up, but check the difference.")), (f"${n-9}$", "one-step-off", ("Цифрүүдийн нийлбэр таарч байна. Зөрүүг нь шалгаарай.", "The digits add up, but check the difference.")), (f"${t}$", "partial-answer")],
             (f"Аравтын цифр $t$, нэгжийнх ${s} - t$. $10({s} - t) + t - (10t + {s} - t) = {d}$, ${9*s} - 18t = {d}$, $t = {t}$. Тоо нь ${n}$.", f"The tens digit is $t$ and the units digit ${s} - t$. $10({s} - t) + t - (10t + {s} - t) = {d}$, ${9*s} - 18t = {d}$, $t = {t}$. The number is ${n}$."), ("Аравтын цифрийг $t$ гэвэл нэгжийн цифр хэд вэ?", "If the tens digit is $t$, what is the units digit?"), [f"Eq({t} + {u}, {s})", f"Eq((10*{u} + {t}) - {n}, {d})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
