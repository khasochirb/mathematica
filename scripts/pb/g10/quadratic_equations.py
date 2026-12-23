# -*- coding: utf-8 -*-
"""Grade 10 · Quadratic equations.

Skill: put a quadratic equation in standard form, solve it by square roots, by
factoring, by completing the square and by the formula, use the discriminant to
count solutions, and build and answer a quadratic equation from a story.
What goes wrong: the negative root is forgotten, a solution is lost by dividing
by x, b is read without its sign, only the root is divided by 2a, half of b is
not squared or is added to one side only, D = 0 is read as "no solution", a
negative length is kept.
Can do it: looks at the equation first, takes the shortest method, keeps every
solution, then drops only those the story rules out.
Graphs are used only to count or read solutions; the vertex belongs to the
quadratic-functions unit.
"""
from bank_kit import WHY, F, P, Part, curve, geo_fig, lin, par, plane, polygon, rat, seg, sg, table
from g10.polynomials import drawing, fac, m, parabola, pm, pol, roots, same, sy
from sympy import Rational as Q

UNIT, PREFIX = "quadratic-equations", "g10-qe"
TITLE = ("Квадрат тэгшитгэл", "Quadratic Equations")
BLURB = ("Квадрат тэгшитгэлийг стандарт хэлбэрт бичих, язгуур гаргах, үржигдэхүүн болгон задлах, бүтэн квадрат ялгах, томьёогоор бодох, дискриминантаар шийдийн тоог олох, өгүүлбэртэй бодлого бодох.",
         "Standard form, solving by square roots, factoring, completing the square and the formula, counting solutions with the discriminant, and word problems.")
MASTERY = {
    "skill": ("Квадрат тэгшитгэлийг хэлбэрт нь тохирсон аргаар бодож, бүх шийдийг олоод, өгүүлбэрт тохирохыг нь ялгана.",
              "Solve a quadratic equation by a method that suits its form, find every solution, and keep those that fit the story."),
    "mistakes": [
        ("$x^2 = k$ тэгшитгэлийн сөрөг шийдийг орхих.", "Leaving out the negative solution of $x^2 = k$."),
        ("Хоёр талыг $x$-д хувааж $x = 0$ шийдийг алдах.", "Dividing both sides by $x$ and losing $x = 0$."),
        ("Томьёонд $b$-г тэмдэггүй орлуулах, зөвхөн язгуурыг $2a$-д хуваах.", "Using $b$ without its sign in the formula, or dividing only the root by $2a$."),
        ("Бүтэн квадрат ялгахдаа нэмсэн тоогоо нөгөө талд нэмэхээ мартах.", "Completing the square on one side only."),
        ("$D = 0$ үед шийдгүй гэж үзэх.", "Saying there is no solution when $D = 0$."),
    ],
    "canDo": ("Өгүүлбэрээс квадрат тэгшитгэл зохиож, товч аргаар бодоод, шийд бүрийг өгүүлбэрт тохирох эсэхээр нь шалгана.",
              "Write a quadratic equation from a story, solve it by a short method and test each solution against the story."),
}
WHY.update({
    "sign-lost": ("Тэмдгийг алдсан байна. Дахин шалгаарай.", "The sign is wrong. Check it again."),
    "square-sign": ("Сөрөг тооны квадрат эерэг байдгийг анхаараарай.", "The square of a negative number is positive."),
    "not-moved": ("Нөгөө тал руу шилжүүлсэн гишүүний тэмдэг солигдох ёстой.", "A term changes its sign when it moves to the other side."),
    "bc-swapped": ("$b$ нь $x$-ийн коэффициент, $c$ нь сул гишүүн.", "$b$ is the coefficient of $x$ and $c$ is the constant term."),
    "ac-swapped": ("$a$ нь $x^2$-ын коэффициент, $c$ нь сул гишүүн.", "$a$ is the coefficient of $x^2$ and $c$ is the constant term."),
    "solution-signs": ("Тоонууд нь зөв, тэмдэг нь эсрэг байна. Орлуулж шалгаарай.", "The numbers are right but the signs are reversed. Check by substituting."),
    "solution-missing": ("Нэг шийд дутуу байна.", "One solution is missing."),
    "negative-root-lost": ("Сөрөг шийдийг орхижээ. Хоёр эсрэг тооны квадрат тэнцүү.", "The negative solution is missing. Opposite numbers have equal squares."),
    "not-rooted": ("Квадрат язгуур гаргахаа мартжээ.", "The square root was not taken."),
    "half-not-root": ("Язгуур гаргахын оронд хоёрт хуваажээ.", "Divided by two instead of taking the square root."),
    "divided-by-x": ("Хоёр талыг $x$-д хуваавал $x = 0$ шийд алга болно.", "Dividing both sides by $x$ loses the solution $x = 0$."),
    "leading-ignored": ("Хаалтан доторх $x$-ийн коэффициентэд хуваагаагүй байна.", "The coefficient of $x$ in the bracket was not divided out."),
    "other-solution": ("Энэ нь нөгөө шийд.", "That is the other solution."),
    "half-b-not-squared": ("$b$-гийн хагасыг квадрат зэрэгт дэвшүүлээгүй байна.", "Half of $b$ was not squared."),
    "b-not-halved": ("$b$-г эхлээд хоёрт хуваах ёстой.", "$b$ must be halved first."),
    "one-side-only": ("Зүүн талд нэмсэн тоог баруун талд нэмээгүй байна.", "The number added on the left was not added on the right."),
    "b-sign": ("Томьёонд $-b$ байна. $b$-г тэмдэгтэй нь авна.", "The formula has $-b$. Take $b$ with its sign."),
    "ac-sign": ("$-4ac$ үржвэрийн тэмдгийг дахин шалгаарай.", "Check the sign of $-4ac$ again."),
    "divide-by-a": ("Бүх хүртвэрийг $a$ биш, $2a$ тоонд хуваана.", "Divide the whole top by $2a$, not by $a$."),
    "root-part-only": ("Хүртвэрийг бүхэлд нь $2a$ тоонд хуваах ёстой.", "The whole top must be divided by $2a$."),
    "count-wrong": ("$D$ тооны тэмдгийг дахин бодоорой.", "Work out the sign of $D$ again."),
    "does-not-fit": ("Энэ тоо тэгшитгэлийг хангах ч бодлогын нөхцөлд тохирохгүй.", "This number satisfies the equation but not the story."),
    "not-asked": ("Энэ бол завсрын утга. Асуултыг дахин уншаарай.", "That is a value on the way. Read the question again."),
    "slip": ("Арга зөв байж болох ч тооцоонд алдаа гарчээ. Хариугаа орлуулж шалгаарай.", "The method may be right, but there is a slip. Check by substituting your answer."),
    "not-true": ("Нэг жишээ аваад батламжийг шалгаарай.", "Test the claim on an example."),
})
LEN = ("Урт сөрөг байж болохгүй.", "A length cannot be negative.")


def root_ok(cs, *rs):
    """Every r makes the polynomial zero (exact)."""
    return [f"Eq(simplify(expand(({sy(cs)}).subs(x, {r}))), 0)" for r in rs]


def quad(r, q, a=1):
    return [a, -a * (r + q), a * r * q]


def pmr(p, q):
    """p ± √q as a solution."""
    return f"x = {rat(p)} \\pm \\sqrt{{{q}}}" if p else f"x = \\pm \\sqrt{{{q}}}"


def rs(q):
    return f"\\sqrt{{{q}}}"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Квадрат тэгшитгэлтэй танилцах", "Meet the quadratic equation"),
         ("Стандарт хэлбэрт бичих эсвэл шийдийг орлуулж шалгана. Томьёо хэрэггүй.", "Write the standard form or test solutions by substituting. No formula is needed."),
         ("Квадрат тэгшитгэлийг стандарт хэлбэрт бичиж, шийдийг шалгаж, графикаас унших.", "Write a quadratic equation in standard form, check solutions and read them from a graph."),
         ("Шийд гэдэг нь тэгшитгэлийг үнэн болгох тоо. Орлуулаад шалгана.", "A solution makes the equation true. Substitute and check."))


@A.kind("stripped-drill", 1, [("3x^2 = 5x - 2", 3, -5, 2), ("x^2 = 7 - 4x", 1, 4, -7), ("5x^2 = 8x", 5, -8, 0)])
def _(t, a, b, c):
    v = lambda x, y, z: m(f"a = {x},\\ b = {y},\\ c = {z}")
    return P(f"${t}$ тэгшитгэлийн бүх гишүүнийг зүүн талд шилжүүлж $ax^2 + bx + c = 0$ хэлбэрт бичвэл $a$, $b$, $c$ хэд вэ?", f"Move every term of ${t}$ to the left side so that it reads $ax^2 + bx + c = 0$. What are $a$, $b$ and $c$?",
             v(a, b, c), [(v(a, -b, -c), "not-moved"), (v(a, c, b), "bc-swapped"), (v(c, b, a), "ac-swapped")],
             (f"${pol([a, b, c])} = 0$. Эндээс $a = {a}$, $b = {b}$, $c = {c}$.", f"${pol([a, b, c])} = 0$. So $a = {a}$, $b = {b}$, $c = {c}$."),
             ("Шилжүүлсэн гишүүн бүрийн тэмдэг солигдоно.", "Every term that moves changes its sign."), [same(f"({t.split('=')[0].replace('^', '**').replace('3x', '3*x').replace('5x', '5*x')}) - ({t.split('=')[1].replace('5x', '5*x').replace('4x', '4*x').replace('8x', '8*x')})", sy([a, b, c]))])


@A.kind("direct", 1, [((-3, -2, 2, 3), (-3, 2)), ((-4, -1, 1, 4), (-1, 4)), ((-5, -2, 2, 5), (-5, -2))])
def _(ns, sol):
    r, q = sol
    cs = quad(r, q)
    no = [n for n in ns if n not in sol]
    L = ",\\ ".join(map(str, ns))
    return P(f"${L}$ тоонууд дундаас ${pol(cs)} = 0$ тэгшитгэлийн шийдүүдийг олж бичээрэй.", f"Find the solutions of ${pol(cs)} = 0$ among the numbers ${L}$.",
             roots(r, q), [(roots(*no), "solution-signs", ("Эдгээр тоог орлуулахад тэг гарахгүй.", "These numbers do not give zero.")), (m(f"x = {q}"), "solution-missing"), (m(f"x = {r}"), "solution-missing")],
             (f"$x = {r}$ ба $x = {q}$ үед зүүн тал $0$ болно. Үлдсэн хоёр тооны хувьд $0$ болохгүй.", f"The left side is $0$ for $x = {r}$ and $x = {q}$, and not for the other two numbers."),
             ("Тоо бүрийг орлуулаад зүүн талыг бодоорой.", "Substitute each number and work out the left side."), root_ok(cs, r, q) + [f"Ne(({sy(cs)}).subs(x, {n}), 0)" for n in no])


@A.kind("figure", 1, [(1, -1, 3), (1, -4, -2), (-1, 1, 5)])
def _(a, r, q):
    cs = quad(r, q, a)
    f = lambda x: a * (x - r) * (x - q)
    X = (min(r - 2, -1), max(q + 2, 2))
    Y = (-5, 6) if a > 0 else (-6, 5)
    mid = (r + q) // 2
    return P(f"$y = {pol(cs)}$ функцийн график өгөгдсөн. Графикийг ашиглан ${pol(cs)} = 0$ тэгшитгэлийг бодоорой.", f"The graph shows $y = {pol(cs)}$. Use it to solve ${pol(cs)} = 0$.",
             roots(r, q), [(roots(-q, -r), "solution-signs"), (m(f"x = {cs[2]}"), "not-asked", ("$x = 0$ үеийн $y$-ийг уншсан байна.", "That is the value of $y$ at $x = 0$.")), (m(f"x = {mid}"), "not-asked", ("Энд $y$ тэг биш байна. График $x$ тэнхлэгийг хаана огтолж байна вэ?", "Here $y$ is not zero. Where does the graph cross the $x$-axis?")), (m(f"x = {q}"), "solution-missing")],
             (f"$y = 0$ байх цэгүүд $x$ тэнхлэг дээр байна. График түүнийг $x = {r}$ ба $x = {q}$ цэгт огтолно.", f"Where $y = 0$ the graph is on the $x$-axis. It crosses the axis at $x = {r}$ and $x = {q}$."),
             ("Аль тэнхлэг дээр $y = 0$ байдаг вэ?", "On what axis is $y = 0$?"), root_ok(cs, r, q), fig=parabola(f, X, Y))


@A.kind("figure", 2, [([1, -4, 0], 5, (-1, 0, 2, 4, 5)), ([1, 2, 0], 8, (-4, -2, 0, 1, 2)), ([1, -1, 0], 6, (-2, 0, 1, 2, 3))])
def _(cs, k, xs):
    f = lambda x: x * x + cs[1] * x
    r, q = xs[0], xs[-1]
    T = table(["$x$", *[m(x) for x in xs]], [[pm(cs), *[m(f(x)) for x in xs]]])
    z = [x for x in xs if f(x) == 0]
    return P(f"Хүснэгтэд ${pol(cs)}$ илэрхийллийн утгууд байна.{T}${pol(cs)} = {k}$ тэгшитгэлийг бодоорой.", f"The table lists values of ${pol(cs)}$.{T}Solve ${pol(cs)} = {k}$.",
             roots(r, q), [(roots(*z), "not-asked", (f"Эдгээр утганд илэрхийлэл ${k}$ биш, $0$ байна.", f"At these values the expression is $0$, not ${k}$.")), (m(f"x = {q}"), "solution-missing"), (roots(-q, -r), "solution-signs")],
             (f"Хүснэгтэд ${k}$ гэсэн утга $x = {r}$ ба $x = {q}$ үед гарч байна. Квадрат тэгшитгэл хоёроос олон шийдгүй тул өөр шийд байхгүй.", f"In the table the value ${k}$ appears at $x = {r}$ and $x = {q}$. A quadratic equation has at most two solutions, so there are no others."),
             (f"Доод мөрөөс ${k}$ тоог хайгаарай.", f"Look for ${k}$ in the bottom row."), root_ok([1, cs[1], -k], r, q))


