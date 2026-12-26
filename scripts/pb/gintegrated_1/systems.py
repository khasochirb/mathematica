# -*- coding: utf-8 -*-
"""Integrated Math 1 · Systems of equations and inequalities.

Skill: find the pair that satisfies two linear conditions at once, by reading
two lines, by substitution or by elimination; say how many solutions there are;
draw, read and use the region where several inequalities hold together.
What goes wrong: a pair tested in one equation only, brackets left out in a
substitution, only the left side multiplied, 0 = 0 read as (0, 0), the union of
two half-planes taken for the overlap, a boundary counted when it is dashed,
units mixed inside one system.
Can do it: finds the two conditions hidden in a figure, a formula, a sequence
or a story, keeps to the values that make sense there, and works back from a
solution or a region to an unknown number.
"""
from itertools import combinations, product
from math import ceil, floor, gcd

from bank_kit import WHY, F, P, Part, Q, S, W, ang, big, geo_fig, lin, note, par, plane, polygon, pt, rat, region, seg, table

UNIT, PREFIX = "systems-of-equations-and-inequalities", "im1-sy"
TITLE = ("Тэгшитгэл ба тэнцэтгэл бишийн систем", "Systems of Equations & Inequalities")
BLURB = ("Хоёр шулууны огтлолцол, орлуулах ба устгах арга, шийдийн тоо, зураг ба өгүүлбэрт нуугдсан систем, тэнцэтгэл бишийн систем ба боломжит муж.",
         "Where two lines meet, substitution and elimination, the number of solutions, systems hidden in figures and stories, systems of inequalities and feasible regions.")
MASTERY = {
    "skill": ("Хоёр шугаман нөхцөлийг зэрэг хангах хосыг график, орлуулах ба устгах аргаар олж, тэнцэтгэл бишийн системийн мужийг бодлогод хэрэглэнэ.",
              "Find the pair that satisfies two linear conditions by graph, substitution or elimination, and use the region of a system of inequalities in problems."),
    "mistakes": [
        ("Хосыг зөвхөн нэг тэгшитгэлд шалгах.", "Testing a pair in only one of the equations."),
        ("Илэрхийллийг хаалтгүй орлуулах.", "Substituting an expression without brackets."),
        ("Тэгшитгэлийг үржүүлэхдээ баруун талыг орхих.", "Leaving out the right side when multiplying an equation."),
        ("Тэнцэтгэл бишүүдийн давхцал биш, нэгдлийг авах.", "Taking the union of the half-planes and not their overlap."),
        ("Тасархай хилийн цэгийг мужид тооцох.", "Counting points of a dashed boundary."),
        ("Нэг системд өөр өөр нэгж холих.", "Mixing units inside one system."),
    ],
    "canDo": ("Зураг, томьёо, дараалал, өгүүлбэрээс хоёр нөхцөлийг олж систем зохиогоод, утга учиртай шийдийг нь ялгаж, шийд эсвэл мужаас нь үл мэдэгдэх тоог буцааж олно.",
              "Find the two conditions in a figure, a formula, a sequence or a story, keep only the solutions that make sense, and work back from a solution or a region to an unknown number."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Хариугаа нөхцөл бүрд орлуулж шалгаарай.", "There is a slip in the calculation. Test the answer in every condition."),
    "stopped": ("Энэ бол завсрын утга. Юуг асуусныг дахин уншаарай.", "That is a value on the way. Read again what is asked."),
    "swap-xy": ("$x$ ба $y$-ийн утгын байрыг сольжээ.", "The values of $x$ and $y$ are swapped."),
    "one-equation": ("Энэ хос нэг тэгшитгэлийг хангаж, нөгөөг нь хангахгүй.", "This pair satisfies one equation but not the other."),
    "claim": ("Хэд хэдэн жишээ зурж шалгаарай.", "Draw a few examples and test the claim."),
    "flip-one": ("Хоёр тэмдгийн нэгийг нь буруу тавьжээ. Мужаас нэг цэг авч шалгаарай.", "One of the two signs is wrong. Test a point of the part."),
    "one-of-two": ("Өөр утга бас бий.", "There is another value too."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def u(v, mn, en):
    return (f"${v if isinstance(v, str) else rat(v)}$ {mn}", f"${v if isinstance(v, str) else rat(v)}$ {en}")


def cf(k, v):
    k = Q(k)
    return v if k == 1 else "-" + v if k == -1 else rat(k) + v


def ex(*ts):
    """ex((3, 'x'), (-2, 'y')) -> 3x - 2y; a term without a letter: (5, '')."""
    out = ""
    for k, v in ts:
        if k == 0:
            continue
        t = cf(abs(Q(k)), v) if v else rat(abs(Q(k)))
        out += (("-" if k < 0 else "") if not out else (" - " if k < 0 else " + ")) + t
    return out or "0"


def eq(a, b, c, x="x", y="y"):
    return f"{ex((a, x), (b, y))} = {c if isinstance(c, str) else rat(c)}"


def two(*es):
    return "\\begin{cases} " + " \\\\ ".join(es) + " \\end{cases}"


def Y(m, b, s="="):
    return f"y {s} {lin(m, b)}"


def pp(p):
    return f"${pt(*p)}$"


def solve(e, f):
    (a, b, c), (p, q, r) = e, f
    d = Q(a * q - b * p)
    assert d
    return Q(c * q - b * r) / d, Q(a * r - c * p) / d


def cross(p, q):
    x = Q(q[1] - p[1]) / Q(p[0] - q[0])
    return x, p[0] * x + p[1]


def at(l, x):
    return Q(l[0]) * x + Q(l[1])


def on(l, p):
    return f"Eq({S(l[0])}*{S(p[0])} + {S(l[1])}, {S(p[1])})"


def ck(a, b, c, x, y):
    return f"Eq({S(a)}*{S(x)} + {S(b)}*{S(y)}, {S(c)})"


def ok(x, s, y):
    return bool({"<": x < y, ">": x > y, "\\le": x <= y, "\\ge": x >= y}[s])


SG = {"<": "<", ">": ">", "\\le": "<=", "\\ge": ">="}
FLIP = {"<": ">", ">": "<", "\\le": "\\ge", "\\ge": "\\le"}
ALWAYS, SOME, NEVER = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")
THREE = (" Хариуг «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр бичээрэй.", " Answer with one of the words “always”, “sometimes”, “never”.")


def claim(k, why3):
    return [(w, "claim", y) for w, y in zip([w for w in (ALWAYS, SOME, NEVER) if w is not k], why3)] + [
        (("тогтоох боломжгүй", "it cannot be decided"), "claim", ("Боломжтой. Жишээ аваад дүгнэнэ.", "It can. Take examples and decide."))]


def both(f):
    return f(0), f(1)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хоёр шулуун, нэг цэг", "Two lines, one point"),
         ("Системийн шийд нь хоёр шулуун дээр зэрэг орших $(x,\\ y)$ цэг.", "The solution of a system is the point $(x,\\ y)$ that lies on both lines."),
         ("Шулуунуудын огтлолцох цэгийг зураг ба тэгшитгэлээс уншиж хэрэглэх.", "Read and use the point where lines meet, from a figure or from equations."),
         ("Огтлолцох цэгийн координатыг хоёр тэгшитгэлд хоёуланд нь шалгана.", "Check the coordinates of the crossing point in both equations."))


@A.kind("figure", 1, [((1, 1), (-1, 3), (0, -2)), ((2, -3), (2, 3), (-1, 0)), ((1, -1), (-1, 3), (Q(1, 2), 0))])
def _(p, q, r):
    L = [p, q, r]
    X = [cross(a, b) if a[0] != b[0] else None for a, b in combinations(L, 2)]
    D = {x for x in X if x}
    N = len(D)
    assert all(v.q == 1 and abs(v) < 6 for x in D for v in x)
    nm = [a + b for a, b in combinations("pqr", 2)]
    inf = (("төгсгөлгүй олон", "infinitely many"), "one-equation", ("Нэг шулуун дээрх цэг зөвхөн нэг тэгшитгэлийг хангана. Энд дор хаяж хоёр хэрэгтэй.", "A point of one line satisfies one equation only. Here at least two are needed."))
    if N == 1:
        wr = [(n(3), "same-point", ("Гурван хос шулуун нэг цэгт огтлолцоно. Нэг цэгийг нэг л удаа тоолно.", "The three pairs of lines all meet at one point. That point is counted once.")), inf, (n(0), "arith", ("Гурван шулуун бүгд дайрсан цэг хоёр тэгшитгэлийг ч хангана.", "A point on all three lines satisfies two of the equations as well."))]
        end = (f"Гурван шулуун бүгд {pp(next(iter(D)))} цэгийг дайрна, тиймээс ийм хос ${N}$.", f"All three lines pass through {pp(next(iter(D)))}, so there is ${N}$ such pair.")
    else:
        wr = [(n(0), "all-three", ("Гурван тэгшитгэлийг бүгдийг нь хангах цэгийг хайжээ. Хоёрыг нь хангахад хангалттай.", "That looks for a point on all three lines. Two of them are enough.")), inf,
              (n(3), "parallel", ("Гурван хос шулуун бий, гэвч нэг хос нь параллель.", "There are three pairs of lines, but one pair is parallel.")) if N == 2 else (n(1), "arith", ("Шулуунуудыг хоёр хоёроор нь аваарай: $p$ ба $q$, $p$ ба $r$, $q$ ба $r$.", "Take the lines two at a time: $p$ and $q$, $p$ and $r$, $q$ and $r$."))]
        t = [(f"${a[0]}$, ${a[1]}$: {pp(x)}" if x else (f"${a[0]}$, ${a[1]}$: параллель", f"${a[0]}$, ${a[1]}$: parallel")) for a, x in zip(nm, X)]
        j = lambda k: "; ".join(i[k] if isinstance(i, tuple) else i for i in t)
        end = (f"Хос шулуунуудын огтлолцол: {j(0)}. Ийм хос ${N}$.", f"The pairs of lines give {j(1)}. There are ${N}$ such pairs.")
    return P("Зурагт $p$, $q$, $r$ шулуун байна. Эдгээрийн гурван тэгшитгэлийн дор хаяж хоёрыг нь хангах $(x,\\ y)$ хос хэд байх вэ?", "The figure shows the lines $p$, $q$ and $r$. How many pairs $(x,\\ y)$ satisfy at least two of their three equations?",
             n(N), wr, end, ("Хоёр тэгшитгэлийг зэрэг хангах цэг хаана байдаг вэ?", "Where is a point that satisfies two equations at once?"),
             [on(l, x) for x in D for l in L if at(l, x[0]) == x[1]] + [f"Eq({N}, {'+'.join('1' for _ in D)})"], fig=plane(lines=[(*l, c) for l, c in zip(L, "pqr")]))


@A.kind("figure", 1, [((2, -6), (-1, -1)), ((-2, 4), (Q(1, 2), 3)), ((Q(1, 2), 2), (-2, -2))])
def _(p, q):
    x0 = -Q(p[1]) / p[0]
    v = at(q, x0)
    up = v < 0
    a = abs(v)
    return P(f"Зурагт байгаа $q$ шулууныг эргүүлэлгүйгээр {'дээш' if up else 'доош'} зөөж, $p$ шулуунтай $x$ тэнхлэг дээр огтлолцдог болгов. $q$ шулууныг хэдэн нэгж зөөсөн бэ?", f"Line $q$ in the figure is moved {'up' if up else 'down'} without turning until it meets line $p$ on the $x$-axis. By how many units is $q$ moved?",
             n(a), [(n(abs(q[1])), "own-intercept", ("Энэ нь $x = 0$ үед $q$ шулуун $x$ тэнхлэгээс хэдэн нэгж зайтайг хэлнэ. Харин $p$ шулуун $x$ тэнхлэгийг өөр цэгт огтолно.", "That is how far line $q$ is from the $x$-axis at $x = 0$. But line $p$ crosses the $x$-axis at another point.")), (n(abs(Q(p[1]) - q[1])), "y-axis", ("Энэ нь $y$ тэнхлэг дээрх хоёр шулууны хоорондох зай. Тэд $x$ тэнхлэг дээр огтлолцох ёстой.", "That is the distance between the lines on the $y$-axis. They must meet on the $x$-axis.")),
                    (n(abs(x0)), "stopped", ("Энэ нь $p$ шулуун $x$ тэнхлэгийг огтлох цэг $(0,\\ 0)$-оос хэдэн нэгж зайтайг хэлнэ. $q$ тэр $x$ дээр ямар өндөрт байна вэ?", "That is how far from $(0,\\ 0)$ line $p$ crosses the $x$-axis. At what height is $q$ for that $x$?")), (n(a + 1), "arith", ("Нүдээ дахин тоолоорой.", "Count the squares again."))],
             (f"$p$ шулуун $x$ тэнхлэгийг $x = {rat(x0)}$ цэгт огтолно. Тэнд $q$ дээр $y = {rat(v)}$. $y = 0$ болгохын тулд ${rat(a)}$ нэгж зөөнө.", f"Line $p$ crosses the $x$-axis at $x = {rat(x0)}$. There line $q$ has $y = {rat(v)}$. It takes ${rat(a)}$ units to make this $y = 0$."),
             ("$q$ хөдлөхөд $p$ байрандаа үлдэнэ. Шинэ огтлолцох цэг аль цэг болох вэ?", "Line $p$ stays where it is. At which point will the lines meet after the move?"),
             [f"Eq({S(p[0])}*{S(x0)} + {S(p[1])}, 0)", f"Eq({S(q[0])}*{S(x0)} + {S(q[1])} {'+' if up else '-'} {S(a)}, 0)"], fig=plane(lines=[(*p, "p"), (*q, "q")]))


@A.kind("figure", 2, [((2, -1), (-1, 5), (5, 6), (-3, 7), (-2, 8)), ((1, 4), (-2, 1), (3, -1), (-6, 5), (-4, 7)), ((Q(1, 2), 1), (-1, -5), (1, 2), (-8, 3), (-6, 5))])
def _(p, q, A_, gx, gy):
    s = cross(p, q)
    dx, dy = A_[0] - s[0], A_[1] - s[1]
    assert at(p, A_[0]) != A_[1] != at(q, A_[0]) and dx and dy
    side = lambda k: (("баруун" if dx > 0 else "зүүн", "right" if dx > 0 else "left")[k], ("дээш" if dy > 0 else "доош", "up" if dy > 0 else "down")[k])
    return P(f"Зурагт торон дээр ${Y(*p)}$, ${Y(*q)}$ шулуунуудыг зурсны дараа координатын тэнхлэгүүдийг арилгажээ. Нэг нүд нэг нэгжтэй тэнцүү. $A$ цэгийн координатыг олоорой.", f"The lines ${Y(*p)}$ and ${Y(*q)}$ were drawn on the grid in the figure, and then the axes were erased. One square is one unit. Find the coordinates of $A$.",
             pp(A_), [(pp((dx, dy)), "origin", ("Огтлолцох цэгийг $(0,\\ 0)$ гэж авчээ. Түүний координатыг эхлээд системээс олно.", "That takes the crossing point for $(0,\\ 0)$. Find its coordinates from the system first.")), (pp(s), "stopped", ("Энэ нь огтлолцох цэг. Одоо түүнээс $A$ хүртэл тоолно.", "That is the crossing point. Now count from it to $A$.")), (pp((s[0] - dx, s[1] - dy)), "direction", ("Огтлолцох цэгээс эсрэг зүгт тоолжээ.", "That counts the opposite way from the crossing point.")), (pp((A_[1], A_[0])), "swap-xy")],
             (f"${lin(*p)} = {lin(*q)}$ тэгшитгэлээс $x = {rat(s[0])}$, $y = {rat(s[1])}$. Огтлолцох {pp(s)} цэгээс $A$ хүртэл {side(0)} тийш ${abs(dx)}$, {side(0)[1] if False else side(0) and ('дээш' if dy > 0 else 'доош')} ${abs(dy)}$ нүд. Иймд $A{pt(*A_)}$.".replace(f"{side(0)} тийш", f"{side(0)[0]} тийш"),
              f"From ${lin(*p)} = {lin(*q)}$ we get $x = {rat(s[0])}$, $y = {rat(s[1])}$. From the crossing point {pp(s)} to $A$ it is ${abs(dx)}$ squares {side(1)[0]} and ${abs(dy)}$ squares {side(1)[1]}. So the point is $A{pt(*A_)}$."),
             ("Зураг дээрх аль цэгийн координатыг тэгшитгэлүүдээс олж болох вэ?", "Which point of the picture has coordinates you can find from the equations?"),
             [on(p, s), on(q, s), f"Eq({S(s[0])} + ({dx}), {A_[0]})", f"Eq({S(s[1])} + ({dy}), {A_[1]})"], fig=plane(x=gx, y=gy, bare=True, lines=[p, q], points=[(*A_, "A")]))


@A.kind("reverse", 2, [(0, 14, 3, 8), (2, 10, 5, 16), (-1, 15, 3, 3)])
def _(x1, g1, x2, g2):
    m = Q(g2 - g1, x2 - x1)
    x = x1 - g1 / m
    assert x.q == 1 and m * x + (g1 - m * x1) == 0
    near, gap = (x2, g2) if g2 < g1 else (x1, g1)
    st = gap / abs(m)
    d = abs(g2 - g1)
    return P(f"$p$ ба $q$ шулууны тэгшитгэл мэдэгдэхгүй. $x = {x1}$ үед $p$ нь $q$-ээс ${g1}$ нэгж, $x = {x2}$ үед ${g2}$ нэгж дээгүүр байна. $x$-ийн ямар утганд хоёр шулуун огтлолцох вэ?", f"The equations of the lines $p$ and $q$ are not known. At $x = {x1}$ line $p$ is ${g1}$ units above $q$, and at $x = {x2}$ it is ${g2}$ units above. At what value of $x$ do the lines meet?",
             n(x), [(n(st), "stopped", (f"$x = {near}$-ээс хэдэн нэгж явахыг олжээ. $x$-ийн утгыг асуусан.".replace(f"$x = {near}$-ээс", f"$x = {near}$ байрлалаас"), f"That is how far to go from $x = {near}$. The question asks for the value of $x$.")), (n(2 * near - x), "direction", ("Зөрүү багасах зүг рүү явна.", "Go in the direction in which the gap gets smaller.")), (n(near + (1 if x > near else -1) * Q(gap, d)), "rate", (f"Зөрүү $x$-ийн нэг нэгжид биш, ${x2 - x1}$ нэгжид {W(d, 'ins')} өөрчлөгдсөн.", f"The gap changes by ${d}$ over ${x2 - x1}$ units of $x$, not over one unit."))],
             (f"Нэг $x$ дээрх $y$-үүдийн зөрүү $x$-ийн ${x2 - x1}$ нэгжид {W(d, 'ins')} өөрчлөгдсөн тул нэг нэгжид {W(abs(m), 'ins')} өөрчлөгдөнө. $x = {near}$ үед зөрүү нь ${gap}$. ${rat(gap)} : {rat(abs(m))} = {rat(st)}$ тул {'баруун' if x > near else 'зүүн'} тийш ${rat(st)}$ нэгж явахад зөрүү тэг болно: $x = {near} {'+' if x > near else '-'} {rat(st)} = {rat(x)}$.", f"The gap between the $y$-values changes by ${d}$ over ${x2 - x1}$ units of $x$, which is ${rat(abs(m))}$ per unit. At $x = {near}$ the gap is ${gap}$. Since ${rat(gap)} : {rat(abs(m))} = {rat(st)}$, the gap becomes zero ${rat(st)}$ unit{'' if st == 1 else 's'} to the {'right' if x > near else 'left'}: $x = {near} {'+' if x > near else '-'} {rat(st)} = {rat(x)}$."),
             ("Огтлолцох цэгт хоёр шулууны $y$-ийн зөрүү хэд байх вэ? Энэ зөрүү тогтмол хурдаар өөрчлөгдөнө.", "What is the gap between the $y$-values where the lines meet? The gap changes at a constant rate."),
             [f"Eq({S(m)}*({S(x)} - ({x1})) + {g1}, 0)", f"Eq({S(m)}*({x2} - ({x1})) + {g1}, {g2})"])


@A.kind("figure", 2, [((1, 1), (-2, 2)), ((2, 1), (-1, 1)), ((Q(1, 2), -2), (-2, 5))])
def _(p, q):
    m, b = Q(p[0]) + q[0], Q(p[1]) + q[1]
    x = -b / m
    y = at(p, x)
    assert x.q == y.q == 1 and y == -at(q, x) and 0 < abs(y) <= 6
    c = cross(p, q)
    return P("Зурагт $p$, $q$ шулуун байна. $x$-ийн ямар утганд тэдгээрийн $y$ координатууд эсрэг тоонууд байх вэ? Жишээ нь $5$ ба $-5$ эсрэг тоонууд.", "The figure shows the lines $p$ and $q$. At what value of $x$ do they have opposite numbers as their $y$-coordinates? For example, $5$ and $-5$ are opposite numbers.",
             n(x), [(n(c[0]), "equal", ("Тэнд хоёр шулууны $y$ тэнцүү, эсрэг тоо биш.", "There the two $y$-values are equal, not opposite.")), (n(-Q(p[1]) / p[0]), "one-zero", ("Тэнд $p$-ийн $y$ нь $0$, харин $q$-гийнх $0$ биш.", "There $p$ has $y = 0$, but $q$ does not.")), (n(-Q(q[1]) / q[0]), "one-zero", ("Тэнд $q$-гийн $y$ нь $0$, харин $p$-ийнх $0$ биш.", "There $q$ has $y = 0$, but $p$ does not.")), (n(y), "stopped", ("Энэ нь $y$-ийн утга. $x$-ийг асуусан.", "That is a value of $y$. The question asks for $x$."))],
             (f"$p$: ${Y(*p)}$, $q$: ${Y(*q)}$. Эсрэг тоонуудын нийлбэр $0$ тул $({lin(*p)}) + ({lin(*q)}) = 0$, эндээс $x = {rat(x)}$. Тэнд $y$ нь ${rat(y)}$ ба ${rat(-y)}$.", f"$p$ is ${Y(*p)}$ and $q$ is ${Y(*q)}$. Opposite numbers add to $0$, so $({lin(*p)}) + ({lin(*q)}) = 0$ and $x = {rat(x)}$. The $y$-values there are ${rat(y)}$ and ${rat(-y)}$."),
             ("Нэг босоо шулуун дээрх хоёр цэг $x$ тэнхлэгээс ижил зайд, хоёр талд нь байх ёстой.", "On one vertical line the two points must be equally far from the $x$-axis, on opposite sides."),
             [f"Eq({S(at(p, x))} + {S(at(q, x))}, 0)", on(p, (x, y)), on(q, (x, -y))], fig=plane(x=(-8, 8), y=(-8, 8), lines=[(*p, "p"), (*q, "q")]) if p[0] == Q(1, 2) else plane(lines=[(*p, "p"), (*q, "q")]))


@A.kind("explain", 3, [("m < 0 < n", "0 < b < c", (-2, 1), (1, 4)), ("n < 0 < m", "c < b < 0", (1, -1), (-1, -5)), ("m < 0 < n", "c < b < 0", (-1, -1), (2, -4))])
def _(s1, s2, p, q):
    x, y = cross(p, q)
    env = [(m, b, k, c) for m, b, k, c in product((-3, -1, 1, 2), (-5, -2, 1, 4), (-3, -1, 1, 2), (-5, -2, 1, 4)) if eval(s1, {}, dict(m=m, n=k)) and eval(s2, {}, dict(b=b, c=c))]
    assert (p[0], p[1], q[0], q[1]) and env
    for m, b, k, c in env:
        X, Y_ = cross((m, b), (k, c))
        assert X * x > 0 and Y_ * y > 0
    f = lambda a, b: f"$x {'>' if a > 0 else '<'} 0$, $y {'>' if b > 0 else '<'} 0$"
    first_up = "b > c" if q[1] < p[1] else "c > b"
    top, low = ("m", "n") if q[1] < p[1] else ("n", "m")
    T, B = (p, q) if q[1] < p[1] else (q, p)
    left = x < 0
    return P(f"$y = mx + b$, $y = nx + c$ системд ${s1}$, ${s2}$. Шийдийн $x$ ба $y$-ийг $0$-тэй жишиж, хоёр тэнцэтгэл биш бичээрэй.", f"In the system $y = mx + b$, $y = nx + c$ it is known that ${s1}$ and ${s2}$. Compare the $x$ and the $y$ of the solution with $0$ and write two inequalities.",
             f(x, y), [(f(-x, y), "side", ("$x$-ийн тэмдэг буруу. $y$ тэнхлэгээс аль зүгт хоёр шулуун ойртож байна вэ?", "The sign of $x$ is wrong. On which side of the $y$-axis do the lines come closer?")), (f(x, -y), "side", ("$y$-ийн тэмдэг буруу. $x$-ийн тэмдгийг олсны дараа $y = mx + b$-г ашиглаарай.", "The sign of $y$ is wrong. Once the sign of $x$ is known, use $y = mx + b$.")), (f(-x, -y), "side", ("Хоёр тэмдэг хоёулаа буруу. Жишээ шулуун зурж үзээрэй.", "Both signs are wrong. Sketch an example."))],
             (f"$x = 0$ үед ${first_up}$ тул налалт нь ${top}$ байх шулуун дээгүүр байна. {'Тэр шулуун өсдөг, нөгөө нь буурдаг' if T[0] > 0 else 'Тэр шулуун буурдаг, нөгөө нь өсдөг'} тул тэд {'зүүн' if left else 'баруун'} талд огтлолцоно: $x {'<' if left else '>'} 0$. Тэгвэл $mx {'>' if y > 0 else '<'} 0$, $b {'>' if y > 0 else '<'} 0$ учраас $y {'>' if y > 0 else '<'} 0$.",
              f"At $x = 0$ the line with slope ${top}$ is higher, because ${first_up}$. {'It rises and the other falls' if T[0] > 0 else 'It falls and the other rises'}, so they meet on the {'left' if left else 'right'}: $x {'<' if left else '>'} 0$. Then $mx {'>' if y > 0 else '<'} 0$ and $b {'>' if y > 0 else '<'} 0$, so $y {'>' if y > 0 else '<'} 0$."),
             ("$x = 0$ үед аль шулуун дээгүүр байгааг эхлээд тогтоогоорой.", "First decide which line is higher at $x = 0$."),
             [f"{S(cross((e[0], e[1]), (e[2], e[3]))[i])} {'>' if v > 0 else '<'} 0" for e in env[:3] for i, v in enumerate((x, y))])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Орлуулах арга", "Substitution"),
         ("Нэг тоог нөгөөгөөр илэрхийлж, оронд нь бүтнээр нь тавина.", "Write one quantity in terms of the other and put the whole expression in its place."),
         ("Томьёо, зураг, функцэд нуугдсан хоёр нөхцөлийг орлуулах аргаар нэгтгэх.", "Join two conditions hidden in a formula, a figure or a function by substitution."),
         ("Ганцаарчилсан илэрхийллийг хаалтад хийж нөгөө тэгшитгэлд орлуулна.", "Put the isolated expression, in brackets, into the other equation."))


def scales(rows):
    """Balances drawn one under the other: rows = [(left items, right items)]; items 'c' cube, 'b' ball, or a number of grams."""
    def draw(k):
        pts, objs = {"up": (0, 1.5)}, []
        for r, (L, R) in enumerate(rows):
            y = -3.1 * r
            pts.update({f"a{r}": (0, y), f"b{r}": (11, y), f"f{r}": (5.5, y), f"g{r}": (5.05, y - .8), f"h{r}": (5.95, y - .8)})
            objs += [seg(f"a{r}", f"b{r}"), polygon(f"f{r}", f"g{r}", f"h{r}", fill=True)]
            for side, items in ((2.6, L), (8.4, R)):
                w = [1.75 if isinstance(i, int) else .92 for i in items]
                x = side - (sum(w) + .12 * (len(w) - 1)) / 2
                for j, (i, v) in enumerate(zip(items, w)):
                    t = f"{r}_{int(side)}_{j}"
                    if i == "b":
                        pts["o" + t] = (x + .46, y + .46)
                        objs.append({"kind": "circle", "at": "o" + t, "r": .46, "color": "blue", "fill": True})
                    else:
                        for q, (dx, dy) in enumerate(((0, 0), (v, 0), (v, .92), (0, .92))):
                            pts[f"{q}s{t}"] = (x + dx, y + dy)
                        objs.append(polygon(*[f"{q}s{t}" for q in range(4)], **({"color": "accent", "fill": True} if i == "c" else {})))
                        if i != "c":
                            pts["n" + t] = (x + v / 2, y + .46)
                            objs.append(note("n" + t, f"{i} {'г' if k == 0 else 'g'}"))
                    x += v + .12
        return geo_fig(pts, objs, height=60 + 62 * len(rows))
    return both(draw)


@B.kind("figure", 1, [(2, 30, 2, 1, 310), (3, 20, 1, 2, 170), (1, 45, 3, 2, 485)])
def _(k, w, a, b, T):
    y = Q(T - a * w, a * k + b)
    x = k * y + w
    assert y.q == 1 and a * x + b * y == T
    few = Q(T - a * w, a * (k - 1) + b)
    return P(f"Зурагт хоёр жинлүүр тэнцвэртэй байна. Дөрвөлжин бүр $x$ г, дугуй бүр $y$ г жинтэй, туухай дээр жинг нь бичсэн. $x$-ийг олоорой.", f"Both balances in the figure are level. Every square has mass $x$ g, every circle has mass $y$ g, and the masses of the weights are written on them. Find $x$.",
             n(x), [(n(y), "stopped", ("Энэ нь дугуйн жин, $y$. Дөрвөлжнийг асуусан.", "That is $y$, the mass of a circle. The question asks for a square.")), *([(n(k * Q(T - w, a * k + b) + w), "bracket", (f"${a}$ дөрвөлжин бүрийн оронд туухайг нь бас тавина: {W(w, 'acc')} ${a}$ удаа авна.", f"Each of the ${a}$ squares brings its own weight: ${w}$ is taken ${a}$ times."))] if a > 1 else []),
                    (n(k * Q(T, a * k + b)), "weight-lost", (f"Дөрвөлжинг дугуйгаар солихдоо ${w}$ г туухайг орхижээ.", f"The ${w}$ g weight was lost when a square was replaced by circles.")), *([(n((k - 1) * few + w), "one-ball", ("Дээд жинлүүрийн баруун талын дугуйг нэгээр дутуу тоолжээ.", "One circle too few was counted on the right of the upper balance."))] if k > 2 else []), (n(x + 10), "arith")],
             (f"Дээд жинлүүрээс $x = {ex((k, 'y'), (w, ''))}$. Доод жинлүүр ${eq(a, b, T)}$ тул ${'' if a == 1 else a}({ex((k, 'y'), (w, ''))}) + {cf(b, 'y')} = {T}$. Эндээс $y = {rat(y)}$, $x = {rat(x)}$.", f"The upper balance gives $x = {ex((k, 'y'), (w, ''))}$. The lower one gives ${eq(a, b, T)}$, so ${'' if a == 1 else a}({ex((k, 'y'), (w, ''))}) + {cf(b, 'y')} = {T}$. Hence $y = {rat(y)}$ and $x = {rat(x)}$."),
             ("Доод жинлүүр дээрх дөрвөлжин бүрийг дээд жинлүүрийн баруун талаар сольж болно.", "Every square on the lower balance can be replaced by what balances it above."),
             [f"Eq({k}*{y} + {w}, {x})", f"Eq({a}*{x} + {b}*{y}, {T})"], fig=scales([(["c"], ["b"] * k + [w]), (["c"] * a + ["b"] * b, [T])]))


@B.kind("figure", 2, [(125, 2, -10), (110, 3, 10), (140, 4, -10)])
def _(E_, k, d):
    x = Q(E_ - d, k + 1)
    y = k * x + d
    assert x.q == 1 and x + y == E_ and y < 180
    from math import radians, tan
    a, b = radians(int(x)), radians(int(y))
    c = 10.0
    # A at the origin, B up on the left: put the side AC on the base line
    C_ang = radians(180 - E_)
    from math import cos, sin
    AB = c * sin(C_ang) / sin(b)
    pts = {"A": (0, 0), "C": (c, 0), "B": (AB * cos(a), AB * sin(a)), "D": (c + 4.5, 0)}
    fig = geo_fig(pts, [polygon("A", "B", "C"), seg("C", "D"), ang("A", "C", "B", "x°"), ang("B", "A", "C", "y°"), ang("C", "B", "D", f"{E_}°")], show=("A", "B", "C"), height=190)
    rel = (f"$B$ өнцөг $A$ өнцгөөс ${k}$ дахин авснаас ${abs(d)}^\\circ$-аар {'их' if d > 0 else 'бага'}", f"Angle $B$ is ${abs(d)}^\\circ$ {'more' if d > 0 else 'less'} than ${k}$ times angle $A$")
    dg = lambda v: f"${rat(v)}^\\circ$"
    return P(f"Зурагт $ABC$ гурвалжны $C$ оройн гадаад өнцгийг өгчээ. {rel[0].replace('өнцгөөс', 'өнцгийг').replace('авснаас', 'авснаас')}. $B$ өнцгийг олоорой.", f"The figure gives the exterior angle at vertex $C$ of the triangle $ABC$. {rel[1]}. Find angle $B$.",
             dg(y), [(dg(x), "stopped", ("Энэ бол $A$ өнцөг.", "That is angle $A$.")), (dg(k * x), "constant-lost", (f"${abs(d)}^\\circ$-ийг тооцоогүй байна.", f"The ${abs(d)}^\\circ$ is left out.")), (dg(180 - E_), "exterior", ("Энэ бол гурвалжны дотоод $C$ өнцөг.", "That is the interior angle $C$ of the triangle."))],
             (f"Гадаад өнцөг нь хамар биш хоёр дотоод өнцгийн нийлбэртэй тэнцүү: $x + y = {E_}$. $y = {ex((k, 'x'), (d, ''))}$-г орлуулбал ${ex((k + 1, 'x'), (d, ''))} = {E_}$, $x = {rat(x)}$. Иймд $y = {rat(y)}$, $B$ өнцөг {dg(y)}.", f"The exterior angle equals the sum of the two interior angles that are not next to it: $x + y = {E_}$. Substituting $y = {ex((k, 'x'), (d, ''))}$ gives ${ex((k + 1, 'x'), (d, ''))} = {E_}$, so $x = {rat(x)}$. Then $y = {rat(y)}$, and angle $B$ is {dg(y)}."),
             ("Гадаад өнцөг $A$, $B$ хоёр өнцөгтэй ямар холбоотой вэ?", "How is the exterior angle related to angles $A$ and $B$?"),
             [f"Eq({x} + {y} + {180 - E_}, 180)", f"Eq({k}*{x} + ({d}), {y})"], fig=fig)


@B.kind("figure", 2, [(1, 3, "b"), (2, 1, "b"), (1, 4, "a")])
def _(k, d, ask):
    c = 2 * (k + 1)
    w0 = 5
    al = k * w0 + d
    fig = geo_fig({"A": (0, 0), "B": (al, 0), "C": (al, w0), "D": (0, w0)}, [seg("A", "B", "a"), seg("B", "C", "b"), seg("C", "D"), seg("D", "A")], height=130)
    fr = lambda t, q: f"${ask} = {F(t, q)}$"
    if ask == "b":
        ans, w1, w2, w3 = fr(f"P - {2 * d}", c), fr(f"P - {d}", c), fr(f"P - {d}", c // 2), fr(f"P + {2 * d}", c)
        sub = f"P = 2({ex((k, 'b'), (d, ''))} + b) = {ex((c, 'b'), (2 * d, ''))}"
        chk = [f"Eq(simplify(2*(({k}*b+{d}) + b) - P).subs(b, (P - {2 * d})/{c}), 0)"]
    else:
        ans, w1, w2, w3 = fr(f"P + {2 * d}", c), fr(f"P + {d}", c), fr(f"P + {d}", c // 2), fr(f"P - {2 * d}", c)
        sub = f"P = 2(a + a - {d}) = {ex((c, 'a'), (-2 * d, ''))}"
        chk = [f"Eq(simplify(2*(a + (a-{d})) - P).subs(a, (P + {2 * d})/{c}), 0)"]
    rel = (f"урт нь өргөнөөсөө ${d}$ см-ээр урт", f"The length is ${d}$ cm more than the width") if k == 1 else (f"урт нь өргөнийг ${k}$ дахин авснаас ${d}$ см-ээр урт", f"The length is ${d}$ cm more than ${k}$ times the width")
    nm = ("өргөн", "width") if ask == "b" else ("урт", "length")
    return P(f"Зурагт тэгш өнцөгтийн урт $a$ см, өргөн $b$ см. Түүний {rel[0]}, периметр нь $P$ см. {'Өргөнийг' if ask == 'b' else 'Уртыг'} $P$-ээр илэрхийлсэн томьёо бичээрэй: ${ask} = \\ldots$", f"The rectangle in the figure is $a$ cm long and $b$ cm wide. {rel[1]}, and its perimeter is $P$ cm. Write a formula for the {nm[1]} in terms of $P$: ${ask} = \\ldots$",
             ans, [(w1, "bracket", (f"Периметрт ${d}$ хоёр удаа орно.", f"The number ${d}$ enters the perimeter twice.")), (w2, "half", ("Нэг урт, нэг өргөнийг нэмжээ. Периметрт тал бүр хоёр удаа орно.", "That adds one length and one width. In the perimeter each side counts twice.")), (w3, "sign", (f"${2 * d}$-ийн тэмдэг буруу. Нөгөө тал руу шилжүүлэхэд тэмдэг солигдоно.".replace(f"${2 * d}$-ийн", W(2 * d, 'gen')), f"The sign of ${2 * d}$ is wrong. It changes when the term goes to the other side."))],
             (f"$P = 2(a + b)$ томьёонд {'$a = ' + ex((k, 'b'), (d, '')) + '$' if ask == 'b' else f'$b = a - {d}$'}-г орлуулбал ${sub}$. Эндээс {ans}.".replace("$-г орлуулбал", "$ гэж орлуулбал"), f"Substituting {'$a = ' + ex((k, 'b'), (d, '')) + '$' if ask == 'b' else f'$b = a - {d}$'} into $P = 2(a + b)$ gives ${sub}$. Hence {ans}."),
             ("Периметрийн томьёонд нэг талыг нөгөөгөөр нь солиорой.", "In the perimeter formula replace one side by the other."), chk, fig=fig)


@B.kind("figure", 2, [((2, 0), (-1, 11), (3, 4), (-1, 9)), ((-1, -5), (2, 1), (-1, 2), (-6, 6)), ((Q(1, 2), -3), (-2, 10), (1, -1), (-6, 6))])
def _(p, q, M, g):
    # B = (2 Mx - x, 2 My - y) lies on q and A = (x, y) on p
    sx, sy = 2 * M[0], 2 * M[1]
    x = (sy - p[1] - q[0] * sx - q[1]) / (Q(p[0]) - q[0])
    A_ = (x, at(p, x))
    B_ = (sx - x, sy - A_[1])
    c = cross(p, q)
    assert all(v.q == 1 for v in map(Q, A_ + B_)) and at(q, B_[0]) == B_[1] and at(p, M[0]) != M[1] != at(q, M[0])
    hits = [(a, at(p, a)) for a in range(-20, 21) if at(q, sx - a) == sy - at(p, a)]
    assert hits == [A_]
    left = ex((-Q(p[0]), "x"), (sy - Q(p[1]), "")) if p[0] < 0 else ex((sy - Q(p[1]), ""), (-Q(p[0]), "x"))
    right = f"{ex((sx, ''), (-1, 'x'))}"
    rhs = ("-" if q[0] == -1 else rat(q[0])) + f"({right})" + (f" {'+' if q[1] > 0 else '-'} {abs(q[1])}")
    return P("Зурагт $p$, $q$ шулуун ба $M$ цэг байна. $A$ цэг $p$ дээр, $B$ цэг $q$ дээр байрлах бөгөөд $M$ нь $AB$ хэрчмийн дундаж цэг. $A$ цэгийн координатыг олоорой.", "The figure shows the lines $p$ and $q$ and the point $M$. Point $A$ is on $p$, point $B$ is on $q$, and $M$ is the midpoint of the segment $AB$. Find the coordinates of $A$.",
             pp(A_), [(pp(B_), "other", ("Энэ нь $q$ дээрх $B$ цэг. $A$ цэгийг асуусан.", "That is point $B$ on line $q$. The question asks for $A$.")), (pp(c), "cross", ("Энэ нь хоёр шулууны огтлолцох цэг. $M$ дундаж цэг болох нөхцөлийг ашиглаагүй байна.", "That is where the two lines meet. The fact that $M$ is the midpoint was not used.")), (pp((A_[1], A_[0])), "swap-xy")],
             (f"$p$: ${Y(*p)}$, $q$: ${Y(*q)}$. $A(x,\\ y)$ гэвэл $M{pt(*M)}$ дундаж цэг тул $B({right},\\ {ex((sy, ''), (-1, 'y'))})$. $A$ нь $p$ дээр байгаа учраас $B$-гийн $y$ координат ${left}$. $B$ нь $q$ дээр: ${left} = {rhs}$. Эндээс $x = {rat(A_[0])}$, $y = {rat(A_[1])}$.",
              f"Line $p$ is ${Y(*p)}$ and line $q$ is ${Y(*q)}$. Let the point be $A(x,\\ y)$. Since $M{pt(*M)}$ is the midpoint, the other end is $B({right},\\ {ex((sy, ''), (-1, 'y'))})$. As $A$ is on $p$, the $y$-coordinate of $B$ is ${left}$. As $B$ is on $q$, ${left} = {rhs}$. Hence $x = {rat(A_[0])}$, $y = {rat(A_[1])}$."),
             ("$A$-г $(x,\\ y)$ гэж тэмдэглээд $B$ цэгийн координатыг $x$, $y$-ээр илэрхийлээрэй.", "Call the point $A(x,\\ y)$ and write the coordinates of $B$ in terms of $x$ and $y$."),
             [on(p, A_), on(q, B_), f"Eq({S(A_[0])} + {S(B_[0])}, 2*{S(M[0])})", f"Eq({S(A_[1])} + {S(B_[1])}, 2*{S(M[1])})"], fig=plane(x=g, y=g, lines=[(*p, "p"), (*q, "q")], points=[(*M, "M")]))


@B.kind("reverse", 3, [(4, 3, 1, 2, 10, 10), (5, 2, 2, 1, 8, 7), (6, 4, 1, 3, 11, 8)])
def _(p, k, q, r, v, s):
    # a p + b = k (a q + b); a r + b = v
    a, b = solve((p - k * q, 1 - k, 0), (r, 1, v))
    assert a.q == b.q == 1 and a and b and a * p + b == k * (a * q + b)
    A_ = a * s + b
    l = ex((p - k * q, 'a')) + f" = {cf(k - 1, 'b')}"
    kq = f"{k}(a + b)" if q == 1 else f"{k}({q}a + b)"
    return P(f"$f(x) = ax + b$ шугаман функцийн хувьд $f({p}) = {k}f({q})$, $f({r}) = {v}$. $f({s})$-ийг олоорой.".replace(f"$f({s})$-ийг", f"$f({s})$ утгыг"), f"For the linear function $f(x) = ax + b$ it is known that $f({p}) = {k}f({q})$ and $f({r}) = {v}$. Find $f({s})$.",
             n(A_), [(n(Q(v * s, r)), "proportional", ("$f(x) = ax$ гэж үзжээ. Энд $b$ тэг биш.", "That treats $f$ as $f(x) = ax$. Here $b$ is not zero.")), (n(a * s), "constant-lost", ("$b$-г нэмэхээ мартжээ.", "The $b$ was not added.")), (n(b * s + a), "swapped", ("$a$ ба $b$-гийн утгыг сольжээ.", "The values of $a$ and $b$ are swapped.")), (n(a), "stopped", ("Энэ нь зөвхөн $a$.", "That is only $a$."))],
             (f"$f({p}) = {k}f({q})$: ${p}a + b = {kq}$, хялбарчилбал ${l}$. $f({r}) = {v}$: ${cf(r, 'a')} + b = {v}$. Эндээс $a = {a}$, $b = {b}$, $f({s}) = {a} \\cdot {s} + {b} = {A_}$.", f"$f({p}) = {k}f({q})$ gives ${p}a + b = {kq}$, which simplifies to ${l}$. $f({r}) = {v}$ gives ${cf(r, 'a')} + b = {v}$. So $a = {a}$, $b = {b}$ and $f({s}) = {a} \\cdot {s} + {b} = {A_}$."),
             ("Хоёр нөхцөлийг $a$ ба $b$-тэй хоёр тэгшитгэл болгож бичээрэй.", "Write the two facts as two equations in $a$ and $b$."),
             [f"Eq({a}*{p}+{b}, {k}*({a}*{q}+{b}))", f"Eq({a}*{r}+{b}, {v})", f"Eq({a}*{s}+{b}, {A_})"])


@B.kind("reverse", 3, [(3, -4, 6, 5), (-2, 5, 8, -3), (Q(1, 2), 3, -2, 2)])
def _(m, c, p, d):
    k = -Q(p) / m
    v = k * c + d
    assert k.q == v.q == 1
    e = f"{cf(p, 'x')} + ky {'+' if d > 0 else '-'} {abs(d)}"
    return P(f"${Y(m, c)}$ шулууны бүх цэг дээр ${e}$ илэрхийлэл нэг л утгатай байдаг ($k$ нь тогтмол тоо). Энэ утгыг олоорой.", f"At every point of the line ${Y(m, c)}$ the expression ${e}$ has one and the same value ($k$ is a constant). Find this value.",
             n(v), [(n(k), "stopped", ("Энэ нь $k$. Илэрхийллийн утгыг асуусан.", "That is $k$. The question asks for the value of the expression.")), (n(k * c), "constant-lost", (f"${rat(d)}$ гэсэн сул гишүүнийг тооцоогүй байна.", f"The constant term ${rat(d)}$ is left out.")), (n(d - k * c), "sign", ("$k$-г хаалт дахь сул гишүүнээр үржүүлэхдээ тэмдгээ алджээ.", "The sign was lost when $k$ was multiplied by the constant in the bracket.")), (n(d), "x-only", ("$k$ нь $y$ дотор байгаа сул гишүүнийг ч үржүүлнэ.", "The number $k$ also multiplies the constant that is inside $y$."))],
             (f"$y$-ийн оронд ${lin(m, c)}$ тавивал ${cf(p, 'x')} + k({lin(m, c)}) {'+' if d > 0 else '-'} {abs(d)}$. $x$ алга болохын тулд ${rat(p)} {'+' if m > 0 else '-'} {cf(abs(Q(m)), 'k')} = 0$, $k = {k}$. Үлдэх утга: ${k} \\cdot {par(c)} {'+' if d > 0 else '-'} {abs(d)} = {v}$.", f"Putting ${lin(m, c)}$ in place of $y$ gives ${cf(p, 'x')} + k({lin(m, c)}) {'+' if d > 0 else '-'} {abs(d)}$. For $x$ to disappear, ${rat(p)} {'+' if m > 0 else '-'} {cf(abs(Q(m)), 'k')} = 0$, so $k = {k}$. What is left is ${k} \\cdot {par(c)} {'+' if d > 0 else '-'} {abs(d)} = {v}$."),
             ("Утга $x$-ээс хамаарахгүй байхын тулд орлуулсны дараа $x$-ийн коэффициент хэд байх ёстой вэ?", "If the value does not depend on $x$, what must the coefficient of $x$ be after the substitution?"),
             [f"Eq(expand({S(p)}*x + {k}*({S(m)}*x + {c}) + ({d})), {v})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Устгах арга", "Elimination"),
         ("Тэнцүү дээр тэнцүүг нэмэхэд системийн шийд өөрчлөгдөхгүй.", "Adding equal things to equal things keeps the solution of the system."),
         ("Тэгшитгэлүүдийг нэмэх, хасах үед юу хадгалагдаж, юу алга болохыг ашиглах.", "Use what stays and what disappears when equations are added or subtracted."),
         ("Нэг хувьсагчийн коэффициентыг эсрэг эсвэл тэнцүү болгоод тэгшитгэлүүдийг нэмнэ эсвэл хасна.", "Make the coefficients of one unknown opposite or equal, then add or subtract the equations."))


@C.kind("figure", 1, [((-1, 4), (2, 1)), ((1, 3), (-2, -3)), ((Q(1, 2), -2), (-1, 1))])
def _(p, s):
    c = cross(p, s)
    assert c[0].q == c[1].q == 1
    return P("Зурагт системийн эхний тэгшитгэлийн $p$ шулуун байна. Системийн хоёр тэгшитгэлийг нэмэхэд гарсан тэгшитгэлийн график нь $s$ шулуун. Хоёр дахь тэгшитгэлийн график $q$ зурагт алга. Системийн шийдийг $(x,\\ y)$ хэлбэрээр бичээрэй.", "The figure shows line $p$, the graph of the first equation of a system. Line $s$ is the graph of the equation obtained by adding the two equations. Line $q$, the graph of the second equation, is missing. Write the solution of the system in the form $(x,\\ y)$.",
             pp(c), [(pp((c[1], c[0])), "swap-xy"), (pp((0, s[1])), "one-line", ("Энэ цэг зөвхөн $s$ дээр байна. Шийд $p$ дээр ч байх ёстой.", "This point lies on $s$ only. The solution must lie on $p$ too.")), (pp((0, p[1])), "one-line", ("Энэ цэг зөвхөн $p$ дээр байна. Шийд нийлбэр тэгшитгэлийг ч хангана.", "This point lies on $p$ only. The solution satisfies the sum too."))],
             (f"Системийн шийд хоёр тэгшитгэлийг хангах тул нийлбэрийг нь ч хангана. Иймд $s$ нь $p$ ба $q$-гийн огтлолцох цэгийг дайрна. $p$ ба $s$ нь {pp(c)} цэгт огтлолцоно.", f"The solution satisfies both equations, so it satisfies their sum. Hence $s$ passes through the point where $p$ and $q$ meet. Lines $p$ and $s$ meet at {pp(c)}."),
             ("Хоёр тэгшитгэлийг хангадаг хос тэдгээрийн нийлбэрийг хангах уу?", "Does a pair that satisfies both equations also satisfy their sum?"),
             [on(p, c), on(s, c)], fig=plane(x=(-8, 8), y=(-8, 8), lines=[(*p, "p"), (*s, "s")]) if p[0] == Q(1, 2) else plane(lines=[(*p, "p"), (*s, "s")]))


@C.kind("figure", 2, [((1, -4), (-1, 2), "x"), ((2, 6), (Q(-1, 2), 1), "y"), ((Q(1, 3), 4), (-2, -3), "x")])
def _(p, q, gone):
    c = cross(p, q)
    assert c[0].q == c[1].q == 1 and c[0] != c[1]
    keep = "y" if gone == "x" else "x"
    v, o = (c[1], c[0]) if keep == "y" else (c[0], c[1])
    e = lambda t, z: f"${t} = {rat(z)}$"
    return P(f"Зурагт системийн хоёр шулуун байна. Системийг устгах аргаар бодоход ${gone}$ алга болж, зөвхөн ${keep}$-тэй тэгшитгэл үлдэв. Энэ тэгшитгэлийг хамгийн хялбар хэлбэрээр бичээрэй.".replace(f"${keep}$-тэй", f"${keep}$ агуулсан"), f"The figure shows the two lines of a system. When the system was solved by elimination, ${gone}$ disappeared and an equation with only ${keep}$ was left. Write this equation in its simplest form.",
             e(keep, v), [(e(gone, o), "other-unknown", (f"Энэ нь алга болсон ${gone}$-ийн утга.".replace("$-ийн утга", "$ хувьсагчийн утга"), f"That is the value of ${gone}$, the unknown that disappeared.")), (e(keep, o), "swap-xy", ("Огтлолцох цэгийн хоёр координатыг сольжээ.", "The two coordinates of the crossing point are swapped.")), (e(keep, p[1]), "intercept", ("Энэ тоо нь нэг шулууны $y$ тэнхлэгийг огтлох цэг. Хоёр шулууны огтлолцох цэгийг хараарай.", "That number is where one of the lines crosses the $y$-axis. Look at the point where the two lines meet."))],
             (f"Нэмэх, үржүүлэх үйлдэл шийдийг хадгална. Шулуунууд {pp(c)} цэгт огтлолцох тул үлдсэн тэгшитгэл {e(keep, v)}. График нь энэ цэгийг дайрсан {'хэвтээ' if keep == 'y' else 'босоо'} шулуун.", f"Adding and multiplying keep the solution. The lines meet at {pp(c)}, so the equation that is left is {e(keep, v)}. Its graph is the {'horizontal' if keep == 'y' else 'vertical'} line through this point."),
             ("Үлдсэн тэгшитгэлийг ямар цэг заавал хангах вэ?", "Which point must satisfy the equation that is left?"),
             [on(p, c), on(q, c)], fig=plane(lines=[p, q]))


def bricks(rows, l, s, total):
    """Rows of long and short bricks drawn to scale, the common length written below."""
    pts, objs = {}, []
    k = 12 / float(total)
    for r, row in enumerate(rows):
        x, y = 0.0, -1.5 * r
        for j, c in enumerate(row):
            w = float(l if c == "L" else s) * k
            for q, (a, b) in enumerate(((x, y), (x + w, y), (x + w, y + 1), (x, y + 1))):
                pts[f"{r}_{j}_{q}"] = (a, b)
            objs.append(polygon(*[f"{r}_{j}_{q}" for q in range(4)], **({"fill": True, "color": "accent"} if c == "L" else {})))
            x += w
        assert abs(x - 12) < 1e-9
    y = -1.5 * (len(rows) - 1) - .55
    pts.update({"a": (0, y), "b": (12, y), "a1": (0, y + .2), "a2": (0, y - .2), "b1": (12, y + .2), "b2": (12, y - .2), "t": (6, y - .65)})
    objs += [seg("a", "b"), seg("a1", "a2"), seg("b1", "b2")]
    return both(lambda k_: geo_fig(pts, [*objs, note("t", f"{total} {'см' if k_ == 0 else 'cm'}")], height=130))


@C.kind("figure", 2, [("LSLSSSS", "LLSLLS", 9, 6), ("LLSLLL", "SLSSSLSS", 10, 6), ("SSLSSS", "LLSLL", 12, 9)])
def _(r1, r2, l, s):
    a1, b1, a2, b2 = r1.count("L"), r1.count("S"), r2.count("L"), r2.count("S")
    T = a1 * l + b1 * s
    assert T == a2 * l + b2 * s
    da, db = abs(a1 - a2), abs(b1 - b2)
    return P("Урт (улбар шар) ба богино (цагаан) хоёр төрлийн тоосгоор зурагт үзүүлсэн хоёр эгнээг өржээ. Хоёр эгнээ ижил урттай. Урт тоосгоны урт хэдэн сантиметр вэ?", "The two rows in the figure are made of long (orange) and short (white) bricks. The rows are equally long. How many centimetres long is a long brick?",
             u(l, "см", "cm"), [(u(s, "см", "cm"), "stopped", ("Энэ нь богино тоосгоны урт.", "That is the length of a short brick.")), (u(Q(T, len(r1)), "см", "cm"), "equal", ("Дээд эгнээний бүх тоосгыг ижил урттай гэж үзжээ.", "That treats all bricks of the upper row as equally long.")), (u(l + s, "см", "cm"), "sum", ("Энэ нь урт ба богино тоосгоны нийлбэр урт.", "That is a long and a short brick together."))],
             (f"Урт тоосго $x$ см, богино нь $y$ см байг. ${ex((a1, 'x'), (b1, 'y'))} = {ex((a2, 'x'), (b2, 'y'))}$ тул ${cf(da, 'x')} = {cf(db, 'y')}$. Дээд эгнээнээс ${ex((a1, 'x'), (b1, 'y'))} = {T}$. Эндээс $y = {s}$, $x = {l}$.", f"Let a long brick be $x$ cm and a short one $y$ cm. ${ex((a1, 'x'), (b1, 'y'))} = {ex((a2, 'x'), (b2, 'y'))}$, so ${cf(da, 'x')} = {cf(db, 'y')}$. The upper row gives ${ex((a1, 'x'), (b1, 'y'))} = {T}$. Hence $y = {s}$ and $x = {l}$."),
             ("Хоёр эгнээнээс адил тооны ижил тоосго авч хаяад, үлдсэнийг нь жишээрэй.", "Take away the same bricks from both rows and compare what is left."),
             [f"Eq({a1}*{l}+{b1}*{s}, {T})", f"Eq({a2}*{l}+{b2}*{s}, {T})", f"Ne({a1}*{b2}, {a2}*{b1})"], fig=bricks([r1, r2], l, s, T))


@C.kind("figure", 2, [(7, 3), (8, 5), (9, 4)])
def _(a, b):
    P1, P2 = 4 * a + 2 * b, 2 * a + 4 * b
    f, pts, objs = {}, {}, []
    def rect(i, x, y):
        c = [(x, y), (x + a, y), (x + a, y + b), (x, y + b)]
        pts.update({f"{i}{q}": v for q, v in enumerate(c)})
        objs.append(polygon(*[f"{i}{q}" for q in range(4)]))
    rect("p", 0, 0), rect("q", a, 0)
    g = 2 * a + 3
    rect("r", g, 0), rect("s", g, b)
    pts.update({"n1": (a, -1.6), "n2": (g + a / 2, -1.6)})
    objs += [note("n1", "I"), note("n2", "II")]
    return P(f"Зурагт ижил хоёр тэгш өнцөгтийг хоёр янзаар нийлүүлжээ. I дүрсийн периметр ${P1}$ см, II дүрсийн периметр ${P2}$ см. Нэг тэгш өнцөгтийн талбайг олоорой.", f"In the figure two equal rectangles are joined in two ways. The perimeter of figure I is ${P1}$ cm and the perimeter of figure II is ${P2}$ cm. Find the area of one rectangle.",
             u(a * b, "см²", "cm²"), [(u(2 * a * b, "см²", "cm²"), "two-tiles", ("Энэ нь хоёр тэгш өнцөгтийн нийт талбай.", "That is the area of both rectangles together.")), (u(2 * (a + b), "см²", "cm²"), "perimeter", ("Энэ тоо нэг тэгш өнцөгтийн периметр. Талбайг асуусан.", "This number is the perimeter of one rectangle. The question asks for the area.")), (u(a * a, "см²", "cm²"), "square", ("Уртыг өөрөөр нь үржүүлжээ. Өргөнийг бас олоорой.", "The length was multiplied by itself. Find the width too."))],
             (f"Урт тал $a$, богино тал $b$ байг. Нийлсэн тал периметрт орохгүй: I дүрсэд $4a + 2b = {P1}$, II дүрсэд $2a + 4b = {P2}$. Хоёр дахийг {W(2, 'ins')} үржүүлж эхнийхийг хасвал $6b = {6 * b}$, $b = {b}$, $a = {a}$. Талбай ${a} \\cdot {b} = {a * b}$ см².", f"Let the long side be $a$ and the short side $b$. The joined side is not part of the perimeter: figure I gives $4a + 2b = {P1}$ and figure II gives $2a + 4b = {P2}$. Twice the second minus the first is $6b = {6 * b}$, so $b = {b}$ and $a = {a}$. The area is ${a} \\cdot {b} = {a * b}$ cm²."),
             ("Дүрс бүрийг тойроод урт, богино тал хэдэн удаа таарахыг тоолоорой.", "Go round each figure and count how many long and short sides you meet."),
             [f"Eq(4*{a}+2*{b}, {P1})", f"Eq(2*{a}+4*{b}, {P2})", f"Eq({a}*{b}, {a * b})"], fig=geo_fig(pts, objs, height=150))


@C.kind("reverse", 2, [((1, 4), 23, (2, 6), 32, 10), ((2, 5), 30, (3, 9), 50, 20), ((1, 3), 36, (4, 7), 15, 10)])
def _(i, s, j, t, k):
    A_, B_ = sum(i) - 2, sum(j) - 2
    a, d = solve((2, A_, s), (2, B_, t))
    assert a.q == d.q == 1
    v = a + (k - 1) * d
    return P(f"$a_1, a_2, a_3, \\ldots$ арифметик прогрессийн хувьд $a_{{{i[0]}}} + a_{{{i[1]}}} = {s}$, $a_{{{j[0]}}} + a_{{{j[1]}}} = {t}$. $a_{{{k}}}$ гишүүнийг олоорой.", f"In the arithmetic sequence $a_1, a_2, a_3, \\ldots$ it is known that $a_{{{i[0]}}} + a_{{{i[1]}}} = {s}$ and $a_{{{j[0]}}} + a_{{{j[1]}}} = {t}$. Find the term $a_{{{k}}}$.",
             n(v), [(n(v + d), "one-off", (f"$a_1$-ээс $a_{{{k}}}$ хүртэл ${k - 1}$ алхам бий.", f"From $a_1$ to $a_{{{k}}}$ there are ${k - 1}$ steps.")), (n(v - a), "constant-lost", ("$a_1$-ийг нэмэхээ мартжээ.", "The first term $a_1$ was not added.")), (n(a), "stopped", ("Энэ нь эхний гишүүн.", "That is the first term."))],
             (f"$a_1$ ба ялгавар $d$-гээр бичвэл ${eq(2, A_, s, 'a_1', 'd')}$, ${eq(2, B_, t, 'a_1', 'd')}$. Хасвал ${cf(B_ - A_, 'd')} = {t - s}$, $d = {d}$, $a_1 = {a}$. $a_{{{k}}} = {a} + {k - 1} \\cdot {par(d)} = {v}$.", f"In terms of $a_1$ and the common difference $d$: ${eq(2, A_, s, 'a_1', 'd')}$ and ${eq(2, B_, t, 'a_1', 'd')}$. Subtracting gives ${cf(B_ - A_, 'd')} = {t - s}$, so $d = {d}$ and $a_1 = {a}$. Then $a_{{{k}}} = {a} + {k - 1} \\cdot {par(d)} = {v}$."),
             ("Гишүүн бүрийг $a_1$ ба ялгавар $d$-гээр илэрхийлээрэй.", "Write every term with $a_1$ and the common difference $d$."),
             [f"Eq(({a}+{i[0] - 1}*({d}))+({a}+{i[1] - 1}*({d})), {s})", f"Eq(({a}+{j[0] - 1}*({d}))+({a}+{j[1] - 1}*({d})), {t})", f"Eq({a}+{k - 1}*({d}), {v})"])


@C.kind("reverse", 3, [((4, 3), (1, 3), 1, -12, "x"), ((2, 5), (7, 5), 1, 15, "x"), ((2, 3), (4, 1), 2, 10, "y")])
def _(e, f, k, r, ask):
    # e: = c ; f: = k c + r ; k*e - f removes c and the other unknown
    co = (k * e[0] - f[0], k * e[1] - f[1])
    i = 0 if ask == "x" else 1
    assert co[1 - i] == 0
    v = Q(-r, co[i])
    assert v.q == 1
    rhs = ex((k, "c"), (r, ""))
    ot = "y" if ask == "x" else "x"
    lead = f"{cf(co[i], ask)} = {-r}"
    m = (f"Эхний тэгшитгэлийг {W(k, 'ins')} үржүүлээд хоёр дахийг хасвал" if k > 1 else "Эхний тэгшитгэлээс хоёр дахийг хасвал", f"Multiplying the first equation by ${k}$ and subtracting the second" if k > 1 else "Subtracting the second equation from the first")
    cs = (1, 7, -20)
    chk = []
    for c in cs:
        X, Y_ = solve((*e, c), (*f, k * c + r))
        assert (X, Y_)[i] == v
        chk += [ck(*e, c, X, Y_), ck(*f, k * c + r, X, Y_)]
    return P(f"$c$ тоо мэдэгдэхгүй. ${two(eq(*e, 'c'), eq(*f, rhs))}$ системээс ${ask}$-ийг олоорой.".replace(f"${ask}$-ийг", f"${ask}$-{'ийг' if ask == 'x' else 'ийг'}"), f"The number $c$ is not known. Find ${ask}$ from the system ${two(eq(*e, 'c'), eq(*f, rhs))}$.",
             n(v), [(n(-v), "sign", ("Хасахдаа тэмдгээ алджээ.", "A sign was lost in the subtraction.")), (n(-r), "divide", (f"${ask}$-ийн коэффициентод хуваагаагүй байна.", f"It still has to be divided by the coefficient of ${ask}$.")), (n(Q(-r, k * e[i] + f[i])), "added", (f"${ask}$-ийн коэффициентуудыг нэмжээ. Баруун талыг хассан бол зүүн талыг бас хасна.", f"The coefficients of ${ask}$ were added. If the right sides are subtracted, so are the left sides.")), (n(v + 1), "arith")],
             (f"{m[0]} $c$ ба ${ot}$ хоёулаа алга болно: ${lead}$. Иймд ${ask} = {v}$.", f"{m[1]} removes both $c$ and ${ot}$: ${lead}$. So ${ask} = {v}$."),
             (f"$c$ ба ${ot}$-ийг зэрэг устгаж болох уу?", f"Can $c$ and ${ot}$ be eliminated at the same time?"), chk)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хэдэн шийдтэй вэ?", "How many solutions?"),
         ("Систем нэг шийдтэй, шийдгүй, эсвэл төгсгөлгүй олон шийдтэй байна.", "A system has one solution, none, or infinitely many."),
         ("Шийдийн тоог шулуунуудын байрлал ба бодлогын утгатай холбох.", "Link the number of solutions to the position of the lines and to the story."),
         ("Эхлээд налалтыг, дараа нь $y$ тэнхлэгийг огтлох цэгийг жишнэ.", "Compare the slopes first, then the points on the $y$-axis."))


@D.kind("reverse", 1, [((1, 5), (4, 11), 10), ((-2, 7), (2, -1), 5), ((3, 4), (9, 6), 0)])
def _(p, q, x):
    m = Q(q[1] - p[1], q[0] - p[0])
    y = p[1] + m * (x - p[0])
    assert y.q == 1
    step = q[1] + (q[1] - p[1]) if x > q[0] else p[1] - (q[1] - p[1])
    return P(f"Хоёр шугаман тэгшитгэлийн систем {pp(p)} ба {pp(q)} гэсэн хоёр өөр шийдтэй. Энэ системийн $x = {x}$ байх шийдийг $(x,\\ y)$ хэлбэрээр бичээрэй.", f"A system of two linear equations has the two different solutions {pp(p)} and {pp(q)}. Write the solution of this system with $x = {x}$ in the form $(x,\\ y)$.",
             pp((x, y)), [(pp((x, step)), "unequal-step", ("$y$-ийг өмнөх шиг нэг алхмаар өөрчилжээ. $x$ энд өөр хэмжээгээр өөрчлөгдсөн.", "The $y$ was changed by the same step as before, but $x$ changes by a different amount here.")), (pp((x, p[1] - m * (x - p[0]))), "slope-sign", ("Налалтын тэмдэг буруу.", "The sign of the slope is wrong.")), (pp((x, m * x)), "intercept-lost", ("Шулууныг $(0,\\ 0)$ цэгийг дайрна гэж үзжээ.", "That treats the line as if it passed through $(0,\\ 0)$."))],
             (f"Хоёр шийдтэй бол тэгшитгэлүүд нэг шулууныг илэрхийлнэ. Налалт ${F(f'{q[1]} - {par(p[1])}', f'{q[0]} - {par(p[0])}')} = {rat(m)}$, шулуун ${Y(m, p[1] - m * p[0])}$. $x = {x}$ үед $y = {y}$.", f"With two solutions, both equations give one and the same line. Its slope is ${F(f'{q[1]} - {par(p[1])}', f'{q[0]} - {par(p[0])}')} = {rat(m)}$ and its equation is ${Y(m, p[1] - m * p[0])}$. At $x = {x}$, $y = {y}$."),
             ("Хоёр шулуун хоёр ерөнхий цэгтэй бол тэд хэрхэн байрлах вэ?", "How do two lines lie if they have two points in common?"),
             [on((m, p[1] - m * p[0]), z) for z in (p, q, (x, y))])


ITEMS = [(("хуушуур", "meat pastry", "meat pastries"), ("цай", "tea", "teas")), (("дэвтэр", "notebook", "notebooks"), ("үзэг", "pen", "pens")), (("шоколад", "chocolate bar", "chocolate bars"), ("ус", "bottle of water", "bottles of water"))]


@D.kind("figure", 2, [(0, [(2, 3), (4, 6), (6, 9), (5, 4)], 2500, 900), (1, [(3, 1), (6, 2), (4, 3), (9, 3)], 1200, 700), (2, [(4, 2), (2, 1), (6, 3), (3, 5)], 3500, 1200)])
def _(i, rows, a, b):
    A_, B_ = ITEMS[i]
    tot = [p * a + q * b for p, q in rows]
    new = [j for j, (p, q) in enumerate(rows) if p * rows[0][1] != q * rows[0][0]]
    assert len(new) == 1
    j = new[0]
    p, q = rows[j]
    T = lambda k: table([("Захиалга", "Order")[k], (A_[0].capitalize(), A_[2].capitalize())[k], (B_[0].capitalize(), B_[2].capitalize())[k], ("Нийт (₮)", "Total (₮)")[k]], [[f"${m + 1}$", f"${r[0]}$", f"${r[1]}$", f"${big(t)}$"] for m, (r, t) in enumerate(zip(rows, tot))])
    c = lambda v: u(big(v), "₮", "₮")
    d, e = solve((rows[0][0], rows[0][1], tot[0]), (p, q, tot[j]))
    assert (d, e) == (a, b)
    return P(f"Хүснэгтэд дөрвөн захиалгын ширхэг ба нийт үнийг бичжээ.{T(0)}Нэг {B_[0]} хэдэн төгрөг вэ?", f"The table gives the numbers of items and the totals of four orders.{T(1)}How many tugriks does one {B_[1]} cost?",
             c(b), [(c(a), "other", (f"Энэ нь нэг {A_[0]}ны үнэ.".replace("хуушуурны", "хуушуурын").replace("дэвтэрны", "дэвтрийн").replace("шоколадны", "шоколадны"), f"That is the price of one {A_[1]}.")), (c(a + b), "sum", ("Энэ нь хоёр барааны нэг нэгийн нийлбэр үнэ.", "That is the price of one of each.")), (c(b + 100), "arith")],
             (f"$1$-р захиалгыг тоогоор үржүүлэхэд гардаг захиалга шинэ мэдээлэл өгөхгүй. Зөвхөн {W(j + 1, 'gen').replace('-ын', '-р').replace('-ийн', '-р').replace('-н', '-р')} захиалга өөр. Нэг {A_[0]} $x$ төгрөг, нэг {B_[0]} $y$ төгрөг гэе. ${two(eq(*rows[0], '%s' % big(tot[0])), eq(p, q, '%s' % big(tot[j])))}$ системээс $x = {a}$, $y = {b}$.", f"Orders that are multiples of order $1$ bring nothing new. Only order ${j + 1}$ is different. Let one {A_[1]} cost $x$ and one {B_[1]} $y$ tugriks. The system ${two(eq(*rows[0], '%s' % big(tot[0])), eq(p, q, '%s' % big(tot[j])))}$ gives $x = {a}$, $y = {b}$."),
             ("$1$-р захиалгатай хамт аль захиалга шинэ тэгшитгэл өгөх вэ?", "Together with order $1$, which order gives a new equation?"),
             [f"Eq({r[0]}*{a}+{r[1]}*{b}, {t})" for r, t in zip(rows, tot)] + [f"Ne({rows[0][0]}*{q}, {rows[0][1]}*{p})"])


CLAIMS = [
    (("Хоёр шугаман тэгшитгэлийн систем нэг шийдтэй бол тэр шийд нь хоёр тэгшитгэлийг нэмэхэд гарсан тэгшитгэлийг ч хангана.", "If a system of two linear equations has one solution, that solution also satisfies the equation obtained by adding the two equations."), ALWAYS,
     [("Тэнцүү дээр тэнцүүг нэмэхэд тэнцүү хэвээр үлдэнэ. Хангахгүй жишээ олдохгүй.", "Equal things added to equal things stay equal. No example fails."), ("$x + y = 5$, $x - y = 1$ системийг бодоод нийлбэрийг нь шалгаарай.", "Solve $x + y = 5$, $x - y = 1$ and test the sum.")],
     ("Шийдийг орлуулахад $A = B$ ба $C = D$ үнэн бол $A + C = B + D$ ч үнэн.", "If the solution makes $A = B$ and $C = D$ true, then $A + C = B + D$ is true as well."),
     ("Тэнцүү хоёр тоон дээр тэнцүү тоо нэмбэл юу гарах вэ?", "What happens when equal numbers are added to equal numbers?"), ["Eq(solve([x+y-5, x-y-1], [x, y])[x]*2, 6)"]),
    (("Системийн бүх коэффициент ба баруун талын тоонууд эерэг бөгөөд нэг шийдтэй бол шийдийн $x$, $y$ хоёулаа эерэг байна.", "If all coefficients and right sides of a system are positive and it has one solution, then $x$ and $y$ in the solution are both positive."), SOME,
     [("$x + y = 5$, $x + 2y = 20$ системийг бодоод үзээрэй.", "Solve the system $x + y = 5$, $x + 2y = 20$ and see."), ("$x + y = 5$, $x + 2y = 8$ системийг бодоод үзээрэй.", "Solve the system $x + y = 5$, $x + 2y = 8$ and see.")],
     ("$x + y = 5$, $x + 2y = 8$ системийн шийд $(2,\\ 3)$. Харин $x + y = 5$, $x + 2y = 20$ системийн шийд $(-10,\\ 15)$.", "The system $x + y = 5$, $x + 2y = 8$ has the solution $(2,\\ 3)$. But $x + y = 5$, $x + 2y = 20$ has the solution $(-10,\\ 15)$."),
     ("Баруун талын нэг тоог их болгож үзээрэй.", "Try making one of the right sides large."), ["Eq(2+3, 5)", "Eq(2+2*3, 8)", "Eq(-10+15, 5)", "Eq(-10+2*15, 20)"]),
    (("Хоёр шугаман тэгшитгэлийн систем яг хоёр шийдтэй байна.", "A system of two linear equations has exactly two solutions."), NEVER,
     [("Хоёр шулуун хоёр ерөнхий цэгтэй бол давхцана. Тэгвэл шийд хоёроос олон.", "Two lines with two points in common are the same line. Then there are more than two solutions."), ("Хоёр шулууныг яг хоёр цэгт огтлолцуулж зурах гээд үзээрэй.", "Try to draw two lines that meet at exactly two points.")],
     ("Хоёр өөр цэгийг дайрсан шулуун цорын ганц. Хоёр шийдтэй бол хоёр шулуун давхцаж, төгсгөлгүй олон шийд гарна.", "Only one line passes through two different points. With two solutions the lines coincide, and there are infinitely many solutions."),
     ("Хоёр өөр цэгийг дайрсан хэдэн шулуун байдаг вэ?", "How many lines pass through two given points?"), ["Eq(expand((m*x+b)-(m*x+b)), 0)"]),
]


@D.kind("explain", 2, [0, 1, 2])
def _(i):
    st, k, w3, why, hint, c = CLAIMS[i]
    return P(f"Өгүүлбэр хэр олонтаа үнэн бэ? «{st[0]}»" + THREE[0], f"How often is this statement true? “{st[1]}”" + THREE[1], k, claim(k, w3), why, hint, c)


@D.kind("modelling", 2, [(15, 4, 2, True, 0), (12, 3, 2, True, 1), (10, 10, 6, False, 2)])
def _(N, a, b, each, i):
    vals = {a * x + b * (N - x) for x in range(N + 1) if not each or 0 < x < N}
    A_ = len(vals)
    lo, hi = min(vals), max(vals)
    st = [(f"Хашаанд хонь, тахиа нийлээд ${N}$ байна. Хоёр төрлөөс дор хаяж нэг нэг бий. Нийт хөлийн тоо хэдэн өөр утга авч чадах вэ?", f"A yard holds ${N}$ animals, sheep and hens, with at least one of each kind. How many different values can the total number of legs take?"),
          (f"Дэлгүүрт хоёр ба гурван дугуйтай унадаг дугуй нийлээд ${N}$ байна. Хоёр төрлөөс дор хаяж нэг нэг бий. Нийт дугуйны тоо хэдэн өөр утга авч чадах вэ?".replace("Нийт дугуйны", "Тэдгээрийн нийт дугуйны"), f"A shop has ${N}$ bikes with two or three wheels, with at least one of each kind. How many different values can the total number of wheels take?"),
          (f"Өндгийг ${b}$ эсвэл ${a}$ өндөгтэй хайрцгаар зардаг. Нэг хүн ${N}$ хайрцаг авав, бүгд ижил байж ч болно. Авсан өндөгний тоо хэдэн өөр утга авч чадах вэ?".replace("Өндгийг", "Дэлгүүрт өндгийг"), f"Eggs are sold in boxes of ${b}$ or ${a}$. Someone buys ${N}$ boxes, which may all be of one kind. How many different values can the number of eggs take?")][i]
    span = hi - lo + 1
    nm = [(("Хонь", "тахиа"), ("sheep", "hens")), (("Гурван дугуйтай нь", "хоёр дугуйтай нь"), ("bikes with three wheels", "with two wheels")), ((f"${a}$ өндөгтэй хайрцаг", f"${b}$ өндөгтэй нь"), (f"boxes of ${a}$ eggs", f"boxes of ${b}$"))][i]
    if each:
        wr = [(n(N), "one-extreme", ("Нэг төрөл огт байхгүй хоёр тохиолдлын нэгийг нь л хассан байна.", "Only one of the two cases with a kind missing was left out.")), (n(N + 1), "extremes", ("Дор хаяж нэг нэг байх нөхцөлийг орхижээ.", "The condition of at least one of each kind was left out."))]
    else:
        wr = [(n(N), "one-off", (f"$0$-ээс ${N}$ хүртэл тоолоход ${N + 1}$ боломж гарна.", f"Counting from $0$ to ${N}$ gives ${N + 1}$ possibilities.")), (n(N - 1), "extremes", ("Бүх хайрцаг ижил байж болно. Хоёр захын тохиолдлыг бас тоолно.", "All boxes may be of one kind. Count the two extreme cases too."))]
    wr += [(n(span), "every-number", (f"Завсрын бүх тоог тоолжээ. Нийт тоо {W(a - b, 'ins')} алхана.", f"That counts every number in between. The total goes up in steps of ${a - b}$.")), (n(A_ + 3), "arith", ("Боломжуудыг жагсааж дахин тоолоорой.", "List the possibilities and count again."))]
    r = ("1", str(N - 1)) if each else ("0", str(N))
    return P(st[0], st[1], n(A_), wr,
             (f"{nm[0][0]} $x$, {nm[0][1]} $y$ гэвэл $x + y = {N}$, ${a}x + {cf(b, 'y')}$ нь асуусан тоо. $y = {N} - x$-ийг орлуулбал ${ex((a - b, 'x'), (b * N, ''))}$. $x$ нь ${r[0]}$-ээс ${r[1]}$ хүртэлх бүхэл тоо, утга бүр өөр тоо өгнө: ${A_}$.".replace("$-ийг орлуулбал", "$ гэж орлуулбал").replace("$1$-ээс", "$1$-ээс"),
              f"Let there be $x$ {nm[1][0]} and $y$ {nm[1][1]}. Then $x + y = {N}$ and the total asked about is ${a}x + {cf(b, 'y')}$. With $y = {N} - x$ it becomes ${ex((a - b, 'x'), (b * N, ''))}$. Here $x$ is a whole number from ${r[0]}$ to ${r[1]}$, and each value gives a different total: ${A_}$."),
             ("Нийт тоог нэг төрлийн тоогоор илэрхийлээрэй.", "Write the total in terms of the number of one kind."),
             [f"Eq({A_}, {'%d - 1' % N if each else '%d + 1' % N})", f"Eq(({hi}-{lo})/{a - b} + 1, {A_})"])


@D.kind("reverse", 3, [((2, 3), (4, -2), 5), ((-3, 1), (6, 2), 4), ((Q(1, 2), -2), (1, -2), 3)])
def _(l, co, g):
    m, b = Q(l[0]), Q(l[1])
    p, q = co
    assert Q(-p, q) == m
    cs = sorted(q * (b + s * g) for s in (1, -1))
    ls = lambda v: ", ".join(f"$c = {rat(z)}$" for z in v)
    assert all(z.q == 1 for z in cs)
    v2 = sorted([b + g, b - g])
    k = Q(1, q)
    return P(f"${Y(m, b)}$ ба ${eq(p, q, 'c')}$ шулуунууд параллель. $x$-ийн утга бүрд нэг шулуун нөгөөгөөсөө яг ${g}$ нэгж дээгүүр байна. $c$-ийн бүх боломжит утгыг олоорой.", f"The lines ${Y(m, b)}$ and ${eq(p, q, 'c')}$ are parallel. For every $x$ one line is exactly ${g}$ units above the other. Find all possible values of $c$.",
             ls(cs), [(ls([cs[0]]), "one-of-two", ("Хоёр дахь шулуун эхнийхээс дээгүүр ч, доогуур ч байж болно.", "The second line may lie above or below the first.")), (ls(v2), "not-solved", ("Эдгээр нь $y$ тэнхлэгийг огтлох утгууд. $c$ тоо $y$-ийн коэффициентоор үржигдсэн байна.", "Those are the values on the $y$-axis. The number $c$ is multiplied by the coefficient of $y$.")), (ls(sorted(-z for z in cs)), "sign", ("$c$-ийн тэмдэг эсрэг байна. $x = 0$ үед $y$-ийг олж шалгаарай.", "The sign of $c$ is the opposite. Check with $y$ at $x = 0$."))],
             (f"$x = 0$ үед эхний шулуун $y = {rat(b)}$ өндөрт, хоёр дахь нь $y = {rat(b + g)}$ эсвэл $y = {rat(b - g)}$ өндөрт байна. ${eq(0, q, 'c')}$ тул $c = {rat(q)} \\cdot {par(b + g)} = {rat(q * (b + g))}$ эсвэл $c = {rat(q)} \\cdot {par(b - g)} = {rat(q * (b - g))}$.", f"At $x = 0$ the first line is at $y = {rat(b)}$ and the second at $y = {rat(b + g)}$ or $y = {rat(b - g)}$. There ${eq(0, q, 'c')}$, so $c = {rat(q)} \\cdot {par(b + g)} = {rat(q * (b + g))}$ or $c = {rat(q)} \\cdot {par(b - g)} = {rat(q * (b - g))}$."),
             ("$x = 0$ үед хоёр шулуун ямар өндөрт байх вэ?", "At what heights are the two lines when $x = 0$?"),
             [f"Eq(expand(({S(z)} - ({p})*x)/({q}) - ({S(m)}*x + {S(b)})), {s})" for z, s in ((q * (b + g), g), (q * (b - g), -g))])


@D.kind("reverse", 3, [((2, 1), (-1, 4)), ((3, -4), (-2, 6)), ((1, 6), (-3, -2))])
def _(p, q):
    c = cross(p, q)
    k3 = c[1] / c[0]
    ks = sorted([Q(p[0]), Q(q[0]), k3])
    assert len(set(ks)) == 3 and k3.q == 1
    ls = lambda v: ", ".join(f"$k = {rat(z)}$" for z in v)
    pr = sorted([p[0], q[0]])
    return P(f"$k$-ийн зарим утганд ${Y(*p)}$, ${Y(*q)}$, $y = kx$ гэсэн гурван шулуун гурвалжин үүсгэхгүй. Ийм $k$-ийн бүх утгыг олоорой.", f"For some values of $k$ the three lines ${Y(*p)}$, ${Y(*q)}$ and $y = kx$ do not form a triangle. Find all these values of $k$.",
             ls(ks), [(ls(pr), "concurrent", ("Параллель тохиолдлуудыг л авчээ. Гурван шулуун нэг цэгийг дайрвал бас гурвалжин үүсэхгүй.", "Those are only the parallel cases. There is no triangle either when all three lines pass through one point.")), (ls([k3]), "parallel", ("Нэг цэгийг дайрах тохиолдлыг л авчээ. Хоёр шулуун параллель бол бас гурвалжин үүсэхгүй.", "That is only the case of one common point. There is no triangle either when two lines are parallel.")), (ls(sorted([*pr, -k3])), "sign", ("Нэг утгын тэмдэг буруу. Эхний хоёр шулууны огтлолцох цэгийг $y = kx$-д орлуулаарай.".replace("$y = kx$-д", "$y = kx$ тэгшитгэлд"), "One value has the wrong sign. Put the point where the first two lines meet into $y = kx$."))],
             (f"$y = kx$ эхний хоёр шулуунтай параллель бол $k = {p[0]}$ эсвэл $k = {q[0]}$. Мөн гурван шулуун нэг цэгт огтлолцож болно: эхний хоёр нь {pp(c)} цэгт огтлолцох тул ${rat(c[1])} = k \\cdot {par(c[0])}$, $k = {k3}$.", f"The line $y = kx$ is parallel to one of the others when $k = {p[0]}$ or $k = {q[0]}$. The three lines may also meet at one point: the first two meet at {pp(c)}, so ${rat(c[1])} = k \\cdot {par(c[0])}$ and $k = {k3}$."),
             ("Гурван шулуун ямар ямар байрлалд гурвалжин үүсгэхгүй вэ? Хоёр төрлийн байрлал бий.", "In what positions do three lines form no triangle? There are two kinds."),
             [on(p, c), on(q, c), f"Eq({k3}*{S(c[0])}, {S(c[1])})", f"Ne({p[0]}, {q[0]})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Зураг ба өгүүлбэрт нуугдсан систем", "Systems hidden in figures and stories"),
         ("Хоёр үл мэдэгдэгчээ нэрлээд, хоёр өөр нөхцөлөөс хоёр тэгшитгэл бичнэ.", "Name the two unknowns and write two equations from two different facts."),
         ("Өнцөг, дүрс, график, хувь, хугацааны нөхцөлийг систем болгож бодох.", "Turn facts about angles, patterns, graphs, percents and time into a system and solve it."),
         ("Хариугаа тэгшитгэлд биш, анхны нөхцөлд нь буцааж шалгана.", "Check the answer in the original facts, not only in the equations."))


@E.kind("figure", 1, [((2, 1), (1, 3), 100, "opp"), ((3, 1), (1, 2), 110, "wide"), ((2, 3), (1, 1), 55, "wide")])
def _(e, f, g, how):
    from math import cos, radians, sin
    # how "opp": both expressions name the narrow angle, g is the wide one. "wide": e names the wide angle, f the narrow one.
    if how == "opp":
        r1 = r2 = 180 - g
        wide = g
    else:
        wide = max(g, 180 - g)
        r1, r2 = wide, 180 - wide
    x, y = solve((*e, r1), (*f, r2))
    assert x.q == y.q == 1 and x > 0 and y > 0
    nar = 180 - wide
    h = radians(nar / 2)
    R = 5
    pts = {"O": (0, 0), "A": (R * cos(h), R * sin(h)), "B": (-R * cos(h), -R * sin(h)), "C": (R * cos(h), -R * sin(h)), "D": (-R * cos(h), R * sin(h)), "R": (3.1, 0), "L": (-3.1, 0), "T": (0, 1.75), "U": (0, -1.75)}
    lab = lambda c: f"({ex((c[0], 'x'), (c[1], 'y'))})°"
    objs = [seg("A", "B"), seg("C", "D"), ang("O", "C", "A", radius=18), ang("O", "D", "B", radius=18), ang("O", "A", "D", radius=12), ang("O", "B", "C", radius=12)]
    if how == "opp":
        objs += [note("R", lab(e)), note("L", lab(f)), note("T", f"{g}°")]
        xx, yy = solve((*e, g), (*f, g))
        why = (f"Босоо өнцгүүд тэнцүү, хамар өнцгийн нийлбэр $180^\\circ$. Иймд хоёр өнцөг тус бүр $180^\\circ - {g}^\\circ = {r1}^\\circ$", f"Vertical angles are equal and adjacent angles add to $180^\\circ$. So both angles are $180^\\circ - {g}^\\circ = {r1}^\\circ$")
    else:
        objs += [note("T", lab(e)), note("R", lab(f))]
        objs += [note("U", f"{g}°")] if g == wide else [note("L", f"{g}°")]
        xx, yy = solve((*e, g), (*f, g))
        why = (f"Босоо өнцгүүд тэнцүү, хамар өнцгийн нийлбэр $180^\\circ$. Иймд хоёр өнцөг ${r1}^\\circ$ ба ${r2}^\\circ$", f"Vertical angles are equal and adjacent angles add to $180^\\circ$. So the two angles are ${r1}^\\circ$ and ${r2}^\\circ$")
    return P("Зурагт хоёр шулуун огтлолцож, гурван өнцгийг тэмдэглэжээ. $(x,\\ y)$ хосыг олоорой.", "Two lines cross in the figure, and three of the angles are marked. Find the pair $(x,\\ y)$.",
             pp((x, y)), [(pp((xx, yy)), "adjacent-equal", (f"Хоёр илэрхийллийг хоёуланг нь {W(g, 'com')} тэнцүү гэж авчээ. Хамар өнцгүүдийн нийлбэр $180^\\circ$.", f"Both expressions were set equal to ${g}$. Adjacent angles add to $180^\\circ$.")), (pp((y, x)), "swap-xy"), (pp((x + 10, y - 10 * Q(e[0], e[1]))), "one-equation", ("Энэ хос нэг өнцөгт л таарна. Нөгөө өнцгийг бас шалгаарай.", "This pair fits one angle only. Check the other angle too."))],
             (f"{why[0]}: ${eq(*e, r1)}$, ${eq(*f, r2)}$. Системээс $x = {x}$, $y = {y}$.", f"{why[1]}: ${eq(*e, r1)}$ and ${eq(*f, r2)}$. The system gives $x = {x}$, $y = {y}$."),
             ("Аль өнцгүүд тэнцүү, алиных нь нийлбэр $180^\\circ$ вэ?", "Which angles are equal, and which add to $180^\\circ$?"),
             [ck(*e, r1, x, y), ck(*f, r2, x, y)], fig=geo_fig(pts, objs, height=170))


def growing(rows, m=3):
    """Tile patterns: rows = [(name, base, width)]; figure k has a base row of `base` tiles and k rows of `width` above it."""
    pts, objs, top = {}, [], 0.0
    ln = iter(range(10 ** 6))

    def line(a, b):
        i = next(ln)
        pts[f"a{i}"], pts[f"b{i}"] = a, b
        objs.append(seg(f"a{i}", f"b{i}"))
    for r, (nm, base, w) in enumerate(rows):
        y0 = -(m + 3.4) * r
        x0 = 0.0
        for k in range(1, m + 1):
            line((x0, y0), (x0 + base, y0)), line((x0, y0 + 1), (x0 + max(base, w), y0 + 1))
            for i in range(base + 1):
                line((x0 + i, y0), (x0 + i, y0 + 1))
            for j in range(2, k + 2):
                line((x0, y0 + j), (x0 + w, y0 + j))
            for i in range(w + 1):
                line((x0 + i, y0 + 1), (x0 + i, y0 + 1 + k))
            pts[f"n{r}{k}"] = (x0 + base / 2, y0 - 1.0)
            objs.append(note(f"n{r}{k}", str(k)))
            x0 += base + 1.6
        pts[f"q{r}"] = (-1.6, y0 + 1.2)
        objs.append(note(f"q{r}", nm))
    return geo_fig(pts, objs, height=210)


@E.kind("figure", 2, [((11, 1), (3, 3)), ((10, 3), (4, 4)), ((9, 1), (2, 2))])
def _(p, q):
    N = Q(p[0] - q[0], q[1] - p[1])
    assert N.q == 1 and N > 3
    T = p[0] + p[1] * N
    f = lambda c: ex((c[1], "n"), (c[0], ""))
    return P("Хавтангаар $P$, $Q$ хоёр хээ хийжээ. Зурагт хээ тус бүрийн $1$, $2$, $3$ дугаартай дүрс байна. Хээнүүд ингэж өссөөр байвал хэд дүгээр дүрсэд хоёр хээний хавтангийн тоо тэнцэх вэ?", "Two patterns $P$ and $Q$ are made of tiles. The figure shows figures number $1$, $2$ and $3$ of each. The patterns keep growing in the same way. For what figure number do both patterns have the same number of tiles?",
             n(N), [(n(T), "stopped", ("Энэ нь хавтангийн тоо. Дүрсийн дугаарыг асуусан.", "That is the number of tiles. The question asks for the figure number.")), (n(N - 1), "from-first", ("Энэ нь $1$-р дүрсээс хойших алхмын тоо. Дүрсийн дугаар үүнээс нэгээр их.", "That is the number of steps after figure $1$. The figure number is one more.")), (n(Q(p[0] - q[0], q[1] + p[1])), "added", ("Өсөлтүүдийг нэмжээ. Ялгаа нь өсөлтүүдийн зөрүүгээр хаагдана.", "The growths were added. The gap closes by their difference.")), (n(N + 1), "arith", ("Энэ дүрсэнд $Q$ нь $P$-ээс олон хавтантай болсон байна.", "In this figure $Q$ already has more tiles than $P$."))],
             (f"$n$ дугаартай дүрсэнд $P$ нь ${f(p)}$, $Q$ нь ${f(q)}$ хавтантай. ${f(p)} = {f(q)}$ тэгшитгэлээс $n = {N}$, хавтан ${T}$.", f"Figure $n$ has ${f(p)}$ tiles in $P$ and ${f(q)}$ in $Q$. From ${f(p)} = {f(q)}$ we get $n = {N}$, with ${T}$ tiles."),
             ("Дүрс бүрд аль хэсэг нь өөрчлөгдөхгүй, аль нь өсөж байна вэ?", "In each pattern, which part stays the same and which part grows?"),
             [f"Eq({p[1]}*{N}+{p[0]}, {T})", f"Eq({q[1]}*{N}+{q[0]}, {T})"], fig=growing([("P", *p), ("Q", *q)]))


@E.kind("figure", 2, [(5, 30, 1, 20, Q(1, 4), 5), (4, 33, Q(3, 2), 35, Q(1, 2), 5), (6, 24, 2, 36, Q(1, 2), 4)])
def _(v1, v2, T, D_, xs, ys):
    T = Q(T)
    t = Q(v2 * T - D_, v2 - v1)
    assert 0 < t < T and (60 * t).q == 1 and v1 * t + v2 * (T - t) == D_
    M = lambda q: u(60 * q, "минут", "minutes")
    x1, y1 = float(T + xs), D_ + ys
    fig = both(lambda k: plane(x=(0, x1), y=(0, y1), data=True, xStep=float(xs), yStep=ys, xLabel=("Хугацаа (цаг)", "Time (hours)")[k], yLabel=("Зам (км)", "Distance (km)")[k], points=[(0, 0), (float(T), D_)]))
    dec_ = Q(int(100 * t), 1) if (100 * t).q == 1 else 100 * t
    wd = (f"Цагийг минутад буруу шилжүүлжээ. $1$ цаг нь $60$ минут.", "The hours were turned into minutes wrongly. One hour is $60$ minutes.")
    return P(f"Нэг хүн эхлээд ${v1}$ км/ц хурдтай алхаж, дараа нь ${v2}$ км/ц хурдтай автобусаар явжээ. Зурагт замын графикийн зөвхөн эхний ба сүүлийн цэгийг үзүүлэв. Тэр хэдэн минут алхсан бэ?", f"A person first walked at ${v1}$ km/h and then rode a bus at ${v2}$ km/h. The figure shows only the first and the last point of the graph of the trip. For how many minutes did the person walk?",
             M(t), [(M(T - t), "other", ("Энэ нь автобусаар явсан хугацаа.", "That is the time on the bus.")), (M(T / 2), "half", ("Хугацааны хагас бүрд тэнцүү хуваажээ. Тэгвэл нийт зам графиктай таарахгүй.".replace("Хугацааны хагас бүрд тэнцүү хуваажээ", "Нийт хугацааг тэнцүү хоёр хуваажээ"), "The total time was split into two equal parts. Then the distance does not fit the graph.")), *([(u(100 * t, "минут", "minutes"), "units", wd)] if (100 * t).q == 1 else []), (M(T), "stopped", ("Энэ нь бүх замд зарцуулсан хугацаа.", "That is the time of the whole trip."))],
             (f"Алхсан хугацааг $x$ цаг, автобусныхыг $y$ цаг гэе. Графикаас $x + y = {rat(T)}$, ${v1}x + {v2}y = {D_}$. Эндээс $x = {rat(t)}$ цаг, өөрөөр хэлбэл ${rat(60 * t)}$ минут.", f"Let the walk take $x$ hours and the bus ride $y$ hours. The graph gives $x + y = {rat(T)}$ and ${v1}x + {v2}y = {D_}$. Hence $x = {rat(t)}$ hours, which is ${rat(60 * t)}$ minutes."),
             ("Графикийн сүүлийн цэг нийт хугацаа ба нийт замыг хэлнэ.", "The last point of the graph tells the total time and the total distance."),
             [f"Eq({S(t)} + {S(T - t)}, {S(T)})", f"Eq({v1}*{S(t)} + {v2}*{S(T - t)}, {D_})"], fig=fig)


@E.kind("figure", 2, [((-4, 100), (8, 20)), ((-4, 120), (6, 40)), ((-2, 90), (6, 30))])
def _(p, q):
    c = Q(p[1] - q[1], q[0] - p[0])
    N = floor(c) + 1
    assert all((at(l, 0) % 10 == 0 and at(l, 5) % 10 == 0) for l in (p, q))
    hi = max(p[1], q[1]) + 10
    fig = both(lambda k: plane(x=(0, 5), y=(0, hi), data=True, xStep=1, yStep=10, xLabel=("Сар", "Month")[k], yLabel=("Зарагдсан ном", "Books sold")[k], paths=[[(0, at(p, 0)), (5, at(p, 5))], [(0, at(q, 0)), (5, at(q, 5))]], blue=[1], points=[z for z in ((0, p[1]), (5, at(p, 5)), (0, q[1]), (5, at(q, 5)))]))
    fig = tuple({**f_, "plane": {**f_["plane"], "paths": [[[float(a), float(b)] for a, b in h] for h in f_["plane"]["paths"]], "points": [[float(a), float(b)] for a, b in f_["plane"]["points"]]}} for f_ in fig)
    only = floor(Q(p[1] - q[1], q[0])) + 1
    eqw = c.q == 1
    return P("Зурагт цаасан номын (улбар шар, эхэндээ дээгүүр) ба цахим номын (цэнхэр) сарын борлуулалтын графикийг үзүүлжээ. Борлуулалт цаашид энэ хурдаараа өөрчлөгдвөл аль дугаартай сараас эхлэн цахим ном цаасан номоос олон зарагдах вэ?".replace("аль дугаартай", "хэд дүгээр"), "The figure shows the graphs of the monthly sales of paper books (orange, higher at first) and e-books (blue). If each of them goes on changing at its own steady rate, what is the number of the first month in which more e-books than paper books are sold?",
             n(N), [(n(N - 1), "not-yet", ("Энэ сард цахим ном цаасан номоос олон болоогүй байна.", "In this month e-books are not yet ahead of paper books.")), (n(N + 1), "late", ("Үүнээс өмнөх сард аль хэдийн олон болсон байна.", "E-books are already ahead in the month before.")), (n(only), "one-line", ("Цаасан номын борлуулалт буурч байгааг тооцоогүй байна.", "This leaves out that the sales of paper books are falling.")), (n(q[0] * N + q[1]), "stopped", ("Энэ нь номын тоо. Сарын дугаарыг асуусан.", "That is a number of books. The question asks for a month."))],
             (f"$x$ сарын дугаар бол цаасан ном ${Y(*p)}$, цахим ном ${Y(*q)}$. ${lin(*q)} > {lin(*p)}$, эндээс $x > {rat(c)}$. {'Яг тэнцэх сар тооцогдохгүй. ' if eqw else ''}Хамгийн бага бүхэл утга ${N}$.", f"With $x$ for the month, paper books follow ${Y(*p)}$ and e-books ${Y(*q)}$. ${lin(*q)} > {lin(*p)}$ gives $x > {rat(c)}$. {'The month of equal sales does not count. ' if eqw else ''}The least whole value is ${N}$."),
             ("Шулуун бүрийн эхлэл ба нэг сарын өөрчлөлтийг төгсгөлийн цэгүүдээс нь олоорой.", "Find the start and the monthly change of each line from its two marked points."),
             [f"{q[0]}*{N}+{q[1]} > {p[0]}*{N}+{p[1]}", f"{q[0]}*{N - 1}+{q[1]} <= {p[0]}*{N - 1}+{p[1]}"], fig=fig)


@E.kind("figure", 3, [((60, 40), 82, (50, 50), 80), ((70, 30), 76, (40, 60), 82), ((80, 20), 68, (30, 70), 78)])
def _(w1, r1, w2, r2):
    e, f = (Q(w1[0], 100), Q(w1[1], 100), r1), (Q(w2[0], 100), Q(w2[1], 100), r2)
    x, y = solve(e, f)
    assert x.q == y.q == 1 and 0 <= x <= 100 and 0 <= y <= 100 and w1[0] + w1[1] == w2[0] + w2[1] == 100
    T = lambda k: table([("Арга", "Rule")[k], ("Шалгалт", "Exam")[k], ("Төсөл", "Project")[k], ("Дүн", "Mark")[k]], [["I", f"${w1[0]}\\%$", f"${w1[1]}\\%$", f"${r1}$"], ["II", f"${w2[0]}\\%$", f"${w2[1]}\\%$", f"${r2}$"]])
    d = lambda v: f"{float(v):g}"
    other = Q(100 * r1 - w1[0] * 60, w1[1])
    return P(f"Анужингийн дүнг шалгалтын $x$ оноо ба төслийн $y$ оноогоор хоёр аргаар бодов. Хүснэгтэд оноо бүрийн эзлэх хувь ба гарсан дүнг бичжээ.{T(0)}$(x,\\ y)$ хосыг олоорой.", f"Anujin has $x$ points for an exam and $y$ points for a project. Her mark is worked out by two rules. The table gives the share of each score and the mark.{T(1)}Find the pair $(x,\\ y)$.",
             pp((x, y)), [(pp((y, x)), "swap-xy"), (pp((r1, r2)), "marks", ("Эдгээр нь эцсийн хоёр дүн. Шалгалт, төслийн оноог асуусан.", "Those are the two final marks. The question asks for the scores.")), (pp((x + 2, y - 2)), "one-equation", ("Оноонуудыг хоёр аргад хоёуланд нь тавьж шалгаарай.", "Put the scores into both rules and check."))],
             (f"${d(e[0])}x + {d(e[1])}y = {r1}$, ${d(f[0])}x + {d(f[1])}y = {r2}$. Хоёуланг нь {W(10, 'ins')} үржүүлбэл ${eq(w1[0] // 10, w1[1] // 10, 10 * r1)}$, ${eq(w2[0] // 10, w2[1] // 10, 10 * r2)}$. Эндээс $x = {x}$, $y = {y}$.", f"${d(e[0])}x + {d(e[1])}y = {r1}$ and ${d(f[0])}x + {d(f[1])}y = {r2}$. Multiplying both by ${10}$ gives ${eq(w1[0] // 10, w1[1] // 10, 10 * r1)}$ and ${eq(w2[0] // 10, w2[1] // 10, 10 * r2)}$. Hence $x = {x}$, $y = {y}$."),
             ("Хувийг бутархай болгож мөр бүрээс нэг тэгшитгэл бичээрэй.", "Turn the percents into decimals and write one equation from each row."),
             [ck(*e, x, y), ck(*f, x, y)])


@E.kind("reverse", 3, [(6, 100, 130, 130), (8, 120, 140, 120), (10, 120, 150, 150)])
def _(N, a, b, ask):
    SUM = 180 * (N - 2)
    y = Q(SUM - a * N, b - a)
    x = N - y
    assert y.q == 1 and 0 < y < N
    A_ = x if ask == a else y
    nm = {6: ("Гүдгэр зургаан өнцөгт", "convex hexagon"), 8: ("Гүдгэр найман өнцөгт", "convex octagon"), 10: ("Гүдгэр арван өнцөгт", "convex decagon")}[N]
    nm = (nm[0], nm[1])
    return P(f"{nm[0]}ийн өнцөг бүр ${a}^\\circ$ эсвэл ${b}^\\circ$. ${ask}^\\circ$-ийн өнцөг хэд байгаа вэ?".replace("$-ийн өнцөг хэд", "$ өнцөг хэд"), f"Every angle of a {nm[1]} is ${a}^\\circ$ or ${b}^\\circ$. How many angles of ${ask}^\\circ$ are there?".replace("of a convex octagon", "of a convex octagon"),
             n(A_), [(n(N - A_), "other", ("Энэ нь нөгөө төрлийн өнцгийн тоо.", "That is the number of the other angles.")), (n(Q(N, 2)), "half", ("Хоёр төрлийн өнцөг тэнцүү олон гэж үзжээ. Өнцгүүдийн нийлбэрийг шалгаарай.", "That takes equal numbers of both kinds. Check the sum of the angles.")), (n(A_ + 1), "arith", ("Өнцгүүдийн нийлбэр таарахгүй байна.", "The sum of the angles does not fit.")), (n(A_ - 1), "arith", ("Өнцгүүдийн нийлбэр таарахгүй байна.", "The sum of the angles does not fit."))],
             (f"Өнцгүүдийн нийлбэр $180^\\circ \\cdot ({N} - 2) = {SUM}^\\circ$. ${a}^\\circ$ өнцөг $x$, ${b}^\\circ$ өнцөг $y$ ширхэг бол $x + y = {N}$, ${a}x + {b}y = {SUM}$. Эндээс $x = {x}$, $y = {y}$.", f"The angles add to $180^\\circ \\cdot ({N} - 2) = {SUM}^\\circ$. With $x$ angles of ${a}^\\circ$ and $y$ of ${b}^\\circ$ we have $x + y = {N}$ and ${a}x + {b}y = {SUM}$. Hence $x = {x}$, $y = {y}$."),
             ("Гүдгэр $n$ өнцөгтийн өнцгүүдийн нийлбэр $180^\\circ \\cdot (n - 2)$.", "The angles of a convex polygon with $n$ sides add to $180^\\circ \\cdot (n - 2)$."),
             [f"Eq({x}+{y}, {N})", f"Eq({a}*{x}+{b}*{y}, 180*({N}-2))"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Тэнцэтгэл биш ба муж", "Inequalities and regions"),
          ("Тэнцэтгэл биш бүр хагас хавтгайг өгнө. Системийн шийд нь тэдгээрийн давхцал.", "Each inequality gives a half-plane. The solution of a system is their overlap."),
          ("Зааглах шулуун, түүний төрөл, аль тал болохыг шинэ нөхцөлд ашиглах.", "Use a boundary line, its type and its side in new situations."),
          ("Бүтэн шулуун мужид орно, тасархай шулуун орохгүй. Аль тал болохыг шалгах цэгээр тогтооно.", "A solid line belongs to the region, a dashed one does not. A test point tells the side."))


@F_.kind("figure", 1, [((1, 1), (-1, 3), "K", "M"), ((2, -1), (-1, 2), "K", "L"), ((Q(1, 2), 1), (-2, -4), "N", "L")])
def _(p, q, given, ask):
    c = cross(p, q)
    pos = {"K": (c[0], c[1] + 3), "L": (c[0] + 4, c[1]), "M": (c[0], c[1] - 4), "N": (c[0] - 4, c[1])}
    sg = {"K": (">", ">"), "L": ("<", ">"), "M": ("<", "<"), "N": (">", "<")}
    for k, (a, b) in pos.items():
        assert ok(b, sg[k][0], at(p, a)) and ok(b, sg[k][1], at(q, a)) and abs(a) <= 6 and abs(b) <= 6
    sy = lambda s: f"${Y(*p, s[0])}$, ${Y(*q, s[1])}$"
    g, a = sg[given], sg[ask]
    oth = [s for k, s in sg.items() if s not in (g, a)]
    return P(f"Зурагт хоёр шулуун хавтгайг дөрвөн хэсэгт хуваажээ. ${given}$ цэгтэй хэсэг нь {sy(g)} системийн шийд. ${ask}$ цэгтэй хэсэг ямар системийн шийд вэ? Хоёр тэнцэтгэл биш бичээрэй.", f"In the figure two lines cut the plane into four parts. The part with the point ${given}$ is the solution of the system {sy(g)}. Of what system is the part with the point ${ask}$ the solution? Write two inequalities.",
             sy(a), [(sy(g), "same", (f"Энэ нь ${given}$ цэгтэй хэсгийн систем.", f"That is the system of the part with ${given}$.")), *[(sy(o), "flip-one") for o in oth]],
             (f"${ask}{pt(*pos[ask])}$ цэгийг шалгая. ${Y(*p)}$ шулуун $x = {rat(pos[ask][0])}$ үед $y = {rat(at(p, pos[ask][0]))}$, ${Y(*q)}$ шулуун $y = {rat(at(q, pos[ask][0]))}$ утгатай. Иймд {sy(a)}.", f"Test the point ${ask}{pt(*pos[ask])}$. At $x = {rat(pos[ask][0])}$ the line ${Y(*p)}$ has $y = {rat(at(p, pos[ask][0]))}$ and the line ${Y(*q)}$ has $y = {rat(at(q, pos[ask][0]))}$. So the system is {sy(a)}."),
             (f"${ask}$ цэг шулуун бүрийн дээр байна уу, доор байна уу?", f"Is the point ${ask}$ above or below each line?"),
             [f"{S(pos[ask][1])} {a[i]} {S(at(l, pos[ask][0]))}" for i, l in enumerate((p, q))] + [f"{S(pos[given][1])} {g[i]} {S(at(l, pos[given][0]))}" for i, l in enumerate((p, q))],
             fig=plane(lines=[(*p, None, True), (*q, None, True)], points=[(int(a_), int(b_), k) for k, (a_, b_) in pos.items()]))


SCORES = [
    ([(55, 60), (60, 70), (65, 80), (70, 75), (75, 65), (80, 85), (85, 75), (50, 60), (75, 90), (60, 50)], "up"),
    ([(60, 55), (70, 65), (65, 55), (80, 70), (75, 65), (85, 70), (90, 75), (55, 70), (60, 75), (70, 85)], "down"),
    ([(70, 80), (85, 65), (60, 90), (80, 75), (90, 70), (75, 85), (85, 85), (55, 80), (65, 70), (70, 60)], "sum"),
]


@F_.kind("figure", 1, [0, 1, 2])
def _(i):
    pts, how = SCORES[i]
    if how == "up":
        T, st, f = "y \\ge x + 10", ("хоёр дахь шалгалтын оноо нь эхнийхээс дор хаяж $10$-аар их", "whose second score is at least $10$ points higher than the first"), lambda x, y: y >= x + 10
        o = [(sum(y > x + 10 for x, y in pts), "boundary", ("Яг $10$ оноогоор өссөн сурагчдыг орхижээ. «Дор хаяж» гэдэг тэнцүүг оруулна.", "Pupils who gained exactly $10$ points are left out. “At least” includes equality.")), (sum(y > x for x, y in pts), "any-gain", ("Оноо нь өссөн бүх сурагчийг тоолжээ.", "That counts every pupil whose score went up.")), (sum(y <= x - 10 for x, y in pts), "other-side", ("Энэ нь оноо нь дор хаяж $10$-аар буурсан сурагчид.", "Those are the pupils whose score fell by at least $10$."))]
    elif how == "down":
        T, st, f = "y \\le x - 10", ("хоёр дахь шалгалтын оноо нь эхнийхээс дор хаяж $10$-аар бага", "whose second score is at least $10$ points lower than the first"), lambda x, y: y <= x - 10
        o = [(sum(y < x - 10 for x, y in pts), "boundary", ("Яг $10$ оноогоор буурсан сурагчдыг орхижээ. «Дор хаяж» гэдэг тэнцүүг оруулна.", "Pupils who lost exactly $10$ points are left out. “At least” includes equality.")), (sum(y < x for x, y in pts), "any-gain", ("Оноо нь буурсан бүх сурагчийг тоолжээ.", "That counts every pupil whose score went down.")), (sum(y >= x + 10 for x, y in pts), "other-side", ("Энэ нь оноо нь дор хаяж $10$-аар өссөн сурагчид.", "Those are the pupils whose score rose by at least $10$."))]
    else:
        T, st, f = "x + y \\ge 150", ("хоёр онооны нийлбэр нь $150$-аас багагүй", "whose two scores add to at least $150$"), lambda x, y: x + y >= 150
        o = [(sum(x + y > 150 for x, y in pts), "boundary", ("Нийлбэр нь яг $150$ сурагчдыг орхижээ. «Багагүй» гэдэг тэнцүүг оруулна.", "Pupils with a sum of exactly $150$ are left out. “At least” includes equality.")), (sum(x + y < 150 for x, y in pts), "other-side", ("Энэ нь нийлбэр нь $150$-аас бага сурагчид.", "Those are the pupils with a sum below $150$.")), (sum(x >= 75 for x, y in pts), "one-score", ("Зөвхөн эхний оноог $75$-тай жишжээ.", "Only the first score was compared, with $75$."))]
    N = sum(f(*p) for p in pts)
    lab = (("Эхний оноо", "First score"), ("Хоёр дахь оноо", "Second score"))
    fig = both(lambda k: plane(x=(50, 90), y=(50, 90), data=True, xStep=5, yStep=5, points=pts, xLabel=lab[0][k], yLabel=lab[1][k]))
    e = {"up": lambda x, y: f"{y} >= {x} + 10", "down": lambda x, y: f"{y} <= {x} - 10", "sum": lambda x, y: f"{x} + {y} >= 150"}[how]
    good = [p for p in pts if f(*p)]
    L = "$, $".join(pt(*p) for p in sorted(good))
    return P(f"Зурагт цэг бүр нэг сурагчийн эхний шалгалтын $x$ ба хоёр дахь шалгалтын $y$ оноог үзүүлнэ. {st[0].capitalize()} хэдэн сурагч байна вэ?".replace("Хоёр онооны нийлбэр нь $150$-аас багагүй хэдэн", "Хоёр онооны нийлбэр нь $150$-аас багагүй хэдэн"), f"Each point in the figure shows the first score $x$ and the second score $y$ of one pupil. How many pupils are there {st[1]}?",
             n(N), [(n(a), b, c) for a, b, c in o],
             (f"Нөхцөл нь ${T}$. Хангах цэгүүд: ${L}$. Нийт ${N}$.", f"The condition is ${T}$. The points that satisfy it are ${L}$. There are ${N}$."),
             ("Нөхцөлийг $x$, $y$-тэй тэнцэтгэл биш болгож, зааглах шулууныг нь төсөөлөөрэй.", "Write the condition as an inequality in $x$ and $y$ and imagine its boundary line."),
             [e(*p) for p in good] + [f"Not({e(*p)})" for p in pts if not f(*p)], fig=fig)


@F_.kind("figure", 2, [((-3, -2), (3, -2), (-3, 4)), ((0, 4), (-4, -4), (4, -4)), ((-3, -2), (5, -2), (2, 1), (-3, 1))])
def _(*V):
    E_ = list(zip(V, V[1:] + V[:1]))
    on_ = lambda p: any((b[0] - a[0]) * (p[1] - a[1]) == (b[1] - a[1]) * (p[0] - a[0]) and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]) for a, b in E_)
    area2 = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in E_))
    sgn = lambda a, b, p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    allp = [(x, y) for x in range(-6, 7) for y in range(-6, 7) if len({(sgn(a, b, (x, y)) > 0) - (sgn(a, b, (x, y)) < 0) for a, b in E_} & {1, -1}) <= 1 and (on_((x, y)) or all(sgn(a, b, (x, y)) != 0 for a, b in E_))]
    B_ = sum(gcd(abs(a[0] - b[0]), abs(a[1] - b[1])) for a, b in E_)
    I = len(allp) - B_
    assert B_ == sum(map(on_, allp)) and area2 == 2 * I + B_ - 2  # two counts agree, and Pick's formula
    ln = lambda k: "$" + " + ".join(str(gcd(abs(a[0] - b[0]), abs(a[1] - b[1]))) for a, b in E_) + "$"
    s = " + ".join(str(gcd(abs(a[0] - b[0]), abs(a[1] - b[1]))) for a, b in E_)
    return P("Зурагт будсан муж бүтэн хилтэй. Хилийг тасархай болгож, хилийн цэгүүдийг мужаас хасав. Мужид байгаа, хоёр координат нь хоёулаа бүхэл тоо байх цэгийн тоо хэдээр цөөрөх вэ?", "The shaded region has a solid boundary. The boundary is then made dashed, so its points no longer belong to the region. By how many does the number of points of the region whose coordinates are both integers fall?",
             n(B_), [(n(B_ + len(V)), "corners-twice", ("Орой бүрийг хоёр удаа тоолжээ. Орой нь хоёр талд зэрэг хамаарна.", "Every corner was counted twice. A corner belongs to two sides.")), (n(I), "inside", ("Энэ нь дотор нь үлдэх цэгийн тоо.", "That is the number of points left inside.")), (n(I + B_), "all", ("Энэ нь хилтэй нь хамт бүх цэгийн тоо.", "That is the number of all points, boundary included.")), (n(len(V)), "corners", ("Зөвхөн оройнуудыг тоолжээ.", "Only the corners were counted."))],
             (f"Хасагдах нь хил дээрх, хоёр координат нь бүхэл тоо байх цэгүүд. Тал бүрийг дараагийн оройг нь оруулалгүй тоолбол ${s} = {B_}$.", f"The points lost are those on the boundary with integer coordinates. Counting each side without its next corner gives ${s} = {B_}$."),
             ("Хил дээр торны зангилааг дайрсан цэгүүдийг тойрч тоолоорой.", "Go round the boundary and count the grid points that it passes through."),
             [f"Eq({s}, {B_})", f"Eq({area2}, 2*{I} + {B_} - 2)"], fig=plane(regions=[list(V)], paths=[[*V, V[0]]]))