@A.kind("reverse", 2, [(2, -10), (-3, 12), (4, -20)])
def _(r, c):
    k = Q(-c - r * r, r)
    return P(f"$x = {r}$ нь $x^2 + kx {sg(c)} = 0$ тэгшитгэлийн шийд бол $k$-г олоорой.", f"$x = {r}$ is a solution of $x^2 + kx {sg(c)} = 0$. Find $k$.",
             m(k), [(m(-k), "sign-lost"), (m(k * r), "not-asked", ("Энэ нь $kx$-ийн утга.", "That is the value of $kx$.")), (m(rat(Q(c - r * r, r))), "not-moved"), (m(c + r * r), "not-asked", ("Энэ нь $k$ оролцоогүй хоёр гишүүний нийлбэр.", "That is the sum of the two terms without $k$."))],
             (f"${r*r} + k \\cdot {par(r)} {sg(c)} = 0$, эндээс $k \\cdot {par(r)} = {k*r}$, $k = {k}$.", f"${r*r} + k \\cdot {par(r)} {sg(c)} = 0$, so $k \\cdot {par(r)} = {k*r}$ and $k = {k}$."),
             ("Шийдийг тэгшитгэлд орлуулаарай.", "Substitute the solution in the equation."), root_ok([1, k, c], r))


@A.kind("explain", 2, [("x(x + 3) = x^2 + 6", "x*(x+3)", "x**2+6", "3x = 6"), ("(x + 2)^2 = x^2 + 10", "(x+2)**2", "x**2+10", "4x + 4 = 10"), ("(x - 1)(x + 4) = x^2 - 1", "(x-1)*(x+4)", "x**2-1", "3x - 4 = -1")])
def _(t, L, R_, z):
    return P(f"${t}$ нь квадрат тэгшитгэл мөн үү? Шалтгааныг бичээрэй.", f"Is ${t}$ a quadratic equation? Give the reason.",
             ("Үгүй, $x^2$ хорогдоно", "No, $x^2$ cancels"), [(("Тийм, $x^2$ агуулсан", "Yes, it contains $x^2$"), "wrong-idea", ("Эхлээд хялбарчлаарай. $x^2$ хоёр талд хоёуланд нь гарна.", "Simplify first. $x^2$ appears on both sides.")), (("Тийм, хоёр шийдтэй", "Yes, it has two solutions"), "wrong-idea", ("Хялбарчилбал шугаман тэгшитгэл гарна. Тэр нэг л шийдтэй.", "It simplifies to a linear equation, which has only one solution.")), (("Тийм, хаалтыг нээвэл $x^2$ гарна", "Yes, opening the brackets gives $x^2$"), "wrong-idea", ("Баруун талд мөн $x^2$ байгаа тул хорогдоно.", "There is also $x^2$ on the right, so it cancels."))],
             (f"Хаалтыг нээгээд хоёр талаас $x^2$ хасвал ${z}$ болно. Энэ бол шугаман тэгшитгэл.", f"Open the brackets and subtract $x^2$ from both sides: ${z}$. This is a linear equation."),
             ("Хаалтыг нээж, бүх гишүүнийг нэг талд шилжүүлээрэй.", "Open the brackets and move every term to one side."), [f"Eq(degree(expand({L} - ({R_})), x), 1)"])


@A.kind("reverse", 2, [("(k - 2)x^2 + 3x - 1 = 0", 2, -2, 1), ("(k + 5)x^2 - x + 4 = 0", -5, 5, 4), ("(2k - 6)x^2 + 7x = 0", 3, 6, 7)])
def _(t, k, w, z):
    e = t[1:t.index(")")]
    return P(f"$k$-ийн ямар утганд ${t}$ нь квадрат тэгшитгэл болохгүй вэ?", f"For what value of $k$ is ${t}$ not a quadratic equation?",
             m(k), [(m(0), "wrong-idea", (f"$k = 0$ үед $x^2$-ын коэффициент тэг биш.", "At $k = 0$ the coefficient of $x^2$ is not zero.")), (m(w), "sign-lost" if w == -k else "slip"), (m(z), "wrong-idea", ("Зөвхөн $x^2$-ын коэффициентийг хараарай.", "Look only at the coefficient of $x^2$."))],
             (f"$x^2$-ын коэффициент тэг байвал квадрат тэгшитгэл биш болно: ${e} = 0$, $k = {k}$.", f"It is not quadratic when the coefficient of $x^2$ is zero: ${e} = 0$, so $k = {k}$."),
             ("$ax^2 + bx + c = 0$ хэлбэрт $a$ ямар байж болохгүй вэ?", "What can $a$ not be in $ax^2 + bx + c = 0$?"), [f"Eq(({e.replace('2k', '2*k')}).subs(k, {k}), 0)"])


@A.kind("modelling", 2, [(2, 15), (3, 10), (5, 14)])
def _(k, d):
    v = lambda *c: m(f"{pol(c)} = 0")
    return P(f"$x$ тооны квадрат нь уг тоог ${k}$ дахин авснаас ${d}$ нэгжээр их. Тэгшитгэл зохиож стандарт хэлбэрт бичээрэй. Бодох шаардлагагүй.", f"The square of a number $x$ is ${d}$ more than ${k}$ times the number. Write an equation in standard form. Do not solve it.",
             v(1, -k, -d), [(v(1, -k, d), "not-moved"), (v(1, k, -d), "not-moved"), (v(k, -1, -d), "bc-swapped", (f"${k}$ дахин авсан нь квадрат биш, тоо өөрөө.", f"The number itself is taken ${k}$ times, not its square."))],
             (f"$x^2 = {k}x + {d}$. Бүх гишүүнийг зүүн талд шилжүүлбэл ${pol([1, -k, -d])} = 0$.", f"$x^2 = {k}x + {d}$. Moving everything to the left gives ${pol([1, -k, -d])} = 0$."),
             ("Эхлээд $x^2 = \\ldots$ гэж бичээрэй.", "Begin with $x^2 = \\ldots$"), [f"Eq(expand(x**2 - ({k}*x + {d}) - ({sy([1, -k, -d])})), 0)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Квадрат язгуур гаргаж бодох", "Solving by square roots"),
         ("Квадратыг ганцааранг нь үлдээгээд язгуур гаргана. Бүх шийдийг бичнэ.", "Get the square alone, then take the root. Write every solution."),
         ("Шугаман гишүүнгүй тэгшитгэлийг квадрат язгуур гаргаж бодох.", "Solve equations without a linear term by taking square roots."),
         ("Эерэг тооны квадрат язгуур гаргахад хоёр шийд гарна.", "Taking the root of a positive number gives two solutions."))


@B.kind("direct", 1, [(3, 75, 5), (2, 72, 6), (5, 80, 4)])
def _(a, k, r):
    return P(f"${a}x^2 = {k}$ тэгшитгэлийг бодоорой.", f"Solve ${a}x^2 = {k}$.",
             m(f"x = \\pm {r}"), [(m(f"x = {r}"), "negative-root-lost"), (m(f"x = \\pm {r*r}"), "not-rooted"), (m(f"x = \\pm {rat(Q(r*r, 2))}"), "half-not-root")],
             (f"${a}$ тоонд хуваавал $x^2 = {r*r}$, эндээс $x = \\pm {r}$.", f"Divide by ${a}$: $x^2 = {r*r}$, so $x = \\pm {r}$."),
             ("Эхлээд $x^2$-ыг ганцааранг нь үлдээгээрэй.", "Get $x^2$ alone first."), [f"Eq({a}*({z})**2, {k})" for z in (r, -r)])


@B.kind("direct", 2, [(18, 3, 2), (20, 2, 5), (48, 4, 3)])
def _(k, a, b):
    return P(f"$x^2 - {k} = 0$ тэгшитгэлийг бодоорой. Хариуг хураангуй язгуур хэлбэрээр бичээрэй.", f"Solve $x^2 - {k} = 0$. Write the answer as a simplified radical.",
             m(f"x = \\pm {a}{rs(b)}"), [(m(f"x = {a}{rs(b)}"), "negative-root-lost"), (m(f"x = \\pm {k//2}"), "half-not-root"), (m(f"x = \\pm {a*a}{rs(b)}"), "slip", (f"${a*a}$ тоог язгуураас гаргахад ${a}$ болно.", f"${a*a}$ comes out of the root as ${a}$."))],
             (f"$x = \\pm {rs(k)} = \\pm {rs(f'{a*a} \\cdot {b}')} = \\pm {a}{rs(b)}$.",) * 2,
             (f"${k}$ тоог бүтэн квадрат ба өөр нэг тооны үржвэр болгоорой.", f"Write ${k}$ as a perfect square times another number."), [f"Eq((({z})*sqrt({b}))**2, {k})" for z in (a, -a)])


@B.kind("direct", 2, [(-3, 4), (5, 7), (2, 3)])
def _(h, r):
    a, b = -h - r, -h + r
    return P(f"$({lin(1, h)})^2 = {r*r}$ тэгшитгэлийг хаалтыг нь нээлгүй бодоорой.", f"Solve $({lin(1, h)})^2 = {r*r}$ without expanding.",
             roots(a, b), [(m(f"x = {b}"), "solution-missing", ("Язгуур гаргахад сөрөг утга бас гарна.", "The root has a negative value too.")), (roots(-b, -a), "solution-signs"), (roots(-h - r * r, -h + r * r), "not-rooted")],
             (f"${lin(1, h)} = {r}$ эсвэл ${lin(1, h)} = {-r}$. Эндээс $x = {b}$ эсвэл $x = {a}$.", f"${lin(1, h)} = {r}$ or ${lin(1, h)} = {-r}$. So $x = {b}$ or $x = {a}$."),
             ("Хаалтан доторх илэрхийлэл ямар хоёр утгатай байж болох вэ?", "What two values can the bracket have?"), [f"Eq(({z} + ({h}))**2, {r*r})" for z in (a, b)])


@B.kind("figure", 2, [(245, 7), (180, 6), (320, 8)])
def _(S_, r):
    pts, O = {}, []
    for n, (x, y) in enumerate([(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)]):
        k = 2
        q = [f"{s}{n}" for s in "abcd"]
        pts.update({q[0]: (x * k, y * k), q[1]: (x * k + k, y * k), q[2]: (x * k + k, y * k + k), q[3]: (x * k, y * k + k)})
        O.append(polygon(*q))
    O.append(seg("a0", "b0", "x"))
    return P(f"Дүрс таван тэнцүү квадратаас бүтнэ. Нийт талбай нь ${S_}$ см². $x$-ийг олоорой.", f"The shape is made of five equal squares. Its total area is ${S_}$ cm². Find $x$.",
             (f"${r}$ см", f"${r}$ cm"), [((f"${r*r}$ см", f"${r*r}$ cm"), "not-rooted", ("Энэ нь нэг квадратын талбайн тоо. Талыг олоорой.", "That is the area of one square. Find its side.")), ((f"${-r}$ см", f"${-r}$ cm"), "does-not-fit", LEN), ((f"${rat(Q(r*r, 4))}$ см", f"${rat(Q(r*r, 4))}$ cm"), "half-not-root", ("Квадратын талбайгаас тал олохдоо язгуур гаргана.", "To get the side from the area, take the root."))],
             (f"$5x^2 = {S_}$, $x^2 = {r*r}$. Урт эерэг тул $x = {r}$ см.", f"$5x^2 = {S_}$, $x^2 = {r*r}$. A length is positive, so $x = {r}$ cm."),
             ("Нэг квадратын талбай хэд вэ?", "What is the area of one square?"), [f"Eq(5*{r}**2, {S_})"], fig=geo_fig(pts, O, height=170))


@B.kind("compare", 2, [((("x^2 = 25", "x**2-25"), ("x^2 = 0", "x**2"), ("x^2 = -25", "x**2+25")), 3), ((("(x - 1)^2 = 4", "(x-1)**2-4"), ("(x + 2)^2 = -1", "(x+2)**2+1"), ("x^2 + 3 = 0", "x**2+3")), 2), ((("x^2 = 7", "x**2-7"), ("(x - 5)^2 = 0", "(x-5)**2"), ("(x + 3)^2 = 2", "(x+3)**2-2")), 5)])
def _(es, n):
    cnt = lambda s: 1 if s in ("x**2", "(x-5)**2") else 0 if s.endswith(("+25", "+1", "+3")) and "-" not in s.split(")")[-1] else 2
    c = [cnt(s) for _, s in es]
    L = ", ".join(m(t) for t, _ in es)
    return P(f"{L} тэгшитгэлүүд тус бүр хэдэн бодит шийдтэйг олоод, гарсан гурван тоог нэмээрэй.", f"Find how many real solutions each of {L} has, then add the three numbers.",
             m(n), [(m(6), "count-wrong", ("Тэгшитгэл бүр хоёр шийдтэй байх албагүй.", "Not every one of them has two solutions.")), (m(n + 1), "count-wrong", ("Квадрат ямар тоотой тэнцэж байгааг хараарай: эерэг, тэг эсвэл сөрөг.", "Check whether the square equals a positive number, zero or a negative number.")), (m(n - 1), "count-wrong", ("Эерэг тоотой тэнцүү квадрат хоёр шийд өгнө.", "A square equal to a positive number gives two solutions.")), (m(n + 2), "count-wrong", ("Квадрат тэгшитгэл бүр хамгийн ихдээ хоёр шийдтэй тул нийлбэр $6$ тооноос их гарахгүй.", "Each quadratic equation has at most two solutions, so the total cannot be more than $6$.") if n == 5 else ("Квадрат сөрөг тоотой тэнцэхгүй.", "A square never equals a negative number."))],
             (f"Шийдийн тоо дарааллаараа ${c[0]}$, ${c[1]}$, ${c[2]}$. Нийлбэр нь ${n}$.", f"The numbers of solutions, in order, are ${c[0]}$, ${c[1]}$ and ${c[2]}$. The total is ${n}$."),
             ("Квадрат эерэг тоо, тэг, сөрөг тоотой тэнцэх гурван тохиолдлыг ялгаарай.", "Separate three cases: a square equal to a positive number, to zero, to a negative number."), [f"Eq(count_roots({s}), {k})" for (_, s), k in zip(es, c)] + [f"Eq({'+'.join(map(str, c))}, {n})"])


@B.kind("reverse", 2, [("(x - 4)^2 = k - 3", 3, -3, 4), ("(x + 1)^2 = k + 5", -5, 5, -1), ("(x - 2)^2 = 6 - k", 6, -6, 2)])
def _(t, k, w, h):
    e = t.split("= ")[1]
    return P(f"$k$-ийн ямар утганд ${t}$ тэгшитгэл яг нэг шийдтэй байх вэ?", f"For what value of $k$ does ${t}$ have exactly one solution?",
             m(k), [(m(h), "not-asked", (f"Энэ нь $k$ биш, тэр үеийн шийд $x$.", "That is the solution $x$ itself, not $k$.")), (m(w), "sign-lost"), (m(0), "wrong-idea", (f"$k$ биш, баруун тал бүхэлдээ тэг байх ёстой.", "The whole right side must be zero, not $k$."))],
             (f"Квадрат тэгтэй тэнцүү үед л нэг шийд гарна: ${e} = 0$, $k = {k}$.", f"There is one solution only when the square equals zero: ${e} = 0$, so $k = {k}$."),
             ("Баруун тал ямар байвал $\\pm$ хоёр утга нийлж нэг болох вэ?", "What must the right side be for the two $\\pm$ values to become one?"), [f"Eq(({e}).subs(k, {k}), 0)"])