@F_.kind("figure", 2, [(2, 1, "\\le", "y"), (1, -3, ">", "x"), (Q(-1, 2), 2, "\\ge", "x")])
def _(m, b, s, ax):
    mir = lambda ax_: (-Q(m), Q(b), s) if ax_ == "y" else (-Q(m), -Q(b), FLIP[s])
    r = mir(ax)
    I = lambda t: f"${Y(t[0], t[1], t[2])}$"
    assert all(ok(y, s, at((m, b), x)) == ok(*( (y, r[2], at(r[:2], -x)) if ax == "y" else (-y, r[2], at(r[:2], x)))) for x in range(-6, 7) for y in range(-6, 7))
    up = s in (">", "\\ge")
    halves = [(m, -1, -b)] if up else [(-m, 1, b)]
    tx = (0, 0) if b != 0 else (1, 5)
    why = ("$y$ тэнхлэгийн хувьд хувиргахад $x$-ийн оронд $-x$ орно, дээш доош чиглэл өөрчлөгдөхгүй", "Reflection in the $y$-axis puts $-x$ in place of $x$ and keeps up and down") if ax == "y" else ("$x$ тэнхлэгийн хувьд хувиргахад $y$-ийн оронд $-y$ орж, дээд тал доод тал болно", "Reflection in the $x$-axis puts $-y$ in place of $y$, and above becomes below")
    return P(f"Зурагт будсан мужийг ${ax}$ тэнхлэгийн хувьд тэгш хэмээр хувиргав. Гарсан мужийн тэнцэтгэл бишийг $y$-ийг ганцаарчилж бичээрэй.", f"The shaded region is reflected in the ${ax}$-axis. Write the inequality of the new region, with $y$ alone on the left.",
             I(r), [(I((r[0], r[1], FLIP[r[2]])), "sign-side", ("Зааглах шулуун зөв, харин тал нь буруу. Нэг цэг хувиргаж шалгаарай.", "The boundary is right, but the side is wrong. Reflect one point and test it.")), (I(mir("x" if ax == "y" else "y")), "other-axis", ("Нөгөө тэнхлэгийн хувьд хувиргажээ.", "That is the reflection in the other axis.")), (I((m, b, s)), "original", ("Энэ нь анхны муж.", "That is the original region."))],
             (f"Анхны муж {I((m, b, s))}. {why[0]}: {I(r)}.", f"The original region is {I((m, b, s))}. {why[1]}: {I(r)}."),
             ("Мужийн нэг цэг ба зааглах шулууны хоёр цэгийг хувиргаад үзээрэй.", "Reflect one point of the region and two points of its boundary."),
             [f"Eq(expand({'(%s*(-x)+%s)' % (S(m), S(b)) if ax == 'y' else '-(%s*x+%s)' % (S(m), S(b))} - ({S(r[0])}*x+{S(r[1])})), 0)"],
             fig=plane(lines=[(m, b, None, s in ("<", ">"))], regions=[region((-6, 6), (-6, 6), halves)]))


@F_.kind("figure", 2, [((-5, -4), (1, 1), (-1, -1, "\\ge"), (Q(1, 2), 2, "\\le")), ((5, 5), (-1, -2), (1, -2, "<"), (-1, -2, ">")), ((-4, 5), (2, -1), (1, 6, "\\le"), (Q(1, 2), -1, ">"))])
def _(A_, v, first, second):
    # the point is at A + t v; it enters across `first` and leaves across `second`
    def when(l):
        return (at(l, A_[0]) - A_[1]) / (Q(v[1]) - Q(l[0]) * v[0])
    a, b = when(first), when(second)
    pos = lambda t: (A_[0] + t * v[0], A_[1] + t * v[1])
    inside = lambda t: all(ok(pos(t)[1], l[2], at(l, pos(t)[0])) for l in (first, second))
    st = lambda l: "<" if l[2] in ("<", ">") else "\\le"
    s1, s2 = st(first), st(second)
    assert 0 < a < b and a.q == b.q == 1
    assert all(inside(Q(i, 4)) == (ok(a, s1, Q(i, 4)) and ok(Q(i, 4), s2, b)) for i in range(0, 81))
    d = lambda lo, r1, r2, hi: f"${rat(lo)} {r1} t {r2} {rat(hi)}$"
    fl = {"<": "\\le", "\\le": "<"}
    xs = sorted((pos(a)[0], pos(b)[0]))
    mx, my = ("баруун" if v[0] > 0 else "зүүн", "right" if v[0] > 0 else "left"), ("дээш" if v[1] > 0 else "доош", "up" if v[1] > 0 else "down")
    halves = [(l[0], -1, -Q(l[1])) if l[2] in (">", "\\ge") else (-Q(l[0]), 1, l[1]) for l in (first, second)]
    X, Yt = ex((A_[0], ""), (v[0], "t")), ex((A_[1], ""), (v[1], "t"))
    I = lambda l: f"${Y(l[0], l[1], l[2])}$"
    J = lambda l: f"${Yt} {l[2]} {'' if l[0] == 1 else '-' if l[0] == -1 else rat(l[0])}{X if l[0] == 1 else '(' + X + ')'} {'+' if l[1] > 0 else '-'} {abs(l[1])}$"
    return P(f"Цэг $A$-аас хөдөлж, секунд бүрд ${abs(v[0])}$ нэгж {mx[0]} тийш, ${abs(v[1])}$ нэгж {my[0]} шилжин шулуунаар жигд явна. Бүтэн хил мужид орно, тасархай хил орохгүй. Хөдөлснөөс хойших хугацааг $t$ секунд гэе. Цэг будсан мужид байх бүх хугацааг давхар тэнцэтгэл бишээр бичээрэй.", f"A point starts at $A$ and moves steadily along a straight line. Every second it moves ${abs(v[0])}$ unit{'s' if abs(v[0]) > 1 else ''} to the {mx[1]} and ${abs(v[1])}$ unit{'s' if abs(v[1]) > 1 else ''} {my[1]}. A solid boundary belongs to the region, a dashed one does not. Let $t$ be the number of seconds since the start. Write a double inequality for all the times when the point is in the shaded region.",
             d(a, s1, s2, b), [(d(a, fl[s1], fl[s2], b), "boundary", ("Зааг нь зөв, харин тэмдгийг нь шалгаарай. Бүтэн хил мужид орно, тасархай нь орохгүй.", "The ends are right, but check the signs. A solid boundary belongs to the region, a dashed one does not.")), (d(xs[0], s1, s2, xs[1]), "position", ("Энэ нь цэгийн $x$ координатын утгууд. Хугацааг асуусан.", "Those are values of the $x$-coordinate of the point. The question asks for the time.")), (f"$t {'>' if s1 == '<' else chr(92) + 'ge'} {rat(a)}$", "one-bound", ("Цэг мужид орох мөчийг л олжээ. Дараа нь мужаас гарна.", "Only the moment of entering was found. Later the point leaves the region."))],
             (f"$t$ секундийн дараа цэг $({X},\\ {Yt})$ дээр байна. Муж нь {I(first)}, {I(second)} системийн шийд. Орлуулбал {J(first)}, {J(second)}. Эхнийхээс $t {'>' if s1 == '<' else chr(92) + 'ge'} {rat(a)}$, хоёр дахиас $t {s2} {rat(b)}$. Иймд {d(a, s1, s2, b)}.",
              f"After $t$ seconds the point is at $({X},\\ {Yt})$. The region is the solution of the system {I(first)}, {I(second)}. Substituting gives {J(first)} and {J(second)}. The first gives $t {'>' if s1 == '<' else chr(92) + 'ge'} {rat(a)}$ and the second $t {s2} {rat(b)}$. So {d(a, s1, s2, b)}."),
             ("$t$ секундийн дараах цэгийн координатыг $t$-ээр илэрхийлж, мужийн хоёр тэнцэтгэл бишид орлуулаарай.", "Write the coordinates of the point after $t$ seconds in terms of $t$ and put them into the two inequalities of the region."),
             [on(first[:2], pos(a)), on(second[:2], pos(b))] + [f"{S(pos((a + b) / 2)[1])} {SG[l[2]]} {S(at(l, pos((a + b) / 2)[0]))}" for l in (first, second)],
             fig=plane(lines=[(l[0], l[1], None, l[2] in ("<", ">")) for l in (first, second)], regions=[region((-6, 6), (-6, 6), halves)], points=[(*A_, "A")]))