@B.kind("modelling", 2, [(80, 4), (45, 3), (125, 5)])
def _(h, t):
    return P(f"${h}$ м өндөр хадан дээрээс унасан чулууны өндөр $t$ секундын дараа ${h} - 5t^2$ метр байна. Чулуу хэдэн секундын дараа газарт хүрэх вэ?", f"A stone falls from a cliff ${h}$ m high. After $t$ seconds its height is ${h} - 5t^2$ metres. After how many seconds does it reach the ground?",
             m(t), [(m(-t), "does-not-fit", ("Хугацаа сөрөг байж болохгүй.", "Time cannot be negative.")), (m(t * t), "not-rooted"), (m(rat(Q(h, 10))), "half-not-root")],
             (f"${h} - 5t^2 = 0$, $t^2 = {t*t}$. Хугацаа эерэг тул $t = {t}$ секунд.", f"${h} - 5t^2 = 0$, $t^2 = {t*t}$. Time is positive, so $t = {t}$ seconds."),
             ("Газарт хүрэхэд өндөр нь хэд байх вэ?", "What is the height at the ground?"), [f"Eq({h} - 5*{t}**2, 0)"])


@B.kind("figure", 3, [(10,), (6,), (12,)])
def _(c):
    h = c // 2
    return P(f"Зурагт тэгш өнцөгт гурвалжны хоёр катет тэнцүү байна. $x$-ийг олоорой. Хариуг хураангуй язгуур хэлбэрээр бичээрэй.", f"The two legs of the right triangle are equal. Find $x$. Write the answer as a simplified radical.",
             m(f"{h}{rs(2)}"), [(m(h), "half-not-root", ("Гипотенузыг хоёрт хуваахад катет гарахгүй. Пифагорын теоремыг ашиглаарай.", "Half the hypotenuse is not a leg. Use the Pythagorean theorem.")), (m(f"{c}{rs(2)}"), "slip", ("Катет гипотенузаас урт байж болохгүй.", "A leg cannot be longer than the hypotenuse.")), (m(c * c // 2), "not-rooted")],
             (f"$x^2 + x^2 = {c}^2$, $2x^2 = {c*c}$, $x^2 = {c*c//2}$. $x = {rs(c*c//2)} = {h}{rs(2)}$.",) * 2,
             ("Пифагорын теоремоор тэгшитгэл зохиогоорой.", "Write an equation with the Pythagorean theorem."), [f"Eq(2*({h}*sqrt(2))**2, {c}**2)"],
             fig=geo_fig({"a": (0, 0), "b": (4, 0), "c": (0, 4)}, [seg("a", "b", "x"), seg("c", "a", "x"), seg("b", "c", str(c)), dict(kind="angle", at="a", **{"from": "b", "to": "c"}, right=True)], height=160))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Үржигдэхүүн болгон задалж бодох", "Solving by factoring"),
         ("Нэг талд тэг үлдээгээд үржигдэхүүн болгон задална. Бүх шийдийг бичнэ.", "Get zero on one side, then factor. Write every solution."),
         ("Квадрат тэгшитгэлийг үржигдэхүүн болгон задалж бодох, шийдээс нь тэгшитгэлийг сэргээх.", "Solve quadratic equations by factoring and rebuild an equation from its solutions."),
         ("Хувьсагчид хувааж болохгүй. Задлаад үржигдэхүүн бүрийг тэгтэй тэнцүүлнэ.", "Never divide by the variable. Factor and set every factor equal to zero."))


@C.kind("direct", 1, [(-5, 3), (4, 6), (-7, -2)])
def _(r, q):
    cs = quad(r, q)
    return P(f"${pol(cs)} = 0$ тэгшитгэлийг бодоорой.", f"Solve ${pol(cs)} = 0$.",
             roots(r, q), [(roots(-q, -r), "solution-signs"), (m(f"x = {q}"), "solution-missing"), (m(f"x = {r}"), "solution-missing")],
             (f"${fac(-r, -q)} = 0$. Эндээс $x = {r}$ эсвэл $x = {q}$.", f"${fac(-r, -q)} = 0$. So $x = {r}$ or $x = {q}$."),
             (f"Үржвэр нь ${cs[2]}$, нийлбэр нь ${cs[1]}$ байх хоёр тоог олоорой.", f"Find two numbers with product ${cs[2]}$ and sum ${cs[1]}$."), root_ok(cs, r, q))


@C.kind("direct", 1, [("x^2 = 7x", [1, -7, 0], 7), ("x^2 = -4x", [1, 4, 0], -4), ("3x^2 = 12x", [3, -12, 0], 4)])
def _(t, cs, r):
    s = sorted((0, r))
    return P(f"${t}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all the solutions of ${t}$.",
             roots(*s), [(m(f"x = {r}"), "divided-by-x"), (roots(*sorted((0, -r))), "solution-signs"), (m("x = 0"), "solution-missing")],
             (f"${pol(cs)} = 0$, ${pol([cs[0], 0])}({lin(1, -r)}) = 0$. Эндээс $x = {s[0]}$ эсвэл $x = {s[1]}$.", f"${pol(cs)} = 0$, ${pol([cs[0], 0])}({lin(1, -r)}) = 0$. So $x = {s[0]}$ or $x = {s[1]}$."),
             ("Бүх гишүүнийг нэг талд шилжүүлээд $x$-ийг хаалтны өмнө гаргаарай.", "Move everything to one side and take out $x$."), root_ok(cs, 0, r))


@C.kind("figure", 2, [(40, 3, 5), (84, 5, 7), (54, 3, 6)])
def _(S_, d, r):
    p = 2 * (2 * r + d)
    return P(f"Зурагт тэгш өнцөгт хивсний талуудыг метрээр тэмдэглэжээ. Талбай нь ${S_}$ м². Периметрийг нь олоорой.", f"The figure shows the sides of a rectangular carpet in metres. Its area is ${S_}$ m². Find its perimeter.",
             (f"${p}$ м", f"${p}$ m"), [((f"${r}$ м", f"${r}$ m"), "not-asked", ("Энэ нь зөвхөн өргөн.", "That is only the width.")), ((f"${p//2}$ м", f"${p//2}$ m"), "not-asked", ("Энэ нь урт, өргөний нийлбэр. Периметр хоёр дахин их.", "That is length plus width. The perimeter is twice as much.")), ((f"${2*r + d + r}$ м", f"${2*r + d + r}$ m"), "slip", ("Дөрвөн талыг бүгдийг нэмээрэй.", "Add all four sides."))],
             (f"$x(x + {d}) = {S_}$, ${pol([1, d, -S_])} = 0$, ${fac(r + d, -r)} = 0$. Урт эерэг тул $x = {r}$. Талууд ${r}$ м ба ${r+d}$ м, периметр ${p}$ м.", f"$x(x + {d}) = {S_}$, ${pol([1, d, -S_])} = 0$, ${fac(r + d, -r)} = 0$. A length is positive, so $x = {r}$. The sides are ${r}$ m and ${r+d}$ m and the perimeter is ${p}$ m."),
             ("Талбайгаар тэгшитгэл зохиож эхлээд $x$-ийг олоорой.", "Write an equation for the area and find $x$ first."), [f"Eq({r}*({r} + {d}), {S_})", f"Eq(2*({r} + {r} + {d}), {p})"],
             fig=geo_fig({"a": (0, 0), "b": (6.4, 0), "c": (6.4, 3.6), "d": (0, 3.6)}, [seg("a", "b", f"x + {d}"), seg("b", "c"), seg("c", "d"), seg("d", "a", "x")], height=140))


@C.kind("direct", 3, [([2, -7, 3], Q(1, 2), 3, "(2x - 1)(x - 3)", 1), ([3, 5, -2], -2, Q(1, 3), "(3x - 1)(x + 2)", 1), ([5, -9, -2], Q(-1, 5), 2, "(5x + 1)(x - 2)", -1)])
def _(cs, r, q, f, z):
    a = cs[0]
    other = q if isinstance(r, Q) and r.q != 1 else r
    return P(f"${pol(cs)} = 0$ тэгшитгэлийг бодоорой. Зүүн талын нэг үржигдэхүүн нь ${lin(1, -other)}$.", f"Solve ${pol(cs)} = 0$. One factor of the left side is ${lin(1, -other)}$.",
             roots(r, q), [(roots(*sorted((z, other))), "leading-ignored"), (roots(-q, -r), "solution-signs"), (m(f"x = {other}"), "solution-missing")],
             (f"${f} = 0$. Эндээс $x = {rat(r)}$ эсвэл $x = {rat(q)}$.", f"${f} = 0$. So $x = {rat(r)}$ or $x = {rat(q)}$."),
             (f"Нөгөө хаалтын эхний гишүүн ${a}x$ байна.", f"The other bracket begins with ${a}x$."), root_ok(cs, r, q))


@C.kind("reverse", 2, [(-8, 3), (2, 4), (-5, -1)])
def _(b, r):
    q = -b - r
    return P(f"$x^2 {sg(b)}x + c = 0$ тэгшитгэлийн нэг шийд ${r}$. Нөгөө шийдийг олоорой.", f"One solution of $x^2 {sg(b)}x + c = 0$ is ${r}$. Find the other solution.",
             m(f"x = {q}"), [(m(f"x = {-q}"), "sign-lost"), (m(f"x = {r*q}"), "not-asked", ("Энэ нь $c$.", "That is $c$.")), (m(f"x = {b - r}"), "sign-lost", ("Шийдүүдийн тэмдэг хаалтан доторх тооных нь эсрэг байдгийг анхаараарай.", "A solution has the opposite sign to the number in its bracket.")), (m(f"x = {b}"), "not-asked", ("Энэ нь $x$-ийн коэффициент.", "That is the coefficient of $x$."))],
             (f"$x = {r}$ утгыг орлуулбал $c = {r*q}$. ${pol([1, b, r*q])} = {fac(-r, -q)}$ тул нөгөө шийд ${q}$.", f"Substituting $x = {r}$ gives $c = {r*q}$. ${pol([1, b, r*q])} = {fac(-r, -q)}$, so the other solution is ${q}$."),
             ("Мэдэгдэж байгаа шийдийг орлуулж $c$-г олоорой.", "Substitute the known solution to find $c$."), root_ok([1, b, r * q], r, q))


@C.kind("compare", 2, [((2, 3), (-4, 3), 3), ((-2, 5), (-6, -2), -2), ((-1, 4), (4, 7), 4)])
def _(u, v, k):
    c1, c2 = quad(*u), quad(*v)
    a, b = next(z for z in u if z != k), next(z for z in v if z != k)
    return P(f"${pol(c1)} = 0$ ба ${pol(c2)} = 0$ тэгшитгэлүүдийг хоёуланг нь хангах тоог олоорой.", f"What number is a solution of both ${pol(c1)} = 0$ and ${pol(c2)} = 0$?",
             m(f"x = {k}"), [(m(f"x = {a}"), "not-asked", ("Энэ тоо хоёр дахь тэгшитгэлийг хангахгүй.", "This number does not satisfy the second equation.")), (m(f"x = {b}"), "not-asked", ("Энэ тоо эхний тэгшитгэлийг хангахгүй.", "This number does not satisfy the first equation.")), (m(f"x = {-k}"), "solution-signs", ("Хаалтыг тэгтэй тэнцүүлэхэд тэмдэг солигдоно.", "The sign changes when a bracket is set equal to zero."))],
             (f"${fac(-u[0], -u[1])} = 0$ ба ${fac(-v[0], -v[1])} = 0$. Хоёуланд нь ${lin(1, -k)}$ үржигдэхүүн байгаа тул $x = {k}$.", f"${fac(-u[0], -u[1])} = 0$ and ${fac(-v[0], -v[1])} = 0$. Both have the factor ${lin(1, -k)}$, so $x = {k}$."),
             ("Хоёр тэгшитгэлийг задлаад ижил хаалтыг хайгаарай.", "Factor both and look for the same bracket."), root_ok(c1, k) + root_ok(c2, k) + [f"Ne({a}, {b})"])


@C.kind("reverse", 3, [((2, 3), 1), ((-1, 4), 2), ((3, 5), -1)])
def _(u, d):
    r, q = u
    c0, c1 = quad(r, q), quad(r + d, q + d)
    v = lambda cs: m(f"{pol(cs)} = 0")
    mn = f"{abs(d)}$ нэгжээр {'их' if d > 0 else 'бага'}"
    return P(f"${pol(c0)} = 0$ тэгшитгэлийн шийд бүрээс ${mn} шийдүүдтэй квадрат тэгшитгэл зохиож, стандарт хэлбэрт бичээрэй. $x^2$-ын коэффициент нь $1$ байна.", f"Each solution of a new quadratic equation is ${abs(d)}$ {'more' if d > 0 else 'less'} than a solution of ${pol(c0)} = 0$. Write the new equation in standard form with $1$ as the coefficient of $x^2$.",
             v(c1), [(v([1, -c1[1], c1[2]]), "solution-signs"), (v([1, c0[1] + d, c0[2] + d]), "wrong-idea", ("Коэффициентүүдийг биш, шийдүүдийг өөрчилнө.", "Change the solutions, not the coefficients.")), (v(quad(r - d, q - d)), "sign-lost", ("Шийдүүдийг эсрэг чиглэлд өөрчилжээ.", "The solutions were changed in the wrong direction.")), (v([1, c1[1], c0[2]]), "slip")],
             (f"Анхны шийдүүд ${r}$ ба ${q}$, шинэ шийдүүд ${r+d}$ ба ${q+d}$. ${fac(-r-d, -q-d)} = 0$, өөрөөр хэлбэл ${pol(c1)} = 0$.", f"The first solutions are ${r}$ and ${q}$, the new ones ${r+d}$ and ${q+d}$. ${fac(-r-d, -q-d)} = 0$, that is ${pol(c1)} = 0$."),
             ("Эхлээд өгсөн тэгшитгэлийг бодоорой.", "Solve the given equation first."), root_ok(c0, r, q) + root_ok(c1, r + d, q + d))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Бүтэн квадрат ялгах", "Completing the square"),
         ("Хариунд язгуур гарвал хураангуй язгуур хэлбэрээр, нарийвчлалтай утгаар нь бичнэ.", "When a root appears in the answer, leave it exact and simplified."),
         ("Бүтэн квадрат ялгаж квадрат тэгшитгэл бодох.", "Solve quadratic equations by completing the square."),
         ("Дунд коэффициентийн хагасын квадратыг хоёр талд нэмнэ.", "Add the square of half the middle coefficient to both sides."))


@D.kind("stripped-drill", 1, [(10,), (-14,), (5,)])
def _(b):
    h = Q(b, 2)
    return P(f"$x^2 {sg(b)}x$ илэрхийлэл дээр ямар тоо нэмбэл бүтэн квадрат болох вэ?", f"What number must be added to $x^2 {sg(b)}x$ to make a perfect square?",
             m(rat(h * h)), [(m(b * b), "b-not-halved", ("$x$-ийн коэффициентийг эхлээд хоёрт хуваах ёстой.", "The coefficient of $x$ must be halved first.")), (m(rat(abs(h))), "half-b-not-squared", ("$x$-ийн коэффициентийн хагасыг квадрат зэрэгт дэвшүүлээгүй байна.", "Half of the coefficient of $x$ was not squared.")), (m(rat(-h * h)), "sign-lost", ("Квадрат сөрөг байж болохгүй.", "A square cannot be negative.")), (m(rat(Q(b * b, 2))), "slip")],
             (f"${b}$ тооны хагас ${rat(h)}$, квадрат нь ${rat(h*h)}$. $x^2 {sg(b)}x + {rat(h*h)} = \\left({lin(1, h)}\\right)^2$.", f"Half of ${b}$ is ${rat(h)}$ and its square is ${rat(h*h)}$. $x^2 {sg(b)}x + {rat(h*h)} = \\left({lin(1, h)}\\right)^2$."),
             ("Эхлээд хагаслаад, дараа нь квадрат зэрэгт дэвшүүлээрэй.", "Halve first, then square."), [f"Eq(expand((x + Rational({h.p},{h.q}))**2 - x**2 - ({b})*x), Rational({(h*h).p},{(h*h).q}))"])


@D.kind("figure", 2, [(6, 40, 4), (10, 39, 3), (8, 65, 5)])
def _(b, S_, r):
    h = b // 2
    pts = {"a": (0, 0), "b": (3.2, 0), "c": (5, 0), "d": (5, 3.2), "e": (3.2, 3.2), "f": (3.2, 5), "g": (0, 5), "h": (0, 3.2), "k": (5, 5)}
    fig = geo_fig(pts, [polygon("a", "c", "d", "e", "f", "g", fill=True), seg("b", "e"), seg("h", "e"), seg("a", "b", "x"), seg("b", "c", str(h)), seg("h", "a", "x"), seg("g", "h", str(h)), seg("f", "k", dashed=True), seg("k", "d", dashed=True)], height=170)
    return P(f"$x$ талтай квадратын хоёр талд ${h}$ өргөнтэй тэгш өнцөгт залгажээ. Будсан хэсгийн талбай ${S_}$. Булангийн дутуу квадратыг нөхөх аргаар $x$-ийг олоорой.", f"Two rectangles of width ${h}$ are attached to a square of side $x$. The shaded area is ${S_}$. Fill in the missing corner square and find $x$.",
             m(r), [(m(r + h), "not-asked", ("Энэ нь нөхсөн том квадратын тал.", "That is the side of the completed large square.")), (m(-(r + b)), "does-not-fit", LEN), (m(S_ + h * h), "not-asked", ("Энэ нь нөхсөн том квадратын талбай.", "That is the area of the completed large square."))],
             (f"Булангийн квадрат ${h*h}$. $x^2 + {b}x + {h*h} = {S_} + {h*h}$, $(x + {h})^2 = {S_+h*h}$. Эерэг утга нь $x + {h} = {r+h}$, $x = {r}$.", f"The corner square is ${h*h}$. $x^2 + {b}x + {h*h} = {S_} + {h*h}$, $(x + {h})^2 = {S_+h*h}$. The positive value is $x + {h} = {r+h}$, so $x = {r}$."),
             ("Булангийн квадратын талбай хэд вэ? Том квадратынх хэд болох вэ?", "What is the area of the corner square? What does the large square become?"), [f"Eq({r}**2 + 2*{h}*{r}, {S_})", f"Eq(({r}+{h})**2, {S_ + h*h})"], fig=fig)


@D.kind("direct", 2, [(-6, 2), (8, 20), (-10, 11)])
def _(b, c):
    h = b // 2
    q = c - h * h
    return P(f"${pol([1, b, c])} = ({lin(1, h)})^2 + q$ тэнцэтгэл $x$-ийн бүх утгад үнэн. $q$-г олоорой.", f"${pol([1, b, c])} = ({lin(1, h)})^2 + q$ is true for every $x$. Find $q$.",
             m(q), [(m(c), "one-side-only", (f"Квадратыг нээхэд ${h*h}$ нэмэгддэг. Түүнийг хасаж тэнцүүлнэ.", f"Opening the square adds ${h*h}$. It has to be subtracted again.")), (m(c + h * h), "sign-lost"), (m(-q), "sign-lost"), (m(c - abs(h)), "half-b-not-squared")],
             (f"$({lin(1, h)})^2 = {pol([1, b, h*h])}$. ${h*h} + q = {c}$ тул $q = {q}$.", f"$({lin(1, h)})^2 = {pol([1, b, h*h])}$. Then ${h*h} + q = {c}$ gives $q = {q}$."),
             ("Баруун талын квадратыг нээгээд сул гишүүдийг тэнцүүлээрэй.", "Open the square on the right and match the constants."), [same(sy([1, b, c]), f"(x + ({h}))**2 + ({q})")])


@D.kind("direct", 2, [(-4, 1), (6, 2), (-10, 14)])
def _(b, c):
    h = b // 2
    d = h * h - c
    return P(f"${pol([1, b, c])} = 0$ тэгшитгэлийг бүтэн квадрат ялгаж бодоорой. Хариуг язгууртай нь үлдээгээрэй.", f"Solve ${pol([1, b, c])} = 0$ by completing the square. Leave the root in the answer.",
             m(pmr(-h, d)), [(m(pmr(h, d)), "solution-signs", ("Хаалтан доторх тоог шилжүүлэхэд тэмдэг нь солигдоно.", "The number in the bracket changes its sign when it moves.")), (m(f"x = {-h} + {rs(d)}"), "solution-missing"), (m(pmr(-h, h * h + c)), "not-moved"), (m(pmr(-b, d)), "b-not-halved")],
             (f"$x^2 {sg(b)}x = {-c}$, $x^2 {sg(b)}x + {h*h} = {d}$, $({lin(1, h)})^2 = {d}$. Эндээс ${pmr(-h, d)}$.", f"$x^2 {sg(b)}x = {-c}$, $x^2 {sg(b)}x + {h*h} = {d}$, $({lin(1, h)})^2 = {d}$. So ${pmr(-h, d)}$."),
             (f"Сул гишүүнийг шилжүүлээд хоёр талд ${h*h}$ нэмээрэй.", f"Move the constant, then add ${h*h}$ to both sides."), root_ok([1, b, c], f"{-h} + sqrt({d})", f"{-h} - sqrt({d})"))


@D.kind("find-the-mistake", 2, [(8, 9, 5), (-6, 16, 5), (2, 8, 3)])
def _(b, k, s):
    h = b // 2
    r, q = -h - s, -h + s
    T = lambda x, y: table([x, y], [["$1$", m(f"x^2 {sg(b)}x = {k}")], ["$2$", m(f"x^2 {sg(b)}x + {h*h} = {k}")], ["$3$", m(f"({lin(1, h)})^2 = {k}")]])
    t = int(k ** 0.5)
    bad = roots(-h - t, -h + t) if t * t == k else m(f"x = {-h} \\pm 2{rs(2)}")
    return P(f"Хүслэн ${pol([1, b, -k])} = 0$ тэгшитгэлийг ингэж бодож эхэлжээ.{T('Алхам', 'Бичсэн нь')}Алдааг засаад зөв шийдүүдийг олоорой.", f"Khuslen began to solve ${pol([1, b, -k])} = 0$ like this.{T('Step', 'Written')}Correct the mistake and find the right solutions.",
             roots(r, q), [(bad, "one-side-only"), (roots(-q, -r), "solution-signs"), (m(f"x = {q}"), "solution-missing")],
             (f"$2$-р алхамд баруун талд ${h*h}$ нэмээгүй байна. Зөв нь $({lin(1, h)})^2 = {k} + {h*h} = {s*s}$. ${lin(1, h)} = \\pm {s}$ тул $x = {r}$ эсвэл $x = {q}$.", f"In step $2$ the number ${h*h}$ was not added on the right. It should be $({lin(1, h)})^2 = {k} + {h*h} = {s*s}$. Then ${lin(1, h)} = \\pm {s}$, so $x = {r}$ or $x = {q}$."),
             ("Хоёр талд ижил тоо нэмсэн эсэхийг шалгаарай.", "Check that the same number was added to both sides."), root_ok([1, b, -k], r, q))


@D.kind("reverse", 3, [(5, 3), (-2, 7), (3, 11)])
def _(p, d):
    b, c = -2 * p, p * p - d
    v = lambda x, y: m(f"b = {x},\\ c = {y}")
    return P(f"$x^2 + bx + c = 0$ тэгшитгэлийн шийдүүд ${pmr(p, d)}$. $b$ ба $c$-г олоорой.", f"The solutions of $x^2 + bx + c = 0$ are ${pmr(p, d)}$. Find $b$ and $c$.",
             v(b, c), [(v(-b, c), "solution-signs", ("Шийд нь $r$ бол хаалт нь $x - r$ байна.", "If a solution is $r$, its bracket is $x - r$.")), (v(b, p * p + d), "not-moved"), (v(-p, c), "slip", ("Квадратын дунд гишүүн хоёр дахин авсан үржвэр байна.", "The middle term of a square is twice the product."))],
             (f"${lin(1, -p)} = \\pm {rs(d)}$, $({lin(1, -p)})^2 = {d}$. Хаалтыг нээвэл ${pol([1, b, p*p])} = {d}$, эндээс ${pol([1, b, c])} = 0$.", f"${lin(1, -p)} = \\pm {rs(d)}$, $({lin(1, -p)})^2 = {d}$. Opening the square gives ${pol([1, b, p*p])} = {d}$, that is ${pol([1, b, c])} = 0$."),
             ("Алхмуудыг буцаагаарай: язгуураас өмнө ямар квадрат байсан бэ?", "Go backwards: what square was there before the root was taken?"), root_ok([1, b, c], f"{p} + sqrt({d})", f"{p} - sqrt({d})"))


@D.kind("explain", 3, [(4, 7), (-6, 10), (2, 6)])
def _(b, c):
    h = b // 2
    q = c - h * h
    return P(f"${pol([1, b, c])} = 0$ тэгшитгэл бодит шийдгүй. Бүтэн квадрат ялгаж шалтгааныг тайлбарлаарай.", f"${pol([1, b, c])} = 0$ has no real solution. Complete the square and explain why.",
             (f"$({lin(1, h)})^2 = {-q}$, квадрат сөрөг байж болохгүй", f"$({lin(1, h)})^2 = {-q}$, a square cannot be negative"),
             [((f"${c}$ бүтэн квадрат биш", f"${c}$ is not a perfect square"), "wrong-idea", ("Шийд нь язгууртай байж болох тул энэ шалтгаан болохгүй.", "Solutions may contain roots, so this is not a reason.")), (("Бүхэл тоогоор задрахгүй", "It does not factor with integers"), "wrong-idea", ("Бүхэл тоогоор задрахгүй тэгшитгэл ч язгууртай шийдтэй байж болно.", "An equation that does not factor may still have solutions with roots.")), (("Бүх коэффициент нь тэг биш", "None of its coefficients is zero"), "wrong-idea", ("Ийм тэгшитгэл олон бий, шийдтэй нь ч бий.", "Many such equations do have solutions."))],
             (f"$x^2 {sg(b)}x + {h*h} = {-c} + {h*h}$, $({lin(1, h)})^2 = {-q}$. Бодит тооны квадрат сөрөг байдаггүй.", f"$x^2 {sg(b)}x + {h*h} = {-c} + {h*h}$, $({lin(1, h)})^2 = {-q}$. The square of a real number is never negative."),
             ("Сул гишүүнийг шилжүүлээд хоёр талд ижил тоо нэмээрэй.", "Move the constant and add the same number to both sides."), [same(sy([1, b, c]), f"(x + ({h}))**2 + {q}"), f"{q} > 0"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Квадрат тэгшитгэлийн томьёо", "The quadratic formula"),
         ("Томьёонд коэффициентүүдийг тэмдэгтэй нь орлуулна. Хариуг нарийвчлалтай утгаар нь бичнэ.", "Use the coefficients with their signs. Give exact answers."),
         ("Квадрат тэгшитгэлийг томьёогоор бодох.", "Solve quadratic equations with the formula."),
         ("Эхлээд дискриминантыг, дараа нь хоёр шийдийг бодно.", "Work out the discriminant first, then the two solutions."))


@E.kind("stripped-drill", 1, [(2, -5, -3), (3, -2, -1), (1, -6, 4)])
def _(a, b, c):
    d = b * b - 4 * a * c
    return P(f"${pol([a, b, c])} = 0$ тэгшитгэлийн дискриминант $D = b^2 - 4ac$ утгыг олоорой. Тэгшитгэлийг бодох шаардлагагүй.", f"Find the discriminant $D = b^2 - 4ac$ of ${pol([a, b, c])} = 0$. Do not solve the equation.",
             m(d), [(m(b * b + 4 * a * c), "ac-sign"), (m(-b * b - 4 * a * c), "square-sign"), (m(b * b), "not-asked", ("$4ac$ үржвэрийг тооцоогүй байна.", "The product $4ac$ was left out.")), (m(d + 4), "slip", ("Тооцоогоо дахин шалгаарай.", "Check the arithmetic again."))],
             (f"$D = {par(b)}^2 - 4 \\cdot {a} \\cdot {par(c)} = {d}$.",) * 2,
             ("$b$ ба $c$-г тэмдэгтэй нь аваарай.", "Take $b$ and $c$ with their signs."), [f"Eq(discriminant({sy([a, b, c])}, x), {d})"])


@E.kind("direct", 2, [(2, 5, -3), (3, -1, -2), (4, 4, -3)])
def _(a, b, c):
    s = int((b * b - 4 * a * c) ** 0.5)
    r, q = Q(-b - s, 2 * a), Q(-b + s, 2 * a)
    return P(f"${pol([a, b, c])} = 0$ тэгшитгэлийг томьёогоор бодоорой.", f"Solve ${pol([a, b, c])} = 0$ with the quadratic formula.",
             roots(r, q), [(roots(-q, -r), "b-sign"), (roots(2 * r, 2 * q), "divide-by-a"), (m(f"x = {rat(q)}"), "solution-missing")],
             (f"$D = {s*s}$, $x = {F(f'{-b} \\pm {s}', 2*a)}$. Эндээс $x = {rat(r)}$ эсвэл $x = {rat(q)}$.", f"$D = {s*s}$, $x = {F(f'{-b} \\pm {s}', 2*a)}$. So $x = {rat(r)}$ or $x = {rat(q)}$."),
             ("Эхлээд $b^2 - 4ac$ утгыг бодоорой.", "Work out $b^2 - 4ac$ first."), root_ok([a, b, c], r, q))


@E.kind("direct", 3, [((1, 3, 1), -3, 1, 5, 2), ((2, -4, -1), 2, 1, 6, 2), ((3, 2, -2), -1, 1, 7, 3)])
def _(cs, p, k, n, d):
    a, b, c = cs
    D_ = b * b - 4 * a * c
    v = lambda x, y, z: m(f"x = {F(f'{x} \\pm {rs(y)}', z)}")
    g = 2 * a // d
    red = "" if g == 1 else f" = {F(f'{-b} \\pm {g}{rs(n)}', 2*a)}"
    return P(f"${pol(cs)} = 0$ тэгшитгэлийг бодоорой. Хариуг нэг бутархайгаар, язгууртай нь бичээрэй.", f"Solve ${pol(cs)} = 0$. Write the answer as one fraction and keep the root.",
             v(p, n, d), [(v(-p, n, d), "b-sign"), (m(f"x = {p} \\pm {F(rs(n), d)}"), "root-part-only"), (v(p, n, 2 * d), "slip", ("Хуваарьт $2a$ байгаа эсэх, хураахдаа гурван тоог бүгдийг хуваасан эсэхээ шалгаарай.", "Check that the bottom is $2a$ and that all parts were divided when simplifying."))],
             (f"$D = {D_}$, $x = {F(f'{-b} \\pm {rs(D_)}', 2*a)}{red}{'' if g == 1 else ' = ' + F(f'{p} \\pm {rs(n)}', d)}$.",) * 2,
             ("$a$, $b$, $c$-г тэмдэгтэй нь бичиж аваарай. Язгуурыг хураангуйлж болох уу?", "Write down $a$, $b$, $c$ with signs. Can the root be simplified?"), root_ok(cs, f"({p} + sqrt({n}))/{d}", f"({p} - sqrt({n}))/{d}"))


@E.kind("reverse", 2, [(2, 3, -5), (1, -7, -4), (3, -4, -2)])
def _(a, b, c):
    v = lambda x, y, z: m(f"a = {x},\\ b = {y},\\ c = {z}")
    e = F(f"{-b} \\pm {rs(f'{b*b} + {-4*a*c}')}", 2 * a)
    return P(f"$ax^2 + bx + c = 0$ тэгшитгэлийг томьёогоор бодоход $x = {e}$ гэсэн мөр гарчээ. $a$, $b$, $c$-г олоорой.", f"The formula for $ax^2 + bx + c = 0$ gave $x = {e}$. Find $a$, $b$ and $c$.",
             v(a, b, c), [(v(2 * a, b, c), "divide-by-a", ("Хуваарьт $a$ биш, $2a$ байдаг.", "The bottom holds $2a$, not $a$.")), (v(a, -b, c), "b-sign"), (v(a, b, -c), "ac-sign")],
             (f"$2a = {2*a}$, $a = {a}$. $-b = {-b}$, $b = {b}$. $-4ac = {-4*a*c}$, $c = {c}$.",) * 2,
             ("Хуваарь нь $2a$. Дараа нь $-b$ ба $-4ac$ хэдтэй тэнцүүг хараарай.", "The bottom is $2a$. Then look at $-b$ and at $-4ac$."), [f"Eq(-4*{a}*({c}), {-4*a*c})", f"Eq(discriminant({sy([a, b, c])}, x), {b*b - 4*a*c})"])


@E.kind("direct", 2, [(Q(1, 2), -1, -4), (Q(1, 3), 1, -6), (Q(1, 4), -1, -3)])
def _(a, b, c):
    n = a.q
    cs = [1, n * b, n * c]
    s = int((cs[1] ** 2 - 4 * cs[2]) ** 0.5)
    r, q = (-cs[1] - s) // 2, (-cs[1] + s) // 2
    e = f"\\frac{{x^2}}{{{n}}} {'+' if b > 0 else '-'} x {sg(c)}"
    return P(f"${e} = 0$ тэгшитгэлийг бодоорой.", f"Solve ${e} = 0$.",
             roots(r, q), [(roots(-q, -r), "b-sign"), (m(f"x = {q}"), "solution-missing"), (roots(r * n, q * n), "slip", (f"Хоёр талыг ${n}$ тоогоор үржүүлэхэд шийд өөрчлөгдөхгүй.", f"Multiplying both sides by ${n}$ does not change the solutions."))],
             (f"Хоёр талыг ${n}$ тоогоор үржүүлбэл ${pol(cs)} = 0$. $D = {s*s}$, $x = {F(f'{-cs[1]} \\pm {s}', 2)}$. Эндээс $x = {r}$ эсвэл $x = {q}$.", f"Multiply both sides by ${n}$: ${pol(cs)} = 0$. $D = {s*s}$, $x = {F(f'{-cs[1]} \\pm {s}', 2)}$. So $x = {r}$ or $x = {q}$."),
             ("Эхлээд бутархайгүй болгоорой. Гишүүн бүрийг үржүүлнэ.", "Clear the fraction first. Multiply every term."), [f"Eq(({z})**2/{n} + ({b})*({z}) + ({c}), 0)".replace(f"({z})**2/{n}", f"Rational({z*z}, {n})") for z in (r, q)])


@E.kind("compare", 3, [(2, -7), (-6, -5), (-2, -9)])
def _(b, c):
    h, d = -b // 2, b * b // 4 - c
    k = int(d ** 0.5)
    lo = h + k
    v = lambda x: m(f"{x},\\ {x+1}")
    return P(f"${pol([1, b, c])} = 0$ тэгшитгэлийн эерэг шийд ямар хоёр дараалсан бүхэл тооны хооронд байх вэ? Тооны машин бүү ашиглаарай.", f"Between what two consecutive integers is the positive solution of ${pol([1, b, c])} = 0$? Do not use a calculator.",
             v(lo), [(v(k), "not-asked", (f"Энэ нь зөвхөн ${rs(d)}$ тооны байрлал.", f"That is only where ${rs(d)}$ lies.")), (v(k - h), "b-sign"), (v(lo + 1), "slip"), (v(lo + 2), "slip"), (v(lo + 3), "slip")],
             (f"$x = {h} + {rs(d)}$. ${k}^2 < {d} < {k+1}^2$ тул ${k} < {rs(d)} < {k+1}$. Эндээс ${lo} < x < {lo+1}$.", f"$x = {h} + {rs(d)}$. ${k}^2 < {d} < {k+1}^2$, so ${k} < {rs(d)} < {k+1}$ and ${lo} < x < {lo+1}$."),
             ("Шийдийг язгуураар бичээд, язгуурыг хоёр бүхэл тооны хооронд байрлуулаарай.", "Write the solution with a root and place the root between two integers."), [f"{h} + sqrt({d}) > {lo}", f"{h} + sqrt({d}) < {lo+1}"] + root_ok([1, b, c], f"{h} + sqrt({d})"))


@E.kind("figure", 3, [(4, 10), (6, 10), (2, 6)])
def _(b, S_):
    h, d = b // 2, b * b // 4 + S_
    return P(f"Зурагт тэгш өнцөгт самбарын талуудыг метрээр тэмдэглэжээ. Талбай нь ${S_}$ м². Өргөн $x$-ийн нарийвчилсан утгыг язгууртай нь бичээрэй.", f"The figure shows the sides of a rectangular board in metres. Its area is ${S_}$ m². Write the exact value of its width $x$, keeping the root.",
             m(f"{-h} + {rs(d)}"), [(m(f"{h} + {rs(d)}"), "not-asked", (f"Энэ нь урт, өөрөөр хэлбэл $x + {b}$.", f"That is the length, $x + {b}$.")), (m(f"{-h} - {rs(d)}"), "does-not-fit", LEN), (m(f"{-b} + {rs(d)}"), "b-not-halved")],
             (f"$x(x + {b}) = {S_}$, ${pol([1, b, -S_])} = 0$, $x = {-h} \\pm {rs(d)}$. Урт эерэг тул $x = {-h} + {rs(d)}$.", f"$x(x + {b}) = {S_}$, ${pol([1, b, -S_])} = 0$, $x = {-h} \\pm {rs(d)}$. A length is positive, so $x = {-h} + {rs(d)}$."),
             ("Талбайгаар тэгшитгэл зохиогоод хоёр шийдийн тэмдгийг шалгаарай.", "Write an equation for the area and check the signs of both solutions."), root_ok([1, b, -S_], f"{-h} + sqrt({d})") + [f"{-h} + sqrt({d}) > 0"],
             fig=geo_fig({"a": (0, 0), "b": (6.4, 0), "c": (6.4, 2.8), "d": (0, 2.8)}, [seg("a", "b", f"x + {b}"), seg("b", "c"), seg("c", "d"), seg("d", "a", "x")], height=130))


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Дискриминант ба шийдийн тоо", "The discriminant and the number of solutions"),
          ("Бодит шийдийн тоог асууж байна. Тэгшитгэлийг бүтэн бодох шаардлагагүй.", "These ask about the number of real solutions. A full solution is not needed."),
          ("Дискриминант ба график ашиглан шийдийн тоог олох, параметрийг тодорхойлох.", "Count solutions with the discriminant or a graph, and find a parameter."),
          ("Дискриминант эерэг бол хоёр, тэг бол нэг, сөрөг бол шийдгүй.", "Positive discriminant: two solutions. Zero: one. Negative: none."))


@G_.kind("direct", 1, [(2, -3, 2, 0), (4, -12, 9, 1), (3, 5, -1, 2)])
def _(a, b, c, n):
    d = b * b - 4 * a * c
    s = {0: ("$D < 0$ тул бодит шийд байхгүй", "$D < 0$, so there are no real solutions"), 1: ("$D = 0$ тул нэг шийдтэй", "$D = 0$, so there is one solution"), 2: ("$D > 0$ тул хоёр шийдтэй", "$D > 0$, so there are two solutions")}[n]
    w = [(m(k), "count-wrong") for k in range(3) if k != n]
    return P(f"${pol([a, b, c])} = 0$ тэгшитгэл хэдэн бодит шийдтэй вэ? Тоог нь бичээрэй.", f"How many real solutions does ${pol([a, b, c])} = 0$ have? Write the number.",
             m(n), w + [(m(d if d > 2 else 3), "not-asked", ("Шийдийн тоог асууж байна. Квадрат тэгшитгэл хоёроос олон шийдгүй.", "The number of solutions is asked. A quadratic equation has at most two."))],
             (f"$D = {par(b)}^2 - 4 \\cdot {a} \\cdot {par(c)} = {d}$. {s[0]}.", f"$D = {par(b)}^2 - 4 \\cdot {a} \\cdot {par(c)} = {d}$. {s[1]}."),
             ("$b^2 - 4ac$ утгын тэмдгийг олоорой.", "Find the sign of $b^2 - 4ac$."), [f"Eq(discriminant({sy([a, b, c])}, x), {d})", f"Eq(count_roots({sy([a, b, c])}), {n})"])


@G_.kind("figure", 2, [(1, 2, -3), (1, -1, -2), (-1, 1, 4)])
def _(a, h, k):
    f = lambda x: a * (x - h) ** 2 + k
    c = a * h * h + k
    Y = (-4, 6) if a > 0 else (-6, 5)
    X = (min(h - 3, -1), max(h + 3, 1))
    return P("$y = f(x)$ функцийн график өгөгдсөн. $k$-ийн ямар утганд $f(x) = k$ тэгшитгэл яг нэг шийдтэй байх вэ?", "The graph shows $y = f(x)$. For what value of $k$ does $f(x) = k$ have exactly one solution?",
             m(k), [(m(h), "swapped", ("Энэ нь тэр үеийн шийд $x$. $k$ бол $y$-ийн утга.", "That is the solution $x$. $k$ is a value of $y$.")), (m(0), "wrong-idea", ("$y = 0$ шулуун графикийг хоёр цэгт огтолж байна.", "The line $y = 0$ meets the graph at two points.")), (m(c), "wrong-idea", (f"$y = {c}$ шулуун графикийг хоёр цэгт огтолж байна.", f"The line $y = {c}$ meets the graph at two points.")), (m(k + a), "slip", ("Энэ өндөрт хэвтээ шулуун графикийг хоёр цэгт огтолно.", "At this height a horizontal line meets the graph at two points.")), (m(k + 3 * a), "slip", ("Энэ өндөрт хэвтээ шулуун графикийг хоёр цэгт огтолно.", "At this height a horizontal line meets the graph at two points."))],
             (f"$f(x) = k$ тэгшитгэлийн шийд нь $y = k$ хэвтээ шулуун ба графикийн огтлолцол. $y = {k}$ шулуун графиктай ганц цэгт нийлнэ.", f"The solutions of $f(x) = k$ are where the horizontal line $y = k$ meets the graph. The line $y = {k}$ meets it at a single point."),
             ("$y = k$ хэвтээ шулууныг дээш, доош хөдөлгөж төсөөлөөрэй.", "Imagine the horizontal line $y = k$ sliding up and down."), [f"Eq(count_roots({a}*(x - ({h}))**2 + ({k}) - ({k})), 1)"] + ([f"Eq(count_roots({a}*(x - ({h}))**2 + ({k}) - ({z})), 2)" for z in (0, c)]), fig=parabola(f, X, Y))


@G_.kind("reverse", 2, [(1, 6), (1, -10), (2, 8)])
def _(a, b):
    k = Q(b * b, 4 * a)
    e = f"{pol([a, b, 0])} + k"
    return P(f"${e} = 0$ тэгшитгэл яг нэг шийдтэй бол $k$-г олоорой.", f"${e} = 0$ has exactly one solution. Find $k$.",
             m(k), [(m(b * b), "slip", ("$4ac$ үржвэрийн $4a$ хэсгийг мартжээ.", "The $4a$ in $4ac$ was forgotten.")), (m(-k), "sign-lost"), (m(rat(Q(b, 2 * a))), "half-b-not-squared", ("Энэ тоо $D = 0$ болгохгүй. Орлуулж шалгаарай.", "This number does not make $D = 0$. Check by substituting.")), (m(k + 1), "slip")],
             (f"$D = {par(b)}^2 - 4 \\cdot {a} \\cdot k = 0$, ${4*a}k = {b*b}$, $k = {k}$.",) * 2, ("Нэг шийдтэй байхад дискриминант хэдтэй тэнцүү вэ?", "What is the discriminant when there is one solution?"), [f"Eq(discriminant({a}*x**2 + ({b})*x + {k}, x), 0)"])


@G_.kind("reverse", 2, [(1, 4), (2, 3), (1, 5)])
def _(a, c):
    e = f"{pol([a*a, 0, 0])} + kx + {c*c}"
    k = 2 * a * c
    return P(f"${e} = 0$ тэгшитгэл яг нэг шийдтэй байх $k$-ийн бүх утгыг олоорой.", f"Find all values of $k$ for which ${e} = 0$ has exactly one solution.",
             m(f"k = \\pm {k}"), [(m(f"k = {k}"), "negative-root-lost", ("$k$ сөрөг байх тохиолдлыг орхижээ.", "The case of a negative $k$ was left out.")), (m(f"k = \\pm {a*c}"), "slip", (f"$k^2 = {k*k}$ байх ёстой.", f"It should be that $k^2 = {k*k}$.")), (m(f"k = \\pm {k*k}"), "not-rooted")],
             (f"$D = k^2 - 4 \\cdot {a*a} \\cdot {c*c} = 0$, $k^2 = {k*k}$, $k = \\pm {k}$.",) * 2, ("Дискриминантыг $k$-аар бичээд тэгтэй тэнцүүлээрэй.", "Write the discriminant with $k$ and set it equal to zero."), [f"Eq(discriminant({a*a}*x**2 + ({z})*x + {c*c}, x), 0)" for z in (k, -k)])


@G_.kind("figure", 2, [((1, -2, -3), (1, 1), -1, 4), ((1, 0, -1), (1, 1), -1, 2), ((-1, 0, 4), (1, -2), -3, 2)])
def _(cs, l, r, q):
    f = lambda x: cs[0] * x * x + cs[1] * x + cs[2]
    g = lambda x: l[0] * x + l[1]
    X, Y = ((-3, 5), (-5, 6)) if q == 4 else ((-4, 4), (-3, 6)) if cs[0] > 0 else ((-4, 4), (-6, 5))
    z = (-1, 3) if q == 4 else (-1, 1) if cs[0] > 0 else (-2, 2)
    ys = sorted((g(r), g(q)))
    return P(f"$y = {pol(cs)}$ ба $y = {lin(*l)}$ функцийн графикууд өгөгдсөн. ${pol(cs)} = {lin(*l)}$ тэгшитгэлийг графикаар бодоорой.", f"The graphs show $y = {pol(cs)}$ and $y = {lin(*l)}$. Solve ${pol(cs)} = {lin(*l)}$ from the graphs.",
             roots(r, q), [(roots(*z), "not-asked", ("Эдгээр нь зөвхөн зүүн талыг тэг болгоно. Хоёр график огтлолцох цэгийг хараарай.", "These make only the left side zero. Look where the two graphs meet.")), (roots(*ys), "swapped", ("Эдгээр нь огтлолцлын цэгүүдийн $y$ координат.", "These are the $y$-coordinates of the meeting points.")), (m(f"x = {q}"), "solution-missing")],
             (f"Графикууд $({r},\\ {g(r)})$ ба $({q},\\ {g(q)})$ цэгт огтлолцоно. Шийд нь эдгээр цэгийн $x$ координат: ${r}$ ба ${q}$.", f"The graphs meet at $({r},\\ {g(r)})$ and $({q},\\ {g(q)})$. The solutions are the $x$-coordinates ${r}$ and ${q}$."),
             ("Хоёр тал тэнцүү байх цэгүүд графикууд дээр хаана байна вэ?", "Where on the graphs are the two sides equal?"), root_ok([cs[0], cs[1] - l[0], cs[2] - l[1]], r, q), fig=plane(x=X, y=Y, paths=curve(f, X, Y), lines=[l]))


@G_.kind("reverse", 3, [("x^2 - 4x + k", "x**2 - 4*x + k", ">", 4, "(-4)^2 - 4k", "4k > 16"), ("x^2 + 6x + k", "x**2 + 6*x + k", ">", 9, "6^2 - 4k", "4k > 36"), ("x^2 + 2x - k", "x**2 + 2*x - k", "<", -1, "2^2 + 4k", "4k < -4")])
def _(e, s, op, k, d, z):
    o = "<" if op == ">" else ">"
    return P(f"$k$ ямар байвал ${e} = 0$ тэгшитгэл бодит шийдгүй байх вэ? Хариуг тэнцэтгэл биш хэлбэрээр бичээрэй.", f"For what $k$ does ${e} = 0$ have no real solution? Write the answer as an inequality.",
             m(f"k {op} {k}"), [(m(f"k {o} {k}"), "count-wrong", ("Энэ үед $D > 0$ бөгөөд хоёр шийд гарна.", "Then $D > 0$ and there are two solutions.")), (m(f"k {'\\ge' if op == '>' else '\\le'} {k}"), "count-wrong", (f"$k = {k}$ үед $D = 0$, нэг шийд гарна.", f"At $k = {k}$, $D = 0$ and there is one solution.")), (m(f"k {op} {4*k}"), "slip", ("$k$-ийн коэффициентэд хуваагаагүй байна.", "The coefficient of $k$ was not divided out."))],
             (f"$D < 0$ байх ёстой: ${d} < 0$. Эндээс ${z}$, $k {op} {k}$.", f"We need $D < 0$: ${d} < 0$. So ${z}$ and $k {op} {k}$."),
             ("Шийдгүй байхад дискриминант ямар тэмдэгтэй вэ?", "What sign does the discriminant have when there is no solution?"), [f"Eq(discriminant({s}, x).subs(k, {k}), 0)", f"discriminant({s}, x).subs(k, {k + (1 if op == '>' else -1)}) < 0", f"discriminant({s}, x).subs(k, {k - (1 if op == '>' else -1)}) > 0"])


@G_.kind("explain", 3, [
    (("$a$ ба $c$ эсрэг тэмдэгтэй бол $ax^2 + bx + c = 0$ тэгшитгэл хоёр бодит шийдтэй", "if $a$ and $c$ have opposite signs, then $ax^2 + bx + c = 0$ has two real solutions"), ("Үргэлж үнэн, $D > 0$", "Always, $D > 0$"),
     [(("Заримдаа, $b > 0$ үед", "Sometimes, when $b > 0$"), "not-true", ("$b$ ямар ч байсан $b^2$ сөрөг биш.", "Whatever $b$ is, $b^2$ is not negative.")), (("Хэзээ ч үнэн биш", "Never"), "not-true", ("$x^2 - 1 = 0$ тэгшитгэлийг шалгаарай.", "Test $x^2 - 1 = 0$.")), (("Заримдаа, $b = 0$ үед", "Sometimes, when $b = 0$"), "not-true", ("$b \\ne 0$ үед ч $D$ эерэг хэвээр. $x^2 + x - 2 = 0$ тэгшитгэлийг шалгаарай.", "$D$ stays positive when $b \\ne 0$ too. Test $x^2 + x - 2 = 0$."))],
     ("$ac < 0$ тул $-4ac > 0$. $b^2 \\ge 0$ тул $D = b^2 - 4ac > 0$, хоёр шийд гарна.", "$ac < 0$, so $-4ac > 0$. Since $b^2 \\ge 0$, $D = b^2 - 4ac > 0$ and there are two solutions."), ["Eq(count_roots(x**2 - 1), 2)", "Eq(count_roots(-3*x**2 + 5*x + 2), 2)", "Eq(count_roots(2*x**2 - 7*x - 1), 2)"]),
    (("$D = 0$ бол $ax^2 + bx + c = 0$ тэгшитгэлийн шийд нь $x = 0$", "if $D = 0$, then the solution of $ax^2 + bx + c = 0$ is $x = 0$"), ("Заримдаа, $b = 0$ үед", "Sometimes, when $b = 0$"),
     [(("Үргэлж үнэн", "Always"), "not-true", ("$x^2 - 6x + 9 = 0$ үед $D = 0$, харин шийд нь $3$.", "For $x^2 - 6x + 9 = 0$, $D = 0$ but the solution is $3$.")), (("Хэзээ ч үнэн биш", "Never"), "not-true", ("$x^2 = 0$ тэгшитгэлийг шалгаарай.", "Test $x^2 = 0$.")), (("Энэ үед шийд байхгүй", "There is no solution then"), "count-wrong", ("$D = 0$ үед яг нэг шийд байна.", "When $D = 0$ there is exactly one solution."))],
     ("$D = 0$ үед томьёо $x = -\\frac{b}{2a}$ болно. Энэ нь зөвхөн $b = 0$ үед тэг.", "When $D = 0$ the formula gives $x = -\\frac{b}{2a}$. This is zero only when $b = 0$."), ["Eq(discriminant(x**2 - 6*x + 9, x), 0)", "Eq(3**2 - 6*3 + 9, 0)", "Eq(discriminant(x**2, x), 0)"]),
    (("$a$ ба $c$ хоёулаа эерэг бол $ax^2 + bx + c = 0$ тэгшитгэл бодит шийдгүй", "if $a$ and $c$ are both positive, then $ax^2 + bx + c = 0$ has no real solution"), ("Заримдаа, $b^2 < 4ac$ үед", "Sometimes, when $b^2 < 4ac$"),
     [(("Үргэлж үнэн", "Always"), "not-true", ("$x^2 + 5x + 4 = 0$ тэгшитгэл $-1$ ба $-4$ гэсэн шийдтэй.", "$x^2 + 5x + 4 = 0$ has the solutions $-1$ and $-4$.")), (("Хэзээ ч үнэн биш", "Never"), "not-true", ("$x^2 + 1 = 0$ тэгшитгэлийг шалгаарай.", "Test $x^2 + 1 = 0$.")), (("Зөвхөн $b = 0$ үед", "Only when $b = 0$"), "not-true", ("$x^2 + x + 1 = 0$ тэгшитгэл бас шийдгүй.", "$x^2 + x + 1 = 0$ has no solution either."))],
     ("$D = b^2 - 4ac$ сөрөг байхын тулд $b^2 < 4ac$ байх ёстой. $x^2 + x + 1 = 0$ шийдгүй, $x^2 + 5x + 4 = 0$ хоёр шийдтэй.", "$D = b^2 - 4ac$ is negative only when $b^2 < 4ac$. $x^2 + x + 1 = 0$ has no solution, $x^2 + 5x + 4 = 0$ has two."), ["Eq(count_roots(x**2 + x + 1), 0)", "Eq(count_roots(x**2 + 5*x + 4), 2)", "Eq(count_roots(x**2 + 1), 0)"])])
def _(c, ans, wrong, why, ck):
    return P(f"«{c[0]}» гэсэн батламж үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү? Шалтгаан эсвэл нөхцөлийг бичээрэй.", f"Is this claim always, sometimes or never true: “{c[1]}”? Give the reason or the condition.",
             ans, wrong, why, ("$D = b^2 - 4ac$ илэрхийллийн тэмдгийг бодоорой.", "Think about the sign of $D = b^2 - 4ac$."), ck)


# ---------------------------------------------------------------- G
H_ = Part("G", 3, ("Өгүүлбэртэй бодлого", "Word problems"),
          ("Үл мэдэгдэгчийг тэмдэглэж, тэгшитгэл зохиож бодоод, шийд нь бодлогод тохирохыг шалгана.", "Name the unknown, write an equation, solve it, and check that the solution fits the story."),
          ("Бодит нөхцөлөөс квадрат тэгшитгэл зохиож бодох.", "Write and solve a quadratic equation from a real situation."),
          ("Тэгшитгэлийн хоёр шийдийг хоёуланг нь бодлогын нөхцөлтэй тулгана.", "Test both solutions of the equation against the story."))


@H_.kind("modelling", 1, [(1, 72, 8, ("Дараалсан хоёр эерэг бүхэл тооны", "Two consecutive positive integers have")), (2, 168, 12, ("Дараалсан хоёр эерэг тэгш тооны", "Two consecutive positive even numbers have")), (2, 143, 11, ("Дараалсан хоёр эерэг сондгой тооны", "Two consecutive positive odd numbers have"))])
def _(d, p, r, w):
    v = lambda a, b: m(f"{a},\\ {b}")
    f = {72: (6, 12), 168: (8, 21), 143: (1, 143)}[p]
    return P(f"{w[0]} үржвэр ${p}$. Хоёр тоог олоорой.", f"{w[1]} product ${p}$. Find the two numbers.",
             v(r, r + d), [(v(-r - d, -r), "does-not-fit", ("Тоонууд эерэг байх ёстой.", "The numbers must be positive.")), (v(*f), "wrong-idea", ("Үржвэр нь таарч байгаа ч дараалсан тоо биш.", "The product fits, but they are not consecutive.")), (v(r - d, r), "slip", ("Үржвэрийг нь шалгаарай.", "Check their product."))],
             (f"$x(x + {d}) = {p}$, ${pol([1, d, -p])} = 0$, ${fac(r + d, -r)} = 0$. Эерэг шийд $x = {r}$, нөгөө тоо ${r+d}$.", f"$x(x + {d}) = {p}$, ${pol([1, d, -p])} = 0$, ${fac(r + d, -r)} = 0$. The positive solution is $x = {r}$ and the other number is ${r+d}$."),
             ("Бага тоог $x$ гэвэл дараагийнх нь юу вэ?", "If the smaller number is $x$, what is the next one?"), [f"Eq({r}*({r} + {d}), {p})"])


@H_.kind("modelling", 2, [(20, 15, 1, 3), (25, 30, 2, 3), (30, 40, 2, 4)])
def _(v, h, a, b):
    z = lambda x, y: tuple(w.join((f"$t = {x}$", f"$t = {y}$")) for w in (" ба ", " and "))
    return P(f"Дээш шидсэн бөмбөгийн өндөр $t$ секундын дараа ${v}t - 5t^2$ метр байна. Бөмбөг ямар агшнуудад ${h}$ м өндөрт байх вэ?", f"A ball is thrown up. After $t$ seconds its height is ${v}t - 5t^2$ metres. At what times is it ${h}$ m high?",
             z(a, b), [(m(f"t = {a}"), "solution-missing", ("Бөмбөг буухдаа энэ өндрийг дахин дайрна.", "The ball passes this height again on the way down.")), (m(f"t = {b}"), "solution-missing", ("Бөмбөг дээш гарахдаа энэ өндрийг бас дайрна.", "The ball also passes this height on the way up.")), (z(0, a + b), "not-asked", ("Эдгээр агшинд өндөр нь $0$ м.", "At these times the height is $0$ m."))],
             (f"${v}t - 5t^2 = {h}$, ${pol([1, -v//5, h//5], 't')} = 0$, ${fac(-a, -b, 't')} = 0$. Дээш гарахдаа $t = {a}$, буухдаа $t = {b}$.", f"${v}t - 5t^2 = {h}$, ${pol([1, -v//5, h//5], 't')} = 0$, ${fac(-a, -b, 't')} = 0$. It is $t = {a}$ on the way up and $t = {b}$ on the way down."),
             (f"Өндрийн илэрхийллийг ${h}$ тоотой тэнцүүлээд $5$ тоонд хуваагаарай.", f"Set the height equal to ${h}$ and divide by $5$."), [f"Eq({v}*{t} - 5*{t}**2, {h})" for t in (a, b)])


@H_.kind("figure", 2, [(7, 13, 5), (2, 10, 6), (3, 15, 9)])
def _(d, c, r):
    k = 5.5 / (r + d)
    return P("Тэгш өнцөгт гурвалжны талуудыг зурагт тэмдэглэжээ. $x$-ийг олоорой.", "The sides of a right triangle are marked in the figure. Find $x$.",
             m(r), [(m(r + d), "not-asked", ("Энэ нь урт катет.", "That is the longer leg.")), (m(-r - d), "does-not-fit", LEN), (m(rat(Q(c - d, 2))), "wrong-idea", ("Катетуудын нийлбэр биш, квадратуудынх нь нийлбэр гипотенузын квадраттай тэнцүү.", "It is the squares of the legs that add up to the square of the hypotenuse, not the legs."))],
             (f"$x^2 + (x + {d})^2 = {c}^2$, ${pol([2, 2*d, d*d - c*c])} = 0$, ${pol([1, d, (d*d - c*c)//2])} = 0$, ${fac(r + d, -r)} = 0$. Урт эерэг тул $x = {r}$.", f"$x^2 + (x + {d})^2 = {c}^2$, ${pol([2, 2*d, d*d - c*c])} = 0$, ${pol([1, d, (d*d - c*c)//2])} = 0$, ${fac(r + d, -r)} = 0$. A length is positive, so $x = {r}$."),
             ("Пифагорын теоремоор тэгшитгэл зохиогоорой.", "Write an equation with the Pythagorean theorem."), [f"Eq({r}**2 + ({r} + {d})**2, {c}**2)"],
             fig=geo_fig({"a": (0, 0), "b": ((r + d) * k, 0), "c": (0, r * k)}, [seg("a", "b", f"x + {d}"), seg("c", "a", "x"), seg("b", "c", str(c)), dict(kind="angle", at="a", **{"from": "b", "to": "c"}, right=True)], height=150))


@H_.kind("figure", 2, [(6, 4, 80, 2), (10, 6, 192, 3), (8, 5, 88, Q(3, 2))])
def _(a, b, S_, w):
    w = Q(w)
    o = 1.3
    k = 5 / a
    pts = {"a": (0, 0), "b": (5 + 2 * o, 0), "c": (5 + 2 * o, b * k + 2 * o), "d": (0, b * k + 2 * o), "e": (o, o), "f": (o + 5, o), "g": (o + 5, o + b * k), "h": (o, o + b * k)}
    mid = o + b * k / 2
    pts.update({"p": (0, mid), "q": (o, mid)})
    fig = drawing(pts, [polygon("a", "b", "c", "d", fill=True), polygon("e", "f", "g", "h", fill="paper"), seg("p", "q", "x", color="accent")], [(o + 2.5, o + 0.55, str(a)), (o + 4.1, mid + 0.5, str(b))], 180)
    x2 = -(a + b) / Q(2) - w
    return P(f"${a}$ м урт, ${b}$ м өргөн усан сангийн эргэн тойронд ижил $x$ өргөнтэй зам тавьжээ. Усан сан замтайгаа нийлээд ${S_}$ м² талбай эзэлнэ. $x$ хэдэн метр вэ?", f"A path of equal width $x$ runs all around a pool ${a}$ m long and ${b}$ m wide. The pool and the path together cover ${S_}$ m². How many metres is $x$?",
             m(rat(w)), [(m(rat(2 * w)), "slip", ("Зам усан сангийн хоёр талд байгаа тул урт нь $2x$-ээр нэмэгдэнэ. $x$-ийг өөрийг нь олоорой.", "The path is on both sides, so the length grows by $2x$. Find $x$ itself.")), (m(rat(x2)), "does-not-fit", ("Замын өргөн сөрөг байж болохгүй.", "The width of a path cannot be negative.")), (m(rat(Q(S_ - a * b, 2 * (a + b)))), "wrong-idea", ("Дөрвөн булангийн талбайг тооцоогүй байна.", "The four corners were left out."))],
             (f"$({a} + 2x)({b} + 2x) = {S_}$, $4x^2 + {2*(a+b)}x - {S_-a*b} = 0$. Эерэг шийд $x = {rat(w)}$.", f"$({a} + 2x)({b} + 2x) = {S_}$, $4x^2 + {2*(a+b)}x - {S_-a*b} = 0$. The positive solution is $x = {rat(w)}$."),
             ("Замтай нийлсэн том тэгш өнцөгтийн урт, өргөнийг $x$-ээр бичээрэй.", "Write the length and width of the large rectangle with $x$."), [f"Eq(({a} + 2*Rational({w.p},{w.q}))*({b} + 2*Rational({w.p},{w.q})), {S_})"], fig=fig)


@H_.kind("modelling", 2, [(45, 10), (66, 12), (28, 8)])
def _(g, n):
    return P(f"Ширээний теннисний тэмцээнд тоглогч бүр бусадтайгаа нэг нэг удаа тоглоход нийт ${g}$ тоглолт болжээ. Хэдэн тоглогч оролцсон бэ?", f"In a table tennis tournament every player plays every other player once. There were ${g}$ games in all. How many players took part?",
             m(n), [(m(n - 1), "not-asked", ("Энэ нь нэг тоглогчийн тоглосон тоглолтын тоо.", "That is the number of games one player had.")), (m(1 - n), "does-not-fit", ("Тоглогчийн тоо сөрөг байж болохгүй.", "The number of players cannot be negative.")), (m(2 * g), "not-asked", ("Энэ нь $n(n - 1)$ үржвэрийн утга.", "That is the value of $n(n - 1)$."))],
             (f"$n$ тоглогч бүр $n - 1$ удаа тоглоно, тоглолт бүрийг хоёр удаа тоолно: $\\frac{{n(n - 1)}}{{2}} = {g}$. ${pol([1, -1, -2*g], 'n')} = 0$, эерэг шийд $n = {n}$.", f"Each of $n$ players has $n - 1$ games, and each game is counted twice: $\\frac{{n(n - 1)}}{{2}} = {g}$. ${pol([1, -1, -2*g], 'n')} = 0$, and the positive solution is $n = {n}$."),
             ("$n$ тоглогчийн нэг нь хэдэн удаа тоглох вэ? Нэг тоглолтод хэдэн хүн оролцдог вэ?", "How many games does one of $n$ players have? How many people are in one game?"), [f"Eq(Rational({n}*({n} - 1), 2), {g})"])


@H_.kind("modelling", 3, [(10, 40, 2, 450, 5), (6, 30, 3, 192, 2), (12, 80, 4, 1024, 4)])
def _(p, n, k, R_, x):
    b, c = n - k * p, R_ - p * n
    return P(f"Кино театр тасалбарыг ${p}$ мянган төгрөгөөр өдөрт ${n}$ ширхэг зардаг. Үнийг $1$ мянган төгрөгөөр нэмэх бүрд ${k}$ тасалбар цөөн зарагдана. Өдрийн орлого ${R_}$ мянган төгрөг байхад тасалбарын үнэ хэдэн мянган төгрөг вэ?", f"A cinema sells ${n}$ tickets a day at ${p}$ thousand tugriks. Every $1$ thousand tugriks added to the price loses ${k}$ sales. At what price, in thousands of tugriks, is the daily income ${R_}$ thousand tugriks?",
             m(p + x), [(m(x), "not-asked", ("Энэ нь нэмсэн дүн. Шинэ үнийг олоорой.", "That is the increase. Find the new price.")), (m(p - x), "sign-lost", ("Үнэ буураагүй, нэмэгдсэн.", "The price went up, not down.")), (m(p), "not-asked", (f"Энэ үнэ дээр орлого ${p*n}$ мянган төгрөг байна.", f"At this price the income is ${p*n}$ thousand tugriks.")), (m(rat(Q(R_, n))), "wrong-idea", ("Үнэ нэмэгдэхэд зарагдах тасалбарын тоо буурна.", "When the price goes up, fewer tickets are sold."))],
             (f"$({p} + x)({n} - {k}x) = {R_}$, ${pol([k, -b, c])} = 0$, ${pol([1, Q(-b, k), Q(c, k)])} = 0$, $(x - {x})^2 = 0$. $x = {x}$, үнэ ${p+x}$ мянган төгрөг.", f"$({p} + x)({n} - {k}x) = {R_}$, ${pol([k, -b, c])} = 0$, ${pol([1, Q(-b, k), Q(c, k)])} = 0$, $(x - {x})^2 = 0$. $x = {x}$, so the price is ${p+x}$ thousand tugriks."),
             ("Үнийг $x$ мянгаар нэмбэл үнэ, тасалбарын тоо тус бүр ямар болох вэ?", "If the price goes up by $x$ thousand, what are the price and the number of tickets?"), [f"Eq(({p} + {x})*({n} - {k}*{x}), {R_})", f"Eq(discriminant(({p} + x)*({n} - {k}*x) - {R_}, x), 0)"])


@H_.kind("figure", 3, [(3, 192, 14), (2, 128, 12), (4, 400, 18)])
def _(c, V, s):
    t = s - 2 * c
    o, L = 1.3, 6
    pts = {"A": (0, 0), "B": (L, 0), "C": (L, L), "D": (0, L), "a": (o, 0), "b": (L - o, 0), "c": (L, o), "d": (L, L - o), "e": (L - o, L), "f": (o, L), "g": (0, L - o), "h": (0, o), "i": (o, o), "j": (L - o, o), "k": (L - o, L - o), "l": (o, L - o)}
    objs = [polygon("A", "B", "C", "D")] + [polygon(*q, fill=True) for q in (("A", "a", "i", "h"), ("b", "B", "c", "j"), ("k", "d", "C", "e"), ("g", "l", "f", "D"))] + [seg(x, y, dashed=True) for x, y in (("i", "j"), ("j", "k"), ("k", "l"), ("l", "i"))]
    objs += [seg("D", "C", "x"), seg("A", "a", str(c)), seg("h", "A", str(c))]
    return P(f"Квадрат картоны дөрвөн булангаас ${c}$ см талтай квадрат хайчлаад, захыг нь тасархай шугамаар нугалж таггүй хайрцаг хийв. Хайрцгийн эзэлхүүн ${V}$ см³. Картоны тал $x$ хэдэн см байсан бэ?", f"Squares of side ${c}$ cm are cut from the four corners of a square card. The edges are folded up along the dashed lines to make an open box of volume ${V}$ cm³. How many centimetres was the side $x$ of the card?",
             m(s), [(m(t), "not-asked", ("Энэ нь хайрцгийн суурийн тал.", "That is the side of the base of the box.")), (m(t + c), "slip", ("Захын хоёр талаас хоёуланг нь хайчилсан.", "The card was cut at both ends of each side.")), (m(2 * c - t), "does-not-fit", ("Ийм жижиг картоноос хайчлах боломжгүй.", "So small a card could not be cut this way."))],
             (f"Суурийн тал $x - {2*c}$, өндөр ${c}$: ${c}(x - {2*c})^2 = {V}$, $(x - {2*c})^2 = {t*t}$. $x - {2*c}$ эерэг тул $x - {2*c} = {t}$, $x = {s}$.", f"The base has side $x - {2*c}$ and the height is ${c}$: ${c}(x - {2*c})^2 = {V}$, $(x - {2*c})^2 = {t*t}$. $x - {2*c}$ is positive, so $x - {2*c} = {t}$ and $x = {s}$."),
             ("Хайрцгийн суурийн тал ба өндрийг $x$-ээр бичээрэй.", "Write the side of the base and the height of the box."), [f"Eq({c}*({s} - {2*c})**2, {V})", f"{s} > {2*c}"], fig=geo_fig(pts, objs, height=180))


# ---------------------------------------------------------------- H
I_ = Part("H", 3, ("Алдаа ба холимог бодлого", "Mistakes and mixed problems"),
          ("Бодолтыг шалгаж, асуусан зүйлд хариулна. Аргаа өөрөө олоорой.", "Check the work and answer what is asked. Find your own method."),
          ("Түгээмэл алдааг засах, аргуудыг харьцуулах, хэд хэдэн алхамтай бодлого бодох.", "Correct common mistakes, compare methods and solve problems with several steps."),
          ("Олсон шийд бүрийг анхны тэгшитгэлд орлуулж шалгана.", "Check every solution in the original equation."))


@I_.kind("find-the-mistake", 1, [("x(x - 2) = 3(x - 2)", "x - 2", 2, 3), ("x(x + 4) = 5(x + 4)", "x + 4", -4, 5), ("2x(x - 1) = 6(x - 1)", "x - 1", 1, 3)])
def _(t, f, r, q):
    cs = quad(r, q, 2 if t.startswith("2") else 1)
    return P(f"Мөнхөө ${t}$ тэгшитгэлийн хоёр талыг ${f}$ илэрхийлэлд хувааж $x = {q}$ гэж бодов. Түүний алдсан шийдийг олоорой.", f"Munkhuu divided both sides of ${t}$ by ${f}$ and found $x = {q}$. Find the solution that was lost.",
             m(f"x = {r}"), [(m("x = 0"), "divided-by-x", (f"$x = 0$ үед хоёр тал тэнцүү биш. Хуваасан илэрхийллийг хараарай.", "At $x = 0$ the two sides are not equal. Look at what was divided out.")), (m(f"x = {-r}"), "sign-lost"), (m(f"x = {-q}"), "slip")],
             (f"${f}$ тэг байж болох тул түүнд хувааж болохгүй. $x = {r}$ үед хоёр тал хоёулаа $0$ болж тэнцэнэ.", f"${f}$ may be zero, so we may not divide by it. At $x = {r}$ both sides are $0$, so they are equal."),
             (f"${f} = 0$ үед юу болох вэ?", f"What happens when ${f} = 0$?"), root_ok(cs, r, q))


@I_.kind("find-the-mistake", 2, [(9, 25, 4), (64, 100, 6), (25, 169, 12)])
def _(a, c, r):
    u, v = int(a ** 0.5), int(c ** 0.5)
    return P(f"Золбоо $x^2 + {a} = {c}$ тэгшитгэлийн гишүүн бүрээс язгуур гаргаж $x + {u} = {v}$ гэж бичжээ. Зөв шийдүүдийг олоорой.", f"Zolboo took the root of every term of $x^2 + {a} = {c}$ and wrote $x + {u} = {v}$. Find the right solutions.",
             m(f"x = \\pm {r}"), [(m(f"x = {v-u}"), "wrong-idea", ("Нийлбэрийн язгуур нь язгууруудын нийлбэртэй тэнцүү биш.", "The root of a sum is not the sum of the roots.")), (m(f"x = {r}"), "negative-root-lost"), (m(f"x = \\pm {r*r}"), "not-rooted")],
             (f"Эхлээд ${a}$ тоог хасна: $x^2 = {r*r}$, эндээс $x = \\pm {r}$. Нийлбэрээс гишүүн тус бүрээр язгуур гаргаж болохгүй.", f"Subtract ${a}$ first: $x^2 = {r*r}$, so $x = \\pm {r}$. A root cannot be taken term by term in a sum."),
             ("Язгуур гаргахаас өмнө $x^2$ ганцаараа байх ёстой.", "$x^2$ must be alone before the root is taken."), [f"Eq(({z})**2 + {a}, {c})" for z in (r, -r)])


@I_.kind("find-the-mistake", 2, [(-3, -10), (-5, -14), (4, -12)])
def _(b, c):
    d = b * b - 4 * c
    s = int(d ** 0.5)
    r, q = (-b - s) // 2, (-b + s) // 2
    return P(f"Энхжин ${pol([1, b, c])} = 0$ тэгшитгэлийг бодохдоо $x = {F(f'{b} \\pm {rs(d)}', 2)}$ гэж бичжээ. Алдааг засаад зөв шийдүүдийг олоорой.", f"Solving ${pol([1, b, c])} = 0$, Enkhjin wrote $x = {F(f'{b} \\pm {rs(d)}', 2)}$. Correct the mistake and find the right solutions.",
             roots(r, q), [(roots(-q, -r), "b-sign"), (roots(2 * r, 2 * q), "divide-by-a"), (m(f"x = {q}"), "solution-missing")],
             (f"$b = {b}$ тул $-b = {-b}$. Зөв нь $x = {F(f'{-b} \\pm {s}', 2)}$: $x = {r}$ эсвэл $x = {q}$.", f"$b = {b}$, so $-b = {-b}$. It should be $x = {F(f'{-b} \\pm {s}', 2)}$: $x = {r}$ or $x = {q}$."),
             ("Томьёоны хүртвэр ямар тоогоор эхлэх вэ?", "What does the top of the formula begin with?"), root_ok([1, b, c], r, q))


@I_.kind("compare", 2, [(1, 5), (-7, -1), (-2, 8)])
def _(r, q):
    cs = quad(r, q)
    h = cs[1] // 2
    k = h * h - cs[2]
    return P(f"Ану ${pol(cs)} = 0$ тэгшитгэлийг ${fac(-r, -q)} = 0$, Бат $({lin(1, h)})^2 = k$ хэлбэрт бичжээ. Хоёулаа зөв бол $k$-г олоорой.", f"Anu rewrote ${pol(cs)} = 0$ as ${fac(-r, -q)} = 0$, and Bat rewrote it as $({lin(1, h)})^2 = k$. Both are right. Find $k$.",
             m(k), [(m(-cs[2]), "one-side-only"), (m(h * h), "slip", ("Сул гишүүнийг шилжүүлээгүй байна.", "The constant term was not moved.")), (m(h * h + cs[2]), "not-moved"), (m(-k), "sign-lost")],
             (f"$x = {r}$ нь хоёр хэлбэрийн аль алиных нь шийд. $({r} {sg(h)})^2 = {par(r+h)}^2 = {k}$.", f"$x = {r}$ is a solution of both forms. $({r} {sg(h)})^2 = {par(r+h)}^2 = {k}$."),
             ("Анугийн олох шийдийг Батын тэгшитгэлд орлуулаарай.", "Put a solution from Anu's form into Bat's equation."), [same(f"(x + ({h}))**2 - {k}", f"(x - ({r}))*(x - ({q}))")])


@I_.kind("explain", 2, [(4, 45, 5), (2, 63, 7), (6, 55, 5)])
def _(d, S_, r):
    n = -r - d
    return P(f"Өрөөний урт өргөнөөсөө ${d}$ м урт, талбай нь ${S_}$ м². Өргөнийг $x$ гээд тэгшитгэл зохиоход $x = {r}$ эсвэл $x = {n}$ гарав. Яагаад $x = {n}$ шийдийг хасах вэ?", f"A room is ${d}$ m longer than it is wide and its area is ${S_}$ m². With width $x$ the equation gives $x = {r}$ or $x = {n}$. Why is $x = {n}$ dropped?",
             ("Өргөн сөрөг байж болохгүй", "The width cannot be negative"), [(("Тэгшитгэлийг хангахгүй", "It does not satisfy the equation"), "not-true", (f"${n} \\cdot ({n+d}) = {S_}$ тул тэгшитгэлийг хангана.", f"${n} \\cdot ({n+d}) = {S_}$, so it does satisfy the equation.")), (("Зөвхөн том шийдийг авдаг", "Only the larger solution is ever kept"), "wrong-idea", ("Томыг нь авдаг дүрэм байхгүй. Бодлогын нөхцөлийг хараарай.", "There is no such rule. Look at the story.")), (("Тооцоонд алдаа гарсан", "There was a slip in the calculation"), "wrong-idea", ("Хоёр шийд хоёулаа зөв бодогдсон.", "Both solutions were found correctly."))],
             (f"${n}$ тэгшитгэлийг хангана: ${n} \\cdot ({n+d}) = {S_}$. Гэхдээ $x$ бол өрөөний өргөн. Өргөн үргэлж эерэг байна.", f"${n}$ satisfies the equation: ${n} \\cdot ({n+d}) = {S_}$. But $x$ is the width of a room, and a length is always positive."),
             ("$x$ энд юуг илэрхийлж байна вэ?", "What does $x$ stand for here?"), root_ok([1, d, -S_], r, n))


@I_.kind("explain", 3, [(2, 3), (-4, 1), (-3, 5)])
def _(r, q):
    b, c = -(r + q), r * q
    t = lambda v, x: f"{'-' if v < 0 else '+'} {'' if abs(v) == 1 else abs(v)}{x}"
    e = f"kx^2 {t(b, 'kx')} {t(c, 'k')}"
    return P(f"$k \\ne 0$. ${e} = 0$ тэгшитгэлийн шийдүүд $k$-аас хамаарахгүй. Шийдүүдийг олоорой.", f"$k \\ne 0$. The solutions of ${e} = 0$ do not depend on $k$. Find them.",
             roots(r, q), [(roots(-q, -r), "solution-signs"), (tuple(w.join((f"$x = {pol([r, 0], 'k')}$", f"$x = {pol([q, 0], 'k')}$")) for w in (" эсвэл ", " or ")), "wrong-idea", ("Хоёр талыг $k$-д хуваавал $k$ алга болно.", "Divide both sides by $k$ and it disappears.")), (m(f"x = {q}"), "solution-missing")],
             (f"$k \\ne 0$ тул хоёр талыг $k$-д хувааж болно: ${pol([1, b, c])} = 0$, ${fac(-r, -q)} = 0$. $x = {r}$ эсвэл $x = {q}$.", f"Since $k \\ne 0$, divide both sides by $k$: ${pol([1, b, c])} = 0$, ${fac(-r, -q)} = 0$. $x = {r}$ or $x = {q}$."),
             ("Гишүүн бүрд ямар ерөнхий үржигдэхүүн байна вэ?", "What factor do all the terms share?"), [f"Eq(expand(k*({z})**2 + ({b})*k*({z}) + ({c})*k), 0)" for z in (r, q)])


@I_.kind("multi-step", 3, [(10, 22, 5, 3), (6, 6, 3, 3), (8, 13, 4, 3)])
def _(s, p, h, d):
    v = lambda a, b: m(f"{a} \\pm {rs(b)}")
    return P(f"Хоёр тооны нийлбэр ${s}$, үржвэр ${p}$. Эдгээр тоог язгууртай нь бичээрэй.", f"Two numbers have sum ${s}$ and product ${p}$. Write the numbers, keeping the root.",
             v(h, d), [(v(-h, d), "solution-signs", ("Ийм хоёр тооны нийлбэр сөрөг гарна.", "The sum of these two numbers is negative.")), (v(s, d), "b-not-halved", ("Ийм хоёр тооны нийлбэр хоёр дахин их гарна.", "The sum of these two numbers is twice too large.")), (v(h, h * h + p), "not-moved")],
             (f"Нэг тоо нь $x$, нөгөө нь ${s} - x$: $x({s} - x) = {p}$, ${pol([1, -s, p])} = 0$, $(x - {h})^2 = {d}$. Тоонууд ${h} + {rs(d)}$ ба ${h} - {rs(d)}$.", f"Let one number be $x$ and the other ${s} - x$: $x({s} - x) = {p}$, ${pol([1, -s, p])} = 0$, $(x - {h})^2 = {d}$. The numbers are ${h} + {rs(d)}$ and ${h} - {rs(d)}$."),
             ("Нэг тоог $x$ гэж тэмдэглээд нөгөөг нь түүгээр илэрхийлээрэй.", "Call one number $x$ and write the other with it."), [f"Eq(expand(({h} + sqrt({d}))*({h} - sqrt({d}))), {p})", f"Eq(2*{h}, {s})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тэгшитгэлийг танил квадрат тэгшитгэлд шилжүүлээрэй.", "Turn each problem into a quadratic equation you know."),
         ("Квадрат тэгшитгэлийн аргыг шинэ нөхцөлд хэрэглэх.", "Use quadratic equations in unfamiliar situations."),
         ("Орлуулга хийх эсвэл хоёр шийдийн холбоог бичнэ.", "Substitute, or write how the two solutions are related."))


@X.kind("multi-step", 4, [(2, 3), (1, 4), (2, 5)])
def _(a, b):
    A2, B2 = a * a, b * b
    e = f"x^4 - {A2+B2}x^2 + {A2*B2}"
    pmv = lambda x, y: tuple(w.join((f"$x = \\pm {x}$", f"$x = \\pm {y}$")) for w in (" эсвэл ", " or "))
    return P(f"${e} = 0$ тэгшитгэлийн бүх бодит шийдийг олоорой.", f"Find all the real solutions of ${e} = 0$.",
             pmv(a, b), [(roots(A2, B2) if A2 != a else roots(1, B2), "not-rooted", ("Эдгээр нь $x^2$-ын утгууд.", "These are the values of $x^2$.")), (roots(a, b), "negative-root-lost"), (m(f"x = \\pm {b}"), "solution-missing", ("$x^2$ хоёр өөр утгатай байж болно.", "$x^2$ can have two different values."))],
             (f"$t = x^2$ гэвэл $t^2 - {A2+B2}t + {A2*B2} = 0$, $t = {A2}$ эсвэл $t = {B2}$. $x^2 = {A2}$ ба $x^2 = {B2}$ тус бүр хоёр шийд өгнө.", f"Let $t = x^2$: $t^2 - {A2+B2}t + {A2*B2} = 0$, so $t = {A2}$ or $t = {B2}$. $x^2 = {A2}$ and $x^2 = {B2}$ give two solutions each."),
             ("$x^2$-ыг нэг үсгээр тэмдэглээд үзээрэй.", "Try one letter for $x^2$."), [f"Eq(({z})**4 - {A2+B2}*({z})**2 + {A2*B2}, 0)" for z in (a, -a, b, -b)])


@X.kind("reverse", 4, [(9,), (12,), (15,)])
def _(s):
    r = s // 3
    c = 2 * r * r
    return P(f"$x^2 - {s}x + c = 0$ тэгшитгэлийн нэг шийд нөгөөгөөсөө хоёр дахин их. $c$-г олоорой.", f"One solution of $x^2 - {s}x + c = 0$ is twice the other. Find $c$.",
             m(c), [(m(3 * r), "not-asked", ("Энэ нь хоёр шийдийн нийлбэр. $c$ нь үржвэр.", "That is the sum of the solutions. $c$ is their product.")), (m(-c), "sign-lost"), (m(r * r), "slip", ("Хоёр шийд тэнцүү биш, нэг нь хоёр дахин их.", "The solutions are not equal. One is twice the other.")), (m(r), "not-asked", ("Энэ нь бага шийд.", "That is the smaller solution."))],
             (f"Шийдүүд $r$ ба $2r$ бол $(x - r)(x - 2r) = x^2 - 3rx + 2r^2$. $3r = {s}$, $r = {r}$, $c = 2 \\cdot {r}^2 = {c}$.", f"If the solutions are $r$ and $2r$, then $(x - r)(x - 2r) = x^2 - 3rx + 2r^2$. $3r = {s}$, $r = {r}$ and $c = 2 \\cdot {r}^2 = {c}$."),
             ("Бага шийдийг $r$ гээд тэгшитгэлийг үржигдэхүүн хэлбэрээр бичээрэй.", "Call the smaller solution $r$ and write the equation in factored form."), root_ok([1, -s, c], r, 2 * r))


@X.kind("reverse", 5, [(3,), (-2,), (5,)])
def _(a):
    e = f"x^2 - (k {sg(a)})x {'+' if a > 0 else '-'} {abs(a)}k"
    return P(f"${e} = 0$ тэгшитгэл яг нэг шийдтэй байх $k$-ийн утгыг олоорой.", f"Find the value of $k$ for which ${e} = 0$ has exactly one solution.",
             m(a), [(m(-a), "sign-lost"), (m(0), "wrong-idea", (f"$k = 0$ үед $0$ ба ${a}$ гэсэн хоёр шийд гарна.", f"At $k = 0$ there are two solutions, $0$ and ${a}$.")), (m(a * a), "slip")],
             (f"Зүүн тал $(x - k)({lin(1, -a)})$ гэж задарна. Шийдүүд $k$ ба ${a}$. Эдгээр нь зөвхөн $k = {a}$ үед давхцана.", f"The left side factors as $(x - k)({lin(1, -a)})$. The solutions are $k$ and ${a}$. They coincide only when $k = {a}$."),
             ("Нийлбэр ба үржвэрийг хараарай. Ямар хоёр тоо тохирох вэ?", "Look at the sum and the product. What two numbers fit?"), [f"Eq(expand((x - k)*(x - ({a})) - (x**2 - (k + ({a}))*x + ({a})*k)), 0)", f"Eq(expand(discriminant(x**2 - (k + ({a}))*x + ({a})*k, x) - (k - ({a}))**2), 0)"])


PARTS = [A, B, C, D, E, G_, H_, I_, X]