@F_.kind("explain", 3, [0, 1, 2])
def _(i):
    st, k, w3, why, hint, c = [
        (("Хоёр цэг хоёулаа шугаман тэнцэтгэл бишийн системийн шийд бол тэдгээрийг холбосон хэрчмийн дундаж цэг ч шийд байна.", "If two points are both solutions of a system of linear inequalities, the midpoint of the segment between them is a solution too."), ALWAYS,
         [("Хоёр цэг хагас хавтгайн дотор байвал хэрчим нь тэндээс гарч чадахгүй. Эсрэг жишээ олдохгүй.", "If two points lie in a half-plane, their segment cannot leave it. There is no example against it."), ("Нэг гурвалжин муж зурж, хоёр цэг авч үзээрэй.", "Draw a triangular region and take two points in it.")],
         ("Нэг тэнцэтгэл бишийн шийд хагас хавтгай. Хоёр төгсгөл нь зааглах шулууны нэг талд байвал хэрчим бүхэлдээ тэр талд байна. Нөхцөл бүрд ийм тул системд ч ийм.", "One inequality gives a half-plane. If both ends are on one side of the boundary, so is the whole segment. This holds for each condition, so it holds for the system."),
         ("Нэг зааглах шулууныг авч үзээрэй. Хэрчим түүнийг огтлох уу?", "Take one boundary line. Can the segment cross it?"), ["Eq(expand((a*x+b*y + a*z+b*t)/2 - (a*(x+z)/2 + b*(y+t)/2)), 0)"]),
        (("Зааглах шулуунууд нь параллель хоёр тэнцэтгэл бишийн систем шийдтэй байна.", "A system of two inequalities with parallel boundary lines has a solution."), SOME,
         [("$y > x + 2$, $y < x$ системийг зураад үзээрэй.", "Draw the system $y > x + 2$, $y < x$ and see."), ("$y > x$, $y < x + 2$ системийг зураад үзээрэй.", "Draw the system $y > x$, $y < x + 2$ and see.")],
         ("$y > x$, $y < x + 2$ системийн шийд нь зурвас. Харин $y > x + 2$, $y < x$ системийн хагас хавтгайнууд давхцахгүй.", "The solutions of $y > x$, $y < x + 2$ form a strip. But the half-planes of $y > x + 2$, $y < x$ have no overlap."),
         ("Хоёр параллель шулууны аль талуудыг будаж болохыг ээлжлэн үзээрэй.", "Try the different sides of two parallel lines."), ["And(1 > 0, 1 < 0 + 2)", "Eq(Max(0, 0 - 2), 0)"]),
        (("Хоёр тэнцэтгэл биш хоёулаа $<$ эсвэл $>$ тэмдэгтэй бол зааглах шулуунуудынх нь огтлолцох цэг системийн шийд байна.", "If two inequalities both have the sign $<$ or $>$, the point where their boundary lines meet is a solution of the system."), NEVER,
         [("$y > x$, $y < 2$ системд $(2,\\ 2)$ цэгийг шалгаарай.", "Test the point $(2,\\ 2)$ in the system $y > x$, $y < 2$."), ("Зааглах шулуун дээр хоёр тал тэнцүү. Тэгвэл $<$, $>$ биелэх үү?", "On a boundary line both sides are equal. Can $<$ or $>$ hold there?")],
         ("Огтлолцох цэгт тэнцэтгэл бишийн хоёр тал тэнцүү байна. Тэнцүү тоонуудын хувьд $<$ ба $>$ худал.", "At the crossing point the two sides of each inequality are equal. For equal numbers $<$ and $>$ are false."),
         ("Зааглах шулуун дээрх цэгийг орлуулахад хоёр тал ямар байх вэ?", "What do the two sides look like for a point on the boundary line?"), ["Not(2 > 2)", "Not(2 < 2)"])][i]
    return P(f"Өгүүлбэр хэр олонтаа үнэн бэ? «{st[0]}»" + THREE[0], f"How often is this statement true? “{st[1]}”" + THREE[1], k, claim(k, w3), why, hint, c)


@F_.kind("figure", 3, [((2, -3), (-1, 3), "\\ge", 30), ((1, -1), (-2, -4), "\\ge", 45), ((-1, 5), (Q(1, 2), 2), "\\le", 60)])
def _(p, q, s, w):
    c = cross(p, q)
    up = s == "\\ge"
    r = 1 / abs(Q(p[0])) + 1 / abs(Q(q[0]))  # width gained per unit of height
    t = w / r
    h = c[1] + t if up else c[1] - t
    assert t.q == h.q == 1 and c[0].q == c[1].q == 1
    a, b = (h - p[1]) / Q(p[0]), (h - q[1]) / Q(q[0])
    assert abs(a - b) == w
    halves = [(l[0], -1, -l[1]) if up else (-l[0], 1, l[1]) for l in (p, q)]
    slip = t - c[1] if up else -t - c[1]
    return P(f"Зурагт будсан муж {'дээш' if up else 'доош'} төгсгөлгүй үргэлжилнэ. $y = h$ хэвтээ шулууны энэ мужид орших хэсэг ${w}$ нэгж урт. $h$-ийг олоорой.", f"The shaded region goes on {'upwards' if up else 'downwards'} without end. The part of the horizontal line $y = h$ that lies in this region is ${w}$ units long. Find $h$.",
             n(h), [(n(t), "from-corner", ("Энэ нь мужийн оройгоос шулуун хүртэлх босоо зай. $y$ координатыг асуусан.", "That is the vertical distance from the corner of the region. The question asks for the $y$-coordinate.")), (n(slip), "sign", ("Оройн $y$ координатыг эсрэг тэмдгээр авчээ.", "The $y$-coordinate of the corner was taken with the opposite sign.")), (n(c[1] + (1 if up else -1) * w), "one-to-one", ("Урт ба өндөр тэнцүү өсдөггүй. Нэг нэгж босоо явахад урт хэдээр нэмэгдэхийг зургаас олоорой.", "Length and height do not grow equally. Find from the figure how much longer the part gets for one unit of height."))],
             (f"Орой нь {pp(c)}. {'Дээш' if up else 'Доош'} нэг нэгж явахад нэг шулуун хажуу тийш ${rat(1 / abs(Q(p[0])))}$, нөгөө нь ${rat(1 / abs(Q(q[0])))}$ нэгж холдоно, хэсгийн урт ${rat(r)}$ нэгжээр нэмэгдэнэ. ${w} : {rat(r)} = {t}$ тул $h = {rat(c[1])} {'+' if up else '-'} {t} = {h}$.", f"The corner is {pp(c)}. For each unit {'up' if up else 'down'}, one line moves sideways by ${rat(1 / abs(Q(p[0])))}$ and the other by ${rat(1 / abs(Q(q[0])))}$, so the part gets ${rat(r)}$ longer. Since ${w} : {rat(r)} = {t}$, $h = {rat(c[1])} {'+' if up else '-'} {t} = {h}$."),
             (f"Оройгоос {'дээш' if up else 'доош'} нэг, хоёр нэгж явахад хэсгийн урт хэд болохыг хараарай.", f"Look how long the part is one and two units {'above' if up else 'below'} the corner."),
             [on(p, (a, h)), on(q, (b, h)), f"Eq(Abs({S(a)} - {S(b)}), {w})"], fig=plane(lines=[p, q], regions=[region((-6, 6), (-6, 6), halves)]))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Боломжит муж", "Feasible regions"),
         ("Боломжит муж нь бүх нөхцөлийг зэрэг хангах хувилбаруудын олонлог.", "A feasible region is the set of plans that meet every condition at once."),
         ("Мужийн орой, талбай, доторх бүхэл цэгүүдийг ашиглаж асуултад хариулах.", "Use the corners, the area and the whole-number points of a region to answer a question."),
         ("Нөхцөл бүрийг тэнцэтгэл биш болгож, оройг тэгшитгэлийн системээр олно. Юм тоолж байвал бүхэл цэгүүдийг л авна.", "Turn each condition into an inequality and find corners from systems of equations. When things are counted, only whole-number points matter."))


@G.kind("figure", 2, [(8, 12, 2, 1, 2, 0), (9, 12, 3, 1, 1, 1), (10, 6, 1, Q(1, 2), 5, 2)])
def _(X, Y_, fx, fy, K, i):
    # one price becomes fx (or fy) times the old one; K of the first item are bought
    most = lambda px, py: floor((1 - Q(K) * px / X) * Y_ / py)
    N = most(fx, fy)
    assert (1 - Q(K) * fx / X) * Y_ / fy == N
    it = [(("ном", "books"), ("зургийн дэвтэр", "drawing pads"), "Номын үнэ $2$ дахин өсөв", "The price of a book becomes $2$ times as high", ("номын", "a book"), ("дэвтрийн", "a pad")),
          (("аяга", "cups"), ("таваг", "plates"), "Аяганы үнэ $3$ дахин өсөв", "The price of a cup becomes $3$ times as high", ("аяганы", "a cup"), ("тавгийн", "a plate")),
          (("цэцэг", "flowers"), ("ургамлын сав", "pots"), "Савны үнэ хоёр дахин буурав", "The price of a pot is halved", ("цэцгийн", "a flower"), ("савны", "a pot"))][i]
    hi = max(X, Y_) + 2
    pX, pY = Q(X) / fx, Q(Y_) / fy
    spent = Q(K) / pX
    return P(f"Тодорхой хэмжээний мөнгөөр $x$ {it[0][0]}, $y$ {it[1][0]} авна. Мөнгө хүрэлцэх $(x,\\ y)$ хувилбаруудыг зурагт будаж үзүүлжээ. {it[2]}, мөнгө ба нөгөө барааны үнэ хэвээр. Одоо ${K}$ {it[0][0]} авбал хамгийн олондоо хэдэн {it[1][0]} авч болох вэ?",
             f"With a fixed amount of money you buy $x$ {it[0][1]} and $y$ {it[1][1]}. The shaded region shows the plans $(x,\\ y)$ that the money allows. {it[3]}, while the money and the other price stay the same. If you now buy ${K}$ {it[0][1][:-1] if K == 1 else it[0][1]}, what is the greatest number of {it[1][1]} you can buy?",
             n(N), [(n(most(1, 1)), "old-price", ("Энэ нь хуучин үнээр авч болох хамгийн олон тоо.", "That is the greatest number at the old prices.")), (n(floor(pY)), "all-money", (f"Бүх мөнгийг {it[1][0]} авахад зарцуулжээ. ${K}$ {it[0][0]} бас авна.", f"All the money was spent on {it[1][1]}. You also buy ${K}$ {it[0][1][:-1] if K == 1 else it[0][1]}.")), (n(most(fy, fx)), "wrong-item", ("Нөгөө барааны үнийг өөрчилжээ.", "The price of the other item was changed."))],
             (f"Бүх мөнгийг $1$ гэе. Зургаас {it[4][0]} хуучин үнэ $\\frac{{1}}{{{X}}}$, {it[5][0]} хуучин үнэ $\\frac{{1}}{{{Y_}}}$. Өөрчлөлтийн дараа эдгээр нь ${rat(1 / pX)}$ ба ${rat(1 / pY)}$ болно. ${K}$ {it[0][0]} авахад мөнгөний ${rat(spent)}$ хэсэг орж, ${rat(1 - spent)}$ хэсэг үлдэнэ. ${rat(1 - spent)} : {rat(1 / pY)} = {N}$.",
              f"Call all the money $1$. In the figure the old price of {it[4][1]} is $\\frac{{1}}{{{X}}}$ and the old price of {it[5][1]} is $\\frac{{1}}{{{Y_}}}$. After the change they are ${rat(1 / pX)}$ and ${rat(1 / pY)}$. Buying ${K}$ {it[0][1][:-1] if K == 1 else it[0][1]} takes ${rat(spent)}$ of the money and leaves ${rat(1 - spent)}$. ${rat(1 - spent)} : {rat(1 / pY)} = {N}$."),
             ("Шинэ үнээр бүх мөнгөөр зөвхөн нэг төрлийн бараа авбал хэдийг авах вэ? Мужийн хил хэрхэн шилжихийг бодоорой.", "How many of each item alone could you buy at the new prices? Think how the boundary of the region moves."),
             [f"Eq({K}*{S(1 / pX)} + {N}*{S(1 / pY)}, 1)", f"{K}*{S(1 / pX)} + {N + 1}*{S(1 / pY)} > 1"],
             fig=plane(x=(0, hi), y=(0, hi), xStep=1, yStep=1, paths=[[(X, 0), (0, Y_)]], regions=[[(0, 0), (X, 0), (0, Y_)]]))


@G.kind("figure", 2, [(12, 12, 2, "\\ge"), (12, 6, 1, "\\le"), (4, 12, 1, "\\ge")])
def _(X, H, k, s):
    x = Q(1) / (Q(1, X) + Q(k, H))
    y = k * x
    assert x.q == y.q == 1
    full = Q(X * H, 2)
    part = H * x / 2 if s == "\\ge" else X * y / 2
    r = part / full
    hi = max(X, H) + (0 if max(X, H) == 12 else 0)
    base = (f"{H} \\cdot {x}", H) if s == "\\ge" else (f"{X} \\cdot {y}", X)
    half = (n(Q(1, 2)), "half", ("$y = %s$ шулуун гурвалжныг тэнцүү хуваахгүй. Огтлолцох цэгийг олоорой." % cf(k, "x"), "The line $y = %s$ does not halve the triangle. Find where it meets the side." % cf(k, "x")))
    return P(f"Зурагт будсан гурвалжны талбайн хэдэн хувь биш, ямар хэсэгт ${Y(k, 0, s)}$ нөхцөл биелэх вэ? Хариуг бутархайгаар бичээрэй.".replace("хэдэн хувь биш, ", ""), f"In what fraction of the area of the shaded triangle does the condition ${Y(k, 0, s)}$ hold? Write a fraction.",
             n(r), [(n(1 - r), "other-side", ("Энэ нь нөхцөл биелэхгүй хэсэг.", "That is the part where the condition fails.")), half, (n(part), "stopped", ("Энэ нь хэсгийн талбай. Бүх гурвалжны талбайд хуваагаарай.", "That is the area of the part. Divide it by the area of the whole triangle.")), (n(Q(x, X)), "arith")],
             (f"Гурвалжны ташуу тал $y = {lin(-Q(H, X), H)}$. $y = {cf(k, 'x')}$ шулуунтай {pp((x, y))} цэгт огтлолцоно. Хэсгийн талбай $\\frac{{1}}{{2}} \\cdot {base[0]} = {rat(part)}$, бүх талбай ${rat(full)}$. Харьцаа нь ${rat(r)}$.", f"The slanted side of the triangle is $y = {lin(-Q(H, X), H)}$. It meets $y = {cf(k, 'x')}$ at {pp((x, y))}. The area of the part is $\\frac{{1}}{{2}} \\cdot {base[0]} = {rat(part)}$ and the whole area is ${rat(full)}$. The ratio is ${rat(r)}$."),
             (f"$y = {cf(k, 'x')}$ шулуун гурвалжны ташуу талыг хаана огтлохыг олоорой.", f"Find where the line $y = {cf(k, 'x')}$ meets the slanted side of the triangle."),
             [f"Eq({S(-Q(H, X))}*{x} + {H}, {y})", f"Eq({k}*{x}, {y})", f"Eq(({base[1]}*{x if s == chr(92) + 'ge' else y}/2)/({X}*{H}/2), {S(r)})"],
             fig=plane(x=(0, 12), y=(0, 12), xStep=2 if X == 12 else 1, yStep=2 if X == 12 else 1, regions=[[(0, 0), (X, 0), (0, H)]], paths=[[(0, 0), (X, 0), (0, H), (0, 0)]]))


@G.kind("figure", 2, [([(0, 0), (8, 0), (8, 2), (0, 6)], (2, 1)), ([(0, 0), (6, 0), (4, 4), (0, 6)], (2, 3)), ([(0, 0), (6, 0), (8, 4), (0, 8)], (1, 3))])
def _(V, co):
    f = lambda p: co[0] * p[0] + co[1] * p[1]
    vs = [f(p) for p in V]
    k = max(vs)
    best = V[vs.index(k)]
    assert vs.count(k) == 1
    box = co[0] * max(p[0] for p in V) + co[1] * max(p[1] for p in V)
    oth = sorted((v for v in vs if v not in (0, k)), reverse=True)
    L = ex((co[0], "x"), (co[1], "y"))
    nope = lambda v: (n(v), "other-corner", (f"$k = {v}$ үед мужийн {pp(best)} орой нөхцөлийг хангахгүй болно.", f"With $k = {v}$ the corner {pp(best)} no longer meets the condition."))
    lst = "; ".join(f"{pp(p)}: ${v}$" for p, v in zip(V, vs))
    return P(f"Зурагт будсан мужид ${L} \\le k$ нөхцөл нэмэхэд муж огт өөрчлөгдсөнгүй. $k$-ийн хамгийн бага боломжит утгыг олоорой.", f"When the condition ${L} \\le k$ is added to the shaded region, the region does not change at all. Find the least possible value of $k$.",
             n(k), [(n(box), "outside", ("$x$ ба $y$-ийн хамгийн их утгыг тус тусад нь авчээ. Тийм цэг мужид байхгүй.", "The greatest $x$ and the greatest $y$ were taken separately. No point of the region has both.")), *map(nope, oth), (n(k - 1), "strict", (f"Тэгвэл {pp(best)} орой мужаас гарна.", f"Then the corner {pp(best)} drops out of the region."))],
             (f"Мужийн бүх цэгт ${L}$ нь $k$-аас ихгүй байх ёстой. Орой дээрх утгууд: {lst}. Хамгийн их нь ${k}$.".replace("$k$-аас ихгүй", "$k$-ээс ихгүй"), f"At every point of the region ${L}$ must be at most $k$. Its values at the corners are {lst}. The greatest is ${k}$."),
             (f"${L}$ илэрхийлэл мужийн аль цэгт хамгийн их утгатай вэ?", f"At which point of the region is ${L}$ greatest?"),
             [f"Eq(Max({', '.join(f'{co[0]}*{p[0]}+{co[1]}*{p[1]}' for p in V)}), {k})"], fig=plane(x=(0, 10), y=(0, 10), xStep=1, yStep=1, regions=[V], paths=[[*V, V[0]]]))


@G.kind("modelling", 2, [([(4, 2), (6, 5), (3, 7), (1, 4)], "max", 0), ([(2, 2), (6, 3), (7, 6), (3, 8)], "min", 1), ([(6, 2), (8, 6), (4, 8), (2, 5)], "max", 2)])
def _(V, how, i):
    rs = [Q(p[1], p[0]) for p in V]
    pick, anti = (max, min) if how == "max" else (min, max)
    r = pick(rs)
    best, other = V[rs.index(r)], anti(rs)
    trap = pick(V, key=lambda p: p[1])
    turn = [(b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]) for a, b, c in zip(V, V[1:] + V[:1], V[2:] + V[:2])]
    assert all(t > 0 for t in turn) and rs.count(r) == 1 and trap != best
    it = [("Ундаанд $x$ л сироп, $y$ л ус хольж болох хувилбаруудыг зурагт будаж үзүүлжээ. $1$ л сиропт хамгийн ихдээ хэдэн литр ус ногдож болох вэ?", "A drink is mixed from $x$ L of syrup and $y$ L of water. The shaded region shows the mixtures that are allowed. What is the greatest number of litres of water there can be for $1$ L of syrup?", ("сироп", "ус", "л"), ("syrup", "water", "L")),
          ("Зуурмагт $x$ кг цемент, $y$ кг элс хольж болох хувилбаруудыг зурагт будаж үзүүлжээ. $1$ кг цементэд хамгийн багадаа хэдэн килограмм элс ногдож болох вэ?", "Mortar is mixed from $x$ kg of cement and $y$ kg of sand. The shaded region shows the mixtures that are allowed. What is the least number of kilograms of sand there can be for $1$ kg of cement?", ("цемент", "элс", "кг"), ("cement", "sand", "kg")),
          ("Ногоон будагт $x$ л шар, $y$ л хөх будаг хольж болох хувилбаруудыг зурагт будаж үзүүлжээ. $1$ л шар будагт хамгийн ихдээ хэдэн литр хөх будаг ногдож болох вэ?", "Green paint is mixed from $x$ L of yellow and $y$ L of blue paint. The shaded region shows the mixtures that are allowed. What is the greatest number of litres of blue paint there can be for $1$ L of yellow?", ("шар будаг", "хөх будаг", "л"), ("yellow paint", "blue paint", "L"))][i]
    c = lambda v: u(v, it[2][2], it[3][2])
    big_ = how == "max"
    lst = lambda sep: sep.join(f"{pp(p)}: ${rat(q)}$" for p, q in zip(V, rs))
    s = "\\le" if big_ else "\\ge"
    return P(it[0], it[1], c(r), [(c(Q(trap[1], trap[0])), "one-amount", (f"{it[2][1].capitalize()} хамгийн {'их' if big_ else 'бага'} байх цэгийг авчээ. Тэнд харьцаа хамгийн {'их' if big_ else 'бага'} биш.", f"That takes the point with the {'most' if big_ else 'least'} {it[3][1]}. The ratio is not {'greatest' if big_ else 'least'} there.")), (c(other), "other-end", (f"Энэ нь хамгийн {'бага' if big_ else 'их'} боломжит утга.", f"That is the {'least' if big_ else 'greatest'} possible value.")), (c(1 / r), "inverse", ("$x$-ийг $y$-т хуваажээ. $y$-ийг $x$-т хуваана.", "That divides $x$ by $y$. Divide $y$ by $x$."))],
             (f"Асуусан тоо нь $\\frac{{y}}{{x}}$, өөрөөр хэлбэл $(0,\\ 0)$ ба $(x,\\ y)$ цэгийг дайрсан шулууны налалт. Ийм шулууны налалт мужийн орой дээр хамгийн {'их' if big_ else 'бага'} болно. Оройнууд дээр: {lst('; ')}. Хамгийн {'их' if big_ else 'бага'} нь ${rat(r)}$.",
              f"The number asked about is $\\frac{{y}}{{x}}$, the slope of the line through $(0,\\ 0)$ and $(x,\\ y)$. This slope is {'greatest' if big_ else 'least'} at a corner of the region. At the corners it is {lst('; ')}. The {'greatest' if big_ else 'least'} is ${rat(r)}$."),
             ("$(0,\\ 0)$ цэгийг мужийн цэгүүдтэй шулуунаар холбоод налалтыг нь жишээрэй.", "Join $(0,\\ 0)$ to points of the region by straight lines and compare the slopes."),
             [f"Eq({S(r)}*{best[0]}, {best[1]})"] + [f"{p[1]} {SG[s]} {S(r)}*{p[0]}" for p in V], fig=plane(x=(0, 10), y=(0, 10), xStep=1, yStep=1, regions=[V], paths=[[*V, V[0]]]))


@G.kind("modelling", 3, [(12, 40, 120, 5, 4), (15, 45, 150, 6, 4), (10, 30, 100, 6, 3)])
def _(a, b, N, V, M):
    L = [(x, y) for x in range(V + 1) for y in range(M + 1) if x + y <= V and a * x + b * y >= N]
    A_ = len(L)
    nolim = sum(1 for x in range(V + 1) for y in range(V + 1) if x + y <= V and a * x + b * y >= N)
    exact = sum(x + y == V for x, y in L)
    strict = sum(a * x + b * y > N for x, y in L)
    pos = sum(x > 0 for x, y in L)
    ls = "$, $".join(pt(*p) for p in sorted(L, key=lambda p: (p[1], p[0])))
    return P(f"Дор хаяж ${N}$ сурагчийг ${a}$ суудалтай $x$ бичил автобус, ${b}$ суудалтай $y$ том автобусаар явуулна. Нийтдээ ихдээ ${V}$ машин, түүний дотор ихдээ ${M}$ том автобус авч болно. Ийм хэдэн $(x,\\ y)$ хувилбар байж болох вэ?", f"At least ${N}$ pupils travel in $x$ minibuses with ${a}$ seats and $y$ large buses with ${b}$ seats. At most ${V}$ vehicles may be used in all, and at most ${M}$ of them may be large buses. How many plans $(x,\\ y)$ are possible?",
             n(A_), [(n(nolim), "limit-lost", ("Том автобусны тооны хязгаарыг орхижээ.", "The limit on large buses was left out.")), (n(exact), "exact", (f"Яг ${V}$ машин авах хувилбарыг л тоолжээ. Цөөн байж болно.", f"Only plans with exactly ${V}$ vehicles were counted. Fewer are allowed.")), *([(n(pos), "zero", ("Бичил автобус огт авахгүй байж болно: $x = 0$.", "There may be no minibus at all: $x = 0$."))] if pos != exact else []), *([(n(strict), "strict", (f"Яг ${N}$ суудалтай хувилбар ч хүрэлцэнэ.", f"A plan with exactly ${N}$ seats is enough too."))]), (n(A_ + 1), "arith", ("Хувилбаруудыг $y$-ийн утга бүрээр жагсааж шалгаарай.", "List the plans for each value of $y$ and check.")), (n(A_ + 2), "arith", ("Хувилбаруудыг $y$-ийн утга бүрээр жагсааж шалгаарай.", "List the plans for each value of $y$ and check."))],
             (f"Нөхцөл: ${a}x + {b}y \\ge {N}$, $x + y \\le {V}$, $y \\le {M}$, $x \\ge 0$, $y \\ge 0$. $y$-ийн утга бүрээр шалгахад ${ls}$ таарна. Нийт ${A_}$.", f"The conditions are ${a}x + {b}y \\ge {N}$, $x + y \\le {V}$, $y \\le {M}$, $x \\ge 0$, $y \\ge 0$. Trying each value of $y$ gives ${ls}$. That is ${A_}$ plans."),
             ("$x$ ба $y$ нь тоо ширхэг. $y$-ийн утга бүрд $x$ хэд байж болохыг олоорой.", "Both $x$ and $y$ count things. For each value of $y$ find the possible $x$."),
             [f"And({a}*{x}+{b}*{y} >= {N}, {x}+{y} <= {V}, {y} <= {M})" for x, y in L] + [f"Eq({A_}, {'+'.join(str(sum(p[1] == y for p in L)) for y in range(M + 1))})"])


@G.kind("reverse", 3, [(10, 17), (12, 20), (14, 25)])
def _(N, T):
    L = [(w, T - 3 * w, N - w - (T - 3 * w)) for w in range(N + 1) if T - 3 * w >= 0 and N - w - (T - 3 * w) >= 0]
    w, d, l = max(L, key=lambda t: t[2])
    w0, d0, l0 = min(L, key=lambda t: t[2])
    assert len(L) >= 2
    return P(f"Хөл бөмбөгийн тэмцээнд хожвол $3$, тэнцвэл $1$, хожигдвол $0$ оноо авна. Баг ${N}$ тоглолтоос ${T}$ оноо авчээ. Хамгийн олондоо хэдэн тоглолтод хожигдсон байж болох вэ?", f"In a football league a win brings $3$ points, a draw $1$ and a loss $0$. A team has ${T}$ points after ${N}$ games. What is the greatest number of games it may have lost?",
             n(l), [(n(l0), "least", ("Энэ нь хамгийн цөөн хожигдлын тоо.", "That is the least number of losses.")), (n(w), "wins", ("Энэ нь тэр тохиолдол дахь хожлын тоо.", "That is the number of wins in that case.")), (n(N - w), "draws-lost", ("Хожоогүй тоглолт бүрийг хожигдол гэж тоолжээ. Тэнцсэн тоглолт бас бий.", "Every game not won was counted as a loss. There are draws too.")), (n(d), "draws", ("Энэ нь тэр тохиолдол дахь тэнцээний тоо.", "That is the number of draws in that case."))],
             (f"Хожил $x$, тэнцээ $y$ бол $3x + y = {T}$, $x + y \\le {N}$. Хожигдол ${N} - x - y$ олон байхын тулд $x + y$ бага, өөрөөр хэлбэл $x$ их байна. $y = {T} - 3x \\ge 0$ тул хамгийн их $x = {w}$, $y = {d}$. Хожигдол ${N} - {w} - {d} = {l}$.", f"With $x$ wins and $y$ draws, $3x + y = {T}$ and $x + y \\le {N}$. The number of losses ${N} - x - y$ is greatest when $x + y$ is least, that is, when $x$ is greatest. Since $y = {T} - 3x \\ge 0$, the greatest value is $x = {w}$, with $y = {d}$. The losses are ${N} - {w} - {d} = {l}$."),
             ("Ижил оноог цөөн тоглолтоор авахын тулд хожил олон байх уу, тэнцээ олон байх уу?", "To get the same points from fewer games, should there be more wins or more draws?"),
             [f"Eq(3*{w}+{d}, {T})", f"Eq({w}+{d}+{l}, {N})", f"{T} - 3*({w}+1) < 0"])


@G.kind("reverse", 3, [(4, 12), (5, 14), (3, 12)])
def _(s, T):
    L = [(x, y) for x in range(1, T) for y in range(x, T) if x + y > s and y - x < s and x + y + s <= T]
    A_ = len(L)
    order = sum(1 if x == y else 2 for x, y in L)
    flat = sum(1 for x in range(1, T) for y in range(x, T) if x + y >= s and y - x <= s and x + y + s <= T)
    loose = sum(1 for x in range(1, T) for y in range(x, T) if x + y > s and x + y + s <= T)
    ls = "$, $".join(pt(*p) for p in L)
    return P(f"Гурвалжны нэг тал ${s}$ см, нөгөө хоёр тал нь бүхэл тооны $x$, $y$ см урттай, $x \\le y$. Периметр нь ${T}$ см-ээс ихгүй. Ийм $(x,\\ y)$ хос хэд байх вэ?", f"One side of a triangle is ${s}$ cm. The other two are $x$ cm and $y$ cm long, whole numbers with $x \\le y$. The perimeter is at most ${T}$ cm. How many such pairs $(x,\\ y)$ are there?",
             n(A_), [(n(order), "order", ("$x \\le y$ гэсэн нөхцөлийг орхиж, зарим гурвалжныг хоёр удаа тоолжээ.", "The condition $x \\le y$ was left out, so some triangles were counted twice.")), (n(flat), "flat", ("Хоёр талын нийлбэр гурав дахьтай тэнцэхэд гурвалжин үүсэхгүй.", "If two sides add up to the third, there is no triangle.")), (n(loose), "one-condition", (f"$x + y > {s}$ гэдгийг л шалгажээ. $x + {s} > y$ ч биелэх ёстой.", f"Only $x + y > {s}$ was checked. Also $x + {s} > y$ must hold.")), (n(A_ - 1), "arith", ("Хосуудыг $x$-ийн утга бүрээр жагсааж шалгаарай.", "List the pairs for each value of $x$ and check.")), (n(A_ + 1), "arith", ("Хосуудыг $x$-ийн утга бүрээр жагсааж шалгаарай.", "List the pairs for each value of $x$ and check."))],
             (f"Нөхцөл: $x + y > {s}$, $x + {s} > y$, $x + y \\le {T - s}$, $x \\le y$. Таарах хосууд: ${ls}$. Нийт ${A_}$.", f"The conditions are $x + y > {s}$, $x + {s} > y$, $x + y \\le {T - s}$ and $x \\le y$. The pairs are ${ls}$. There are ${A_}$."),
             (f"$x + y$ нийлбэр ямар утгууд авч болохыг эхлээд олоорой.", "First find which values the sum $x + y$ can take."),
             [f"And({x}+{y} > {s}, {x}+{s} > {y}, {x}+{y}+{s} <= {T})" for x, y in L] + [f"Eq({A_}, {'+'.join('1' for _ in L)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдаа ба холимог бодлого", "Mistakes and mixed problems"),
         ("Нэгж, тэнхлэг, нөхцөл бүрийг шалгасны дараа бодно.", "Check the units, the axes and every condition before you solve."),
         ("Бусдын алдааг олж засах, шийдээс нь буцаж бодох.", "Find and correct a mistake of someone else, and work back from a solution."),
         ("Ижил нэгжид шилжүүлнэ, тэнхлэг бүрийн хуваарийг уншина, шийдийг бүх нөхцөлд шалгана.", "Change to one unit, read the scale of every axis and test the solution in all conditions."))


@H.kind("find-the-mistake", 1, [("2.3", 230, 50, 0), ("3.2", 3200, 400, 1), ("1.5", 90, 20, 2)])
def _(t, T, d, i):
    x, y = Q(T + d, 2), Q(T - d, 2)
    k = Q(T) / Q(t)
    assert x.q == y.q == 1
    un = [(("м", "m"), ("см", "cm")), (("кг", "kg"), ("г", "g")), (("цаг", "hours"), ("минут", "minutes"))][i]
    st = [(f"Хоёр олс нийлээд ${t}$ м урт, нэг нь нөгөөгөөсөө ${d}$ см-ээр урт.", f"Two ropes are ${t}$ m long together, and one is ${d}$ cm longer than the other."),
          (f"Хоёр илгээмж нийлээд ${t}$ кг, нэг нь нөгөөгөөсөө ${d}$ г-аар хүнд.", f"Two parcels weigh ${t}$ kg together, and one is ${d}$ g heavier than the other."),
          (f"Хоёр ажилд нийлээд ${t}$ цаг зарцуулсан, нэг нь нөгөөгөөсөө ${d}$ минутаар удаан үргэлжилжээ.", f"Two tasks took ${t}$ hours together, and one took ${d}$ minutes longer than the other.")][i]
    ask = [("Урт олсны уртыг сантиметрээр зөв олоорой.", "Find the correct length of the longer rope in centimetres."), ("Хүнд илгээмжийн жинг граммаар зөв олоорой.", "Find the correct mass of the heavier parcel in grams."), ("Удаан үргэлжилсэн ажлын хугацааг минутаар зөв олоорой.", "Find the correct time of the longer task in minutes.")][i]
    c = lambda v: u(v, un[1][0], un[1][1])
    bad = (Q(t) + d) / 2
    return P(f"{st[0]} Ганбат $x + y = {t}$, $x - y = {d}$ гэж бичээд $x = {float(bad):g}$ гэж гаргажээ. {ask[0]}", f"{st[1]} Ganbat wrote $x + y = {t}$, $x - y = {d}$ and got $x = {float(bad):g}$. {ask[1]}",
             c(x), [(c(y), "other", ("Энэ нь хоёрын бага нь.", "That is the smaller of the two.")), (c(Q(T, 2)), "half", ("Нийтийг тэнцүү хуваажээ. Зөрүүг бас тооцно.", "The total was split equally. Use the difference too.")), (c(Q(T, 2) + d), "whole-difference", ("Хагас дээр зөрүүг бүтнээр нь нэмжээ. Тэгвэл хоёрын зөрүү хоёр дахин их болно.", "The whole difference was added to the half. Then the two differ by twice as much."))],
             (f"Хоёр тэгшитгэлд өөр нэгж хэрэглэжээ. ${t}$ {un[0][0]} нь ${T}$ {un[1][0]}. $x + y = {T}$, $x - y = {d}$ системийг нэмбэл $2x = {T + d}$, $x = {x}$.", f"The two equations use different units. ${t}$ {un[0][1]} is ${T}$ {un[1][1]}. Adding $x + y = {T}$ and $x - y = {d}$ gives $2x = {T + d}$, so $x = {x}$."),
             ("Хоёр тэгшитгэлийн баруун талын тоо ямар нэгжтэй байна вэ?", "In what units are the right sides of the two equations?"),
             [f"Eq({x}+{y}, {T})", f"Eq({x}-{y}, {d})", f"Eq({S(Q(t))}*{S(k)}, {T})"])


UNION = [((1, -1), (-1, 3), (">", "<"), [(-3, 2), (-1, 1), (0, 5), (2, 4), (4, 5), (-2, -5), (1, -3), (5, 0)]),
         ((2, 1), (-1, -2), ("<", ">"), [(2, 1), (4, -2), (3, 5), (-3, 3), (-1, 4), (-4, -3), (1, -5), (-2, 2)]),
         ((Q(1, 2), 1), (-1, 4), (">", ">"), [(1, 5), (4, 5), (-3, 2), (-4, 5), (4, 1), (5, 2), (-2, -3), (0, -2), (3, 4)])]


@H.kind("figure", 2, [0, 1, 2])
def _(i):
    p, q, s, pts = UNION[i]
    t = [(ok(Q(y), s[0], at(p, x)), ok(Q(y), s[1], at(q, x))) for x, y in pts]
    assert all(at(l, x) != y for x, y in pts for l in (p, q))
    two_, one, none = (sum(sum(v) == k for v in t) for k in (2, 1, 0))
    names = "ABCDEFGHI"
    ls = lambda k: ", ".join(f"${names[j]}$" for j, v in enumerate(t) if sum(v) == k)
    return P(f"Номин ${Y(*p, s[0])}$, ${Y(*q, s[1])}$ системийн шийдийг олохдоо тэнцэтгэл бишүүдийн дор хаяж нэгийг нь хангадаг цэг бүрийг бичжээ. Зурагт тэмдэглэсэн цэгүүдээс хэдийг нь илүү бичсэн бэ?", f"Looking for solutions of the system ${Y(*p, s[0])}$, ${Y(*q, s[1])}$, Nomin wrote down every point that satisfies at least one of the inequalities. How many of the points marked in the figure did she write down by mistake?",
             n(one), [(n(two_), "right-ones", ("Энэ нь жинхэнэ шийд болох цэгийн тоо.", "That is the number of points that really are solutions.")), (n(one + two_), "all-written", ("Энэ нь Номингийн бичсэн бүх цэгийн тоо. Зөв бичсэнийг нь хасна.", "That is the number of all points she wrote. Take away the right ones.")), (n(none), "none", ("Эдгээр цэгийг Номин бичээгүй.", "Nomin did not write these points down.")), (n(one + 1), "arith")],
             (f"Системийн шийд хоёр тэнцэтгэл бишийг зэрэг хангана: {ls(2)}. Яг нэгийг нь хангадаг цэгүүд {ls(1)} илүү бичигдсэн. Тэдгээр нь ${one}$.", f"A solution satisfies both inequalities: {ls(2)}. The points that satisfy exactly one, {ls(1)}, were written by mistake. There are ${one}$."),
             ("Системийн шийд нь хагас хавтгайнуудын давхцал. Цэг бүрийг хоёр шулуунтай жишээрэй.", "The solution is the overlap of the half-planes. Compare each point with both lines."),
             [f"{'Not(' if not v else ''}{y} {s[j]} {S(at(l, x))}{')' if not v else ''}" for (x, y), w in zip(pts, t) for j, (l, v) in enumerate(zip((p, q), w))], fig=plane(lines=[(*p, None, True), (*q, None, True)], points=[(*z, names[j]) for j, z in enumerate(pts)]))


def two_scales(p, q, ls_, rs, tmax, unit):
    """A graph with a left scale for p and a right scale for q: ls_ = (top, step), rs = (top, step); the same number of steps."""
    rows = ls_[0] // ls_[1]
    assert rows == rs[0] // rs[1]
    X, Y_ = 10.0 / tmax, 6.0 / rows
    pts, objs = {}, []

    def line(i, a, b, **kw):
        pts[i + "s"], pts[i + "e"] = a, b
        objs.append(seg(i + "s", i + "e", **kw))
    for j in range(rows + 1):
        line(f"h{j}", (0, j * Y_), (10, j * Y_), color="#c5cad3")
        pts[f"l{j}"], pts[f"r{j}"] = (-.7, j * Y_), (10.7, j * Y_)
        objs += [note(f"l{j}", j * ls_[1]), note(f"r{j}", j * rs[1])]
    for j in range(tmax + 1):
        line(f"v{j}", (j * X, 0), (j * X, 6), color="#c5cad3")
        pts[f"b{j}"] = (j * X, -.6)
        objs.append(note(f"b{j}", j))
    line("ax", (0, 0), (10, 0)), line("la", (0, 0), (0, 6)), line("ra", (10, 0), (10, 6))
    f = lambda l, sc, t: float(at(l, t)) / sc[1] * Y_
    line("p", (0, f(p, ls_, 0)), (10, f(p, ls_, tmax)), color="accent")
    line("q", (0, f(q, rs, 0)), (10, f(q, rs, tmax)), color="blue")
    pts.update({"np": (0, 6.75), "nq": (10, 6.75), "nt": (5, -1.45)})
    return both(lambda k: geo_fig(pts, [*objs, note("np", f"p ({unit[k]})"), note("nq", f"q ({unit[k]})"), note("nt", ("Хугацаа (минут)", "Time (minutes)")[k])], height=210))


@H.kind("figure", 3, [((-10, 60), (5, 15), (80, 10), (40, 5), 4), ((-10, 80), (5, 20), (80, 10), (40, 5), 4), ((-20, 100), (10, 10), (100, 20), (50, 10), 4)])
def _(p, q, ls_, rs, tmax):
    t = Q(p[1] - q[1], q[0] - p[0])
    k = Q(ls_[1], rs[1])
    vis = Q(p[1] - k * q[1]) / (k * q[0] - p[0])
    assert t.q == 1 and t != vis and 0 < vis < tmax and 0 < t <= tmax
    v = at(p, t)
    return P(f"Хоёр савны усны хэмжээг нэг зурагт дүрсэлжээ: $p$ (улбар шар) шулууныг зүүн, $q$ (цэнхэр) шулууныг баруун тэнхлэгээр уншина. Болд «шулуунууд огтлолцох үед ус тэнцүү» гэсэн нь буруу. Хэдэн минутын дараа хоёр саванд үнэхээр тэнцүү ус байх вэ?", f"The figure shows the water in two tanks. Line $p$ (orange) is read on the left axis and line $q$ (blue) on the right axis. Bold said “the amounts are equal where the lines cross”, which is wrong. After how many minutes are the amounts really equal?",
             n(t), [(n(vis), "two-scales", ("Энэ нь шулуунууд зурагт огтлолцох хугацаа. Хоёр тэнхлэгийн хуваарь өөр.", "That is where the lines cross in the picture. The two axes have different scales.")), (n(Q(p[1] - q[1], abs(p[0]))), "one-changes", ("$q$ саванд ус нэмэгдэж байгааг тооцоогүй байна.", "This leaves out that the water in tank $q$ is rising.")), (n(v), "stopped", ("Энэ нь усны хэмжээ. Хугацааг асуусан.", "That is the amount of water. The question asks for the time.")), (n(Q(p[1] - q[1], abs(abs(p[0]) - abs(q[0])))), "sign", ("Нэг саванд ус буурч, нөгөөд нэмэгдэж байгаа тул хурдуудыг нэмнэ.", "One amount falls and the other rises, so the two rates are added."))],
             (f"Тэнхлэг бүрийг өөрийнх нь хуваариар уншвал $p = {lin(*p, 't')}$, $q = {lin(*q, 't')}$ (литр, $t$ минутын дараа). ${lin(*p, 't')} = {lin(*q, 't')}$ тэгшитгэлээс $t = {t}$. Тэр үед сав бүрд ${v}$ л ус байна.", f"Reading each axis by its own scale, $p = {lin(*p, 't')}$ and $q = {lin(*q, 't')}$ litres after $t$ minutes. From ${lin(*p, 't')} = {lin(*q, 't')}$ we get $t = {t}$. Then each tank holds ${v}$ litres."),
             ("Шулуун бүрийн эхний утга ба нэг минутын өөрчлөлтийг өөрийнх нь тэнхлэгээс уншаарай.", "Read the start and the change in one minute of each line on its own axis."),
             [f"Eq({p[0]}*{t}+{p[1]}, {q[0]}*{t}+{q[1]})", f"Ne({p[0]}*{S(vis)}+{p[1]}, {q[0]}*{S(vis)}+{q[1]})"], fig=two_scales(p, q, ls_, rs, tmax, ("л", "L")))


@H.kind("find-the-mistake", 3, [([(1, 1, 10), (1, -1, 4), (3, 1, 25)], (7, 3)), ([(1, 1, 13), (3, -1, 26), (1, -2, 1)], (9, 4)), ([(1, 2, 22), (1, -1, 3), (2, 1, 24)], (9, 6))])
def _(es, s):
    sol = {}
    for i, j in combinations(range(3), 2):
        sol[(i, j)] = solve(es[i], es[j])
    good = [k for k, v in sol.items() if all(z.q == 1 and z > 0 for z in v)]
    assert len(good) == 1 and sol[good[0]] == s
    bad = 3 - sum(good[0])
    assert at2(es[bad], s) != es[bad][2]
    o = [(k, v) for k, v in sol.items() if k != good[0]]
    L = "; ".join(f"$({i + 1})$, $({j + 1})$: {pp(v)}" for (i, j), v in sol.items())
    nn = lambda k: ("Энэ хосын тоонуудын ядаж нэг нь натурал тоо биш.", "At least one number of this pair is not a natural number.")
    return P(f"$x$, $y$ нь натурал тоо. Гурван тэгшитгэлийн яг нэг нь буруу бичигдсэн: $(1)\\ {eq(*es[0])}$, $(2)\\ {eq(*es[1])}$, $(3)\\ {eq(*es[2])}$. $(x,\\ y)$ хосыг олоорой.", f"$x$ and $y$ are natural numbers. Exactly one of the three equations was copied wrongly: $(1)\\ {eq(*es[0])}$, $(2)\\ {eq(*es[1])}$, $(3)\\ {eq(*es[2])}$. Find the pair $(x,\\ y)$.",
             pp(s), [(pp(v), "not-natural", nn(k)) for k, v in o] + [(pp((s[1], s[0])), "swap-xy")],
             (f"Тэгшитгэлүүдийг хоёр хоёроор нь бодвол {L}. Зөвхөн {pp(s)} натурал тоонуудаас тогтоно, тэгэхээр $({bad + 1})$ тэгшитгэл буруу.", f"Solving the equations two at a time gives {L}. Only {pp(s)} consists of natural numbers, so equation $({bad + 1})$ is the wrong one."),
             ("Аль хоёр нь зөв байж болох гурван тохиолдлыг бодоод үзээрэй.", "There are three ways to pick the two correct equations. Solve each."),
             [ck(*es[i], *s) for i in good[0]] + [f"Ne({es[bad][0]}*{s[0]}+({es[bad][1]})*{s[1]}, {es[bad][2]})"] + [ck(*es[i], *v) for k, v in o for i in k])


def at2(e, p):
    return e[0] * p[0] + e[1] * p[1]


@H.kind("figure", 3, [(2, -3, 1), (-1, 2, -2), (Q(1, 2), 1, 2)])
def _(m, b, k):
    y = at((m, b), k)
    r = (-Q(m), y + Q(m) * k)
    assert all(at((m, b), k - t) == at(r, k + t) for t in range(5)) and y.q == 1
    I = lambda l: f"${Y(*l)}$"
    return P("Зурагт шулууныг тасархай босоо шулууны хувьд тэгш хэмээр хувиргав. Гарсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "In the figure the solid line is reflected in the dashed vertical line. Write the equation of the new line in the form $y = mx + b$.",
             I(r), [(I((-Q(m), b)), "y-axis", ("$y$ тэнхлэгийн хувьд хувиргажээ. Тэгш хэмийн тэнхлэг нь тасархай шулуун.", "That is the reflection in the $y$-axis. The mirror is the dashed line.")), (I((-Q(m), -Q(b))), "x-axis", ("$x$ тэнхлэгийн хувьд хувиргажээ. Тэгш хэмийн тэнхлэг нь босоо.", "That is the reflection in the $x$-axis. The mirror is vertical.")), (I((m, y + Q(m) * k)), "slope-kept", ("Босоо шулууны хувьд тэгш хэмээр хувиргахад налалтын тэмдэг солигдоно.", "In a vertical mirror the sign of the slope changes."))],
             (f"Зурагт ${Y(m, b)}$ шулуун $x = {k}$ шулууныг {pp((k, y))} цэгт огтолно. Тэгш хэмийн тэнхлэг дээрх цэг байрандаа үлдэх тул шинэ шулуун энэ цэгийг дайрна, налалт нь ${rat(-Q(m))}$. Иймд {I(r)}.", f"The line ${Y(m, b)}$ meets $x = {k}$ at {pp((k, y))}. A point on the mirror stays in place, so the new line passes through it, with slope ${rat(-Q(m))}$. So it is {I(r)}."),
             ("Хувиргахад аль цэг байрнаасаа хөдлөхгүй вэ?", "Which point does not move in the reflection?"),
             [f"Eq(expand(({S(m)}*({k}-t)+{S(b)}) - ({S(r[0])}*({k}+t)+{S(r[1])})), 0)"], fig=plane(lines=[(m, b)], verticals=[dict(x=k, dashed=True)]))


@H.kind("figure", 3, [((1, 2), 9), ((2, 1), 24), ((3, -2), 18)])
def _(p, S_):
    m, c = p
    # (b - c)^2 / (2 (m + 1)) = S
    from sympy import sqrt
    w = sqrt(2 * (m + 1) * S_)
    assert w == int(w)
    w = int(w)
    b = c + w
    x = Q(w, m + 1)
    y = m * x + c
    assert x.q == 1 and Q(w * x, 2) == S_
    lo, hi = min(0, c) - 1, max(b, y) + 1
    k = 7 / (hi - lo)
    P2 = lambda u_, v: (float(u_) * k * 1.0, float(v) * k)
    X1 = float(x) * 1.5
    pts = {"C": P2(0, c), "B": P2(0, b), "V": P2(x, y), "yb": P2(0, lo), "yt": (0, hi * k + .5), "xl": (-1.5, 0), "xr": (X1 * k + 1, 0), "p1": P2(-.35 * x, c - .35 * x * m), "p2": P2(1.35 * x, c + 1.35 * x * m), "q1": P2(-.35 * x, b + .35 * x), "q2": P2(1.5 * x, b - 1.5 * x), "nx": (X1 * k + 1.35, 0), "ny": (.35, hi * k + .55)}
    d_ = lambda a, t: (a[0] + t[0], a[1] + t[1])
    pts["np"], pts["nq"] = d_(pts["p2"], (.35, .1)), d_(pts["q2"], (.3, -.15))
    fig = geo_fig(pts, [polygon("C", "B", "V", fill=True), seg("xl", "xr"), seg("yb", "yt"), seg("p1", "p2", color="accent"), seg("q1", "q2", color="blue"), note("np", "p"), note("nq", "q"), note("nx", "x"), note("ny", "y")], height=200)
    dc = ex((1, "b"), (-c, ""))
    return P(f"Зурагт $p$: ${Y(*p)}$, $q$: $y = -x + b$ шулуун ба $y$ тэнхлэг гурвалжин үүсгэжээ. Талбай нь ${S_}$, $b > {c}$. $b$-г олоорой.", f"In the figure the lines $p$: ${Y(*p)}$ and $q$: $y = -x + b$ form a triangle with the $y$-axis. Its area is ${S_}$, and $b > {c}$. Find $b$.",
             n(b), [(n(w), "base", (f"Энэ нь гурвалжны $y$ тэнхлэг дээрх талын урт. $b$-г түүнээс олно.", "That is the length of the side on the $y$-axis. Find $b$ from it.")), (n(w - c), "sign", (f"Талын урт нь ${dc}$. Тэмдгээ шалгаарай.", f"The side is ${dc}$ long. Check the sign.")), (n(x), "stopped", ("Энэ нь огтлолцох цэгийн $x$ координат.", "That is the $x$-coordinate of the crossing point.")), (n(y), "stopped", ("Энэ нь огтлолцох цэгийн $y$ координат.", "That is the $y$-coordinate of the crossing point."))],
             (f"$y$ тэнхлэг дээрх тал $u = {dc}$ урт. ${lin(*p)} = -x + b$ тэгшитгэлээс огтлолцох цэгийн $x = \\frac{{u}}{{{m + 1}}}$, энэ нь гурвалжны өндөр. Талбай $\\frac{{1}}{{2}} \\cdot u \\cdot \\frac{{u}}{{{m + 1}}} = {S_}$ тул $u^2 = {w * w}$, $u = {w}$, $b = {b}$.", f"The side on the $y$-axis has length $u = {dc}$. From ${lin(*p)} = -x + b$ the crossing point has $x = \\frac{{u}}{{{m + 1}}}$, which is the height of the triangle. The area is $\\frac{{1}}{{2}} \\cdot u \\cdot \\frac{{u}}{{{m + 1}}} = {S_}$, so $u^2 = {w * w}$, $u = {w}$ and $b = {b}$."),
             ("Гурвалжны $y$ тэнхлэг дээрх талыг суурь гэж аваарай. Өндөр нь огтлолцох цэгийн $x$ координат.", "Take the side on the $y$-axis as the base. The height is the $x$-coordinate of the crossing point."),
             [f"Eq({m}*{x}+({c}), -{x}+{b})", f"Eq(({b}-({c}))*{x}/2, {S_})"], fig=fig)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхамтай бодлогууд. Эхлээд юу мэдэгдэж байгааг системээр бичээрэй.", "Problems with several steps. Start by writing what is known as a system."),
         ("Хэд хэдэн санааг нэг бодлогод холбох.", "Join several ideas in one problem."),
         ("Боломжит тохиолдлуудыг ялгаж, тус бүрийг нөхцөл бүрд шалгана.", "Separate the possible cases and test each of them in every condition."))


@X.kind("multi-step", 4, [(4, 7, 10, 12), (3, 8, 10, 16), (5, 6, 12, 14)])
def _(*w):
    s = sorted(a + b for a, b in combinations(w, 2))
    assert len(set(s)) == 6
    sols = [q for q in combinations(range(1, 40), 4) if sorted(a + b for a, b in combinations(q, 2)) == s]
    assert sols == [w]
    a, b, c, d = w
    bc = b + c
    ad = a + d
    alt = Q(s[0] + s[1] - ad, 2)
    altd = s[5] - (s[1] - alt)
    assert alt.q == 2
    L = "$, $".join(map(str, s))
    return P(f"Жин нь өөр өөр бүхэл килограмм байх дөрвөн хайрцгийг боломжтой бүх аргаар хоёр хоёроор нь жинлэхэд ${L}$ кг гарчээ. Хамгийн хүнд хайрцаг хэдэн килограмм вэ?", f"Four boxes have different masses, each a whole number of kilograms. Weighed two at a time in every possible way, they give ${L}$ kg. How many kilograms is the heaviest box?",
             u(d, "кг", "kg"), [(u(altd, "кг", "kg"), "not-whole", ("Тэгвэл жин нь бүхэл тоо биш болно. Дундах хоёр нийлбэрийн байрыг солиорой.", "Then the masses are not whole numbers. Swap the roles of the two middle sums.")), (u(c, "кг", "kg"), "second", ("Энэ нь хоёр дахь хүнд хайрцаг.", "That is the second heaviest box.")), (u(Q(s[5], 2), "кг", "kg"), "half", ("Хамгийн их нийлбэрийг тэнцүү хуваажээ. Хайрцгуудын жин өөр өөр.", "The greatest sum was halved, but the boxes have different masses.")), (u(b, "кг", "kg"), "second", ("Энэ нь хоёр дахь хөнгөн хайрцаг.", "That is the second lightest box."))],
             (f"Жинг нь $a < b < c < d$ гэе. $a + b = {s[0]}$, $a + c = {s[1]}$, $b + d = {s[4]}$, $c + d = {s[5]}$. $b + c$ нь ${s[2]}$ эсвэл ${s[3]}$. $2a = {s[0]} + {s[1]} - (b + c)$ тэгш байх ёстой тул $b + c = {bc}$. Эндээс $a = {a}$, $b = {b}$, $c = {c}$, $d = {d}$.", f"Let the masses be $a < b < c < d$. Then $a + b = {s[0]}$, $a + c = {s[1]}$, $b + d = {s[4]}$ and $c + d = {s[5]}$. The sum $b + c$ is ${s[2]}$ or ${s[3]}$. Since $2a = {s[0]} + {s[1]} - (b + c)$ must be even, $b + c = {bc}$. Hence $a = {a}$, $b = {b}$, $c = {c}$, $d = {d}$."),
             ("Хамгийн бага хоёр нийлбэр аль хайрцгуудынх вэ? $b + c$-г олохын тулд тэгш, сондгойг ашиглаарай.", "Which boxes give the two smallest sums? To find $b + c$, think about even and odd."),
             [f"Eq({x_}+{y_}, {x_ + y_})" for x_, y_ in ((a, b),)] + [f"Eq({a}+{b}, {s[0]})", f"Eq({a}+{c}, {s[1]})", f"Eq({b}+{d}, {s[4]})", f"Eq({c}+{d}, {s[5]})", f"Eq({b}+{c}, {bc})", f"Eq({a}+{d}, {ad})", f"Eq(({s[0]}+{s[1]}-{ad}) % 2, 1)"])


@X.kind("multi-step", 4, [((8, Q(1, 2), 8),), ((6, 1, 9),), ((4, 1, 8),)])
def _(t):
    a, s, h = t
    s = Q(s)
    r = h - s * a
    area = Q(a) * (h + r) / 2
    px = Q(a) * (h + r) / (2 * h)
    py = h - s * px
    k = py / px
    assert px.q == py.q == 1 and px < a and k > Q(r, a) and h * px / 2 == area / 2
    V = [(0, 0), (a, 0), (a, int(r)), (0, h)]
    I = lambda v: f"$k = {rat(v)}$"
    mid = (Q(a, 2), Q(h + r, 2))
    return P("Зурагт будсан мужийг $y = kx$ шулуун тэнцүү талбайтай хоёр хэсэгт хуваана. $k$-ийг олоорой.", "The line $y = kx$ cuts the shaded region into two parts of equal area. Find $k$.",
             n(k), [(n(Q(r, a)), "corner", ("Энэ шулуун мужийн баруун дээд оройг дайрна. Хоёр хэсгийн талбайг жишээрэй.", "This line passes through the upper right corner of the region. Compare the areas of the two parts.")), (n(mid[1] / mid[0]), "midpoint", ("Энэ шулуун дээд талын дундаж цэгийг дайрна. Тэгвэл дээд хэсэг нь хагасаас бага.", "This line passes through the middle of the upper side. Then the upper part is less than half.")), (n(1 / k), "inverted", ("$x$-ийг $y$-д хуваажээ. $k = \\frac{y}{x}$.", "The $x$ was divided by the $y$. But $k = \\frac{y}{x}$."))],
             (f"Мужийн талбай $\\frac{{{h} + {r}}}{{2}} \\cdot {a} = {rat(area)}$, хагас нь ${rat(area / 2)}$. Шулуун дээд талыг $(x,\\ y)$ цэгт огтолбол дээд хэсэг нь суурь ${h}$, өндөр $x$-тэй гурвалжин: $\\frac{{1}}{{2}} \\cdot {h} \\cdot x = {rat(area / 2)}$, $x = {px}$. Дээд тал ${Y(-s, h)}$ тул $y = {py}$, $k = {rat(k)}$.", f"The area of the region is $\\frac{{{h} + {r}}}{{2}} \\cdot {a} = {rat(area)}$, and half of it is ${rat(area / 2)}$. If the line meets the upper side at $(x,\\ y)$, the upper part is a triangle with base ${h}$ and height $x$: $\\frac{{1}}{{2}} \\cdot {h} \\cdot x = {rat(area / 2)}$, so $x = {px}$. The upper side is ${Y(-s, h)}$, so $y = {py}$ and $k = {rat(k)}$."),
             ("$y = kx$ шулууны дээд талд үлдэх хэсэг ямар дүрс вэ? Суурь нь $y$ тэнхлэг дээр байна.", "What shape is the part above the line $y = kx$? Its base is on the $y$-axis."),
             [f"Eq({h}*{px}/2, {S(area)}/2)", f"Eq({S(-s)}*{px}+{h}, {py})", f"Eq({S(k)}*{px}, {py})", f"{S(k)} > {S(Q(r, a))}"], fig=plane(x=(0, 10), y=(0, 10), xStep=1, yStep=1, regions=[V], paths=[[*V, V[0]]]))


@X.kind("multi-step", 5, [(12, 3, 18), (10, 2, 13), (8, 4, 14)])
def _(s, k, c):
    p1 = (Q(s, 2), c - k * Q(s, 2))
    x2 = Q(c - s, k - 1)
    p2 = (x2, s - x2)
    assert p1[0] >= p1[1] and p2[1] > p2[0]
    for x, y in (p1, p2):
        assert x + max(x, y) == s and k * x + y == c and x.q == y.q == 1
    pr = lambda *v: ", ".join(pp(z) for z in v)
    return P(f"$M$ нь $x$, $y$ хоёр тооны ихтэй нь тэнцүү ($x = y$ бол $M = x$). ${two(f'x + M = {s}', eq(k, 1, c))}$ системийн бүх $(x,\\ y)$ шийдийг олоорой.", f"$M$ is the larger of the two numbers $x$ and $y$ (if $x = y$, then $M = x$). Find all solutions $(x,\\ y)$ of the system ${two(f'x + M = {s}', eq(k, 1, c))}$.",
             pr(*sorted([p1, p2])), [(pr(p1), "one-case", ("$M = x$ тохиолдлыг л үзжээ. $M = y$ байж ч болно.", "Only the case $M = x$ was used. It is also possible that $M = y$.")), (pr(p2), "one-case", ("$M = y$ тохиолдлыг л үзжээ. $M = x$ байж ч болно.", "Only the case $M = y$ was used. It is also possible that $M = x$.")), (pr(*sorted([(p1[1], p1[0]), (p2[1], p2[0])])), "swap-xy")],
             (f"$x \\ge y$ бол $M = x$: $2x = {s}$, $x = {p1[0]}$, $y = {p1[1]}$. $y > x$ бол $M = y$: $x + y = {s}$, ${eq(k, 1, c)}$, эндээс $x = {p2[0]}$, $y = {p2[1]}$. Хоёр хос хоёулаа өөрийн нөхцөлийг хангаж байна.", f"If $x \\ge y$, then $M = x$: $2x = {s}$, so $x = {p1[0]}$, $y = {p1[1]}$. If $y > x$, then $M = y$: $x + y = {s}$ and ${eq(k, 1, c)}$, so $x = {p2[0]}$, $y = {p2[1]}$. Both pairs fit their own case."),
             ("$x \\ge y$ ба $y > x$ гэсэн хоёр тохиолдлыг тус тусад нь бодоорой.", "Solve the two cases $x \\ge y$ and $y > x$ separately."),
             [f"Eq({x}+Max({x},{y}), {s})" for x, y in (p1, p2)] + [f"Eq({k}*{x}+({y}), {c})" for x, y in (p1, p2)])


@X.kind("multi-step", 5, [(4, 20, 9, 52, 12), (3, 8, 8, 30, 10), (5, 15, 11, 40, 13)])
def _(i, A_, j, B_, k):
    r = Q(B_ - A_, j - i)
    d = ceil(r)
    v = B_ + (k - j) * d
    best = min(a + (k - 1) * e for a in range(-200, 60) for e in range(-20, 60) if a + (i - 1) * e <= A_ and a + (j - 1) * e >= B_)
    assert best == v and r.q > 1 and B_ - (j - i) * d <= A_
    return P(f"$a_1, a_2, a_3, \\ldots$ нь бүхэл тоонуудаас тогтсон арифметик прогресс бөгөөд $a_{{{i}}} \\le {A_}$, $a_{{{j}}} \\ge {B_}$. $a_{{{k}}}$ гишүүний хамгийн бага боломжит утгыг олоорой.", f"The arithmetic sequence $a_1, a_2, a_3, \\ldots$ consists of integers, with $a_{{{i}}} \\le {A_}$ and $a_{{{j}}} \\ge {B_}$. Find the least possible value of the term $a_{{{k}}}$.",
             n(v), [(n(B_ + (k - j) * floor(r)), "rounded-down", (f"$d = {floor(r)}$ бол ${j - i}$ алхамд хангалттай өсөхгүй.", f"With $d = {floor(r)}$ the terms do not grow enough in ${j - i}$ steps.")), (n(A_ + (k - i) * d), "from-lower", (f"$a_{{{i}}}$ заавал ${A_}$ байх албагүй, түүнээс бага байж болно.", f"The term $a_{{{i}}}$ does not have to be ${A_}$. It may be smaller.")), (n(B_), "stopped", (f"Энэ нь $a_{{{j}}}$-ийн хамгийн бага утга. Цааш ${k - j}$ алхам бий.".replace("$-ийн хамгийн", "$ гишүүний хамгийн"), f"That is the least value of $a_{{{j}}}$. There are ${k - j}$ more steps."))],
             (f"$a_{{{j}}} - a_{{{i}}} = {j - i}d \\ge {B_} - {A_} = {B_ - A_}$. $d$ бүхэл тоо тул $d \\ge {d}$. $a_{{{k}}} = a_{{{j}}} + {k - j}d \\ge {B_} + {k - j} \\cdot {d} = {v}$. $a_{{{j}}} = {B_}$, $d = {d}$ үед $a_{{{i}}} = {B_ - (j - i) * d} \\le {A_}$ тул энэ утга гарна.", f"$a_{{{j}}} - a_{{{i}}} = {j - i}d \\ge {B_} - {A_} = {B_ - A_}$. Since $d$ is an integer, $d \\ge {d}$. So $a_{{{k}}} = a_{{{j}}} + {k - j}d \\ge {B_} + {k - j} \\cdot {d} = {v}$. This value is reached: with $a_{{{j}}} = {B_}$ and $d = {d}$ we have $a_{{{i}}} = {B_ - (j - i) * d} \\le {A_}$."),
             (f"Эхлээд ялгавар $d$ хамгийн багадаа хэд байхыг $a_{{{i}}}$, $a_{{{j}}}$-ээс олоорой.".replace("$-ээс олоорой", "$ гишүүнээс олоорой"), f"First use $a_{{{i}}}$ and $a_{{{j}}}$ to find the least common difference $d$."),
             [f"{j - i}*{d} >= {B_ - A_}", f"{j - i}*({d}-1) < {B_ - A_}", f"Eq({B_}+{k - j}*{d}, {v})", f"{B_}-{j - i}*{d} <= {A_}"])


@X.kind("multi-step", 5, [(5, 3, 30, 36), (4, 6, 26, 34), (7, 4, 25, 40)])
def _(p, q, lo, hi):
    L = [(b, g) for b in range(1, hi) for g in range(1, hi) if b * p == g * q and lo <= b + g <= hi and p <= g and q <= b]
    assert len(L) == 1
    b, g = L[0]
    t = gcd(p, q)
    P0, Q0 = p // t, q // t
    return P(f"Уулзалтад хөвгүүн бүр яг ${p}$ охинтой, охин бүр яг ${q}$ хөвгүүнтэй гар барьжээ. Нийт хүүхдийн тоо ${lo}$-оос ${hi}$ хүртэл. Хэдэн охин байсан бэ?".replace(f"${lo}$-оос ${hi}$ хүртэл", f"${lo}$-аас багагүй, ${hi}$-аас ихгүй" if False else f"{W(lo, 'abl')} багагүй, {W(hi, 'abl')} ихгүй"), f"At a meeting every boy shook hands with exactly ${p}$ girls, and every girl with exactly ${q}$ boys. There were at least ${lo}$ and at most ${hi}$ children. How many girls were there?",
             n(g), [(n(b), "other", ("Энэ нь хөвгүүдийн тоо.", "That is the number of boys.")), (n(b + g), "total", ("Энэ нь бүх хүүхдийн тоо.", "That is the number of all children.")), (n(b * p), "handshakes", ("Энэ нь хөвгүүн, охин хоёрын гар барилтын тоо.", "That is the number of handshakes between boys and girls."))],
             (f"$x$ хөвгүүн, $y$ охин байг. Гар барилтыг хоёр талаас тоолбол ${p}x = {q}y${f", хялбарчилбал ${cf(P0, 'x')} = {cf(Q0, 'y')}$" if t > 1 else ""}. $x = {Q0}t$, $y = {P0}t$ ($t$ натурал тоо) гэвэл нийт ${P0 + Q0}t$. Заасан хязгаарт зөвхөн $t = {b // Q0}$ таарна: $x = {b}$, $y = {g}$.", f"Let there be $x$ boys and $y$ girls. Counting the handshakes from both sides gives ${p}x = {q}y${f", or ${cf(P0, 'x')} = {cf(Q0, 'y')}$" if t > 1 else ""}. With $x = {Q0}t$ and $y = {P0}t$ for a natural number $t$, the total is ${P0 + Q0}t$. Only $t = {b // Q0}$ fits the limits: $x = {b}$, $y = {g}$."),
             ("Нийт гар барилтыг хөвгүүдийн талаас, дараа нь охидын талаас тоолоорой.", "Count all the handshakes from the side of the boys and then from the side of the girls."),
             [f"Eq({b}*{p}, {g}*{q})", f"And({lo} <= {b}+{g}, {b}+{g} <= {hi})", f"Or({P0 + Q0}*({b // Q0}+1) > {hi}, False)", f"{P0 + Q0}*({b // Q0}-1) < {lo}"])


PARTS = [A, B, C, D, E, F_, G, H, X]
