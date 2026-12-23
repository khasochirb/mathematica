# -*- coding: utf-8 -*-
"""Grade 8 · Systems of linear equations.

Skill: find the pair that satisfies two linear equations at once: from a
graph, by substitution, by elimination; decide how many solutions there are;
set up a system from a story.
What goes wrong: checks the pair in one equation only, drops the brackets when
substituting, adds when it should subtract, stops after one unknown.
Can do it: names two unknowns in a real problem, writes both equations,
solves them and checks the pair in the story.
"""
from bank_kit import WHY, F, P, Part, W, big, lin, par, plane, pt, rat, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "systems-of-linear-equations", "g8-sy"
TITLE = ("Шугаман тэгшитгэлийн систем", "Systems of Linear Equations")
BLURB = ("Хоёр шугаман тэгшитгэлийн систем: график, орлуулах арга, устгах арга, шийдийн тоо, бодит бодлогоос систем зохиох.",
         "Two linear equations at once: graphs, substitution, elimination, the number of solutions, and building a system from a real problem.")
MASTERY = {
    "skill": ("Хоёр тэгшитгэлийг зэрэг хангах хосыг графикаар, орлуулах аргаар, устгах аргаар олж, шийдийн тоог тодорхойлно.",
              "Find the pair that satisfies two equations at once by graph, substitution or elimination, and say how many solutions there are."),
    "mistakes": [
        ("Хосыг зөвхөн нэг тэгшитгэлд шалгах.", "Checking the pair in only one equation."),
        ("Орлуулахдаа хаалт тавихгүй байх.", "Leaving out the brackets when substituting."),
        ("Тэгшитгэл хасахдаа зарим гишүүний тэмдгийг солихгүй байх.", "Changing the sign of only some terms when subtracting equations."),
        ("Нэг хувьсагчийг олоод зогсох.", "Stopping after finding one unknown."),
        ("Параллель шулуун ба давхцсан шулууныг андуурах.", "Mixing up parallel lines and the same line."),
    ],
    "canDo": ("Бодит бодлогоос хоёр үл мэдэгдэгчийг нэрлэж, хоёр тэгшитгэл бичиж, бодоод хариугаа нөхцөлд шалгана.",
              "Name two unknowns in a real problem, write two equations, solve them and check the answer in the story."),
}
WHY.update({
    "one-equation": ("Энэ хос зөвхөн нэг тэгшитгэлийг хангана.", "This pair satisfies only one of the equations."),
    "swap-xy": ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped."),
    "no-brackets": ("Орлуулахдаа хаалт тавиагүй тул коэффициент бүх гишүүнд үржигдсэнгүй.", "Without brackets the coefficient did not multiply every term."),
    "sign": ("Тэмдэг алдсан байна.", "A sign was lost."),
    "stopped": ("Нэг хувьсагчийн утга л олдсон.", "Only one of the unknowns has been found."),
    "arith": ("Тооцоонд алдаа гарсан. Хосыг хоёр тэгшитгэлд хоёуланд нь шалгаарай.", "There is a slip. Check the pair in both equations."),
    "add-not-subtract": ("Хасахын оронд нэмжээ. Энэ хувьсагч устахгүй.", "Added instead of subtracting. That unknown does not cancel."),
    "parallel-same": ("Параллель шулуун ба нэг шулуун өөр: сул гишүүнийг жишээрэй.", "Parallel lines and the same line are different: compare the constants."),
    "slopes": ("Эхлээд налалтуудыг жишээрэй.", "Compare the slopes first."),
    "wrong-story": ("Тэгшитгэл нь бодлогын нөхцөлд тохирохгүй байна.", "The equation does not match the story."),
    "reversed": ("Хоёр хэмжигдэхүүнийг сольжээ.", "The two quantities are swapped."),
    "wrong-reason": ("Энэ шалтгаан буруу.", "This reason is not right."),
})


def cf(k, v):
    return v if k == 1 else f"-{v}" if k == -1 else f"{k}{v}"


def eq(a, b, c, x="x", y="y"):
    """ax + by = c as a textbook prints it."""
    if a == 0:
        return f"{cf(b, y)} = {c}"
    if b == 0:
        return f"{cf(a, x)} = {c}"
    return f"{cf(a, x)} {'-' if b < 0 else '+'} {cf(abs(b), y)} = {c}"


def sysm(e1, e2):
    return "\\begin{cases} %s \\\\ %s \\end{cases}" % (e1, e2)


def val(a, x):
    """a times a number, with no '1 ·' in front."""
    return par(x) if a == 1 else f"{a} \\cdot {par(x)}"


def both(a, b, x, y):
    """The left side ax + by with the pair put in."""
    return f"{val(a, x) if a != 1 else x} {'-' if b < 0 else '+'} {val(abs(b), y)}"


def ck(a, b, c, x, y):
    return f"Eq(({a})*({x}) + ({b})*({y}), {c})"


def pw(x, y, *extra):
    return list(extra) + [(f"${pt(y, x)}$", "swap-xy"), (f"${pt(-x, y)}$", "sign"), (f"${pt(x, -y)}$", "sign"), (f"${pt(x+1, y)}$", "arith"), (f"${pt(x, y+1)}$", "arith")]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Системийн шийд гэж юу вэ?", "What is a solution?"),
         ("Шийд нь хоёр тэгшитгэлийг зэрэг хангадаг хос.", "A solution is a pair that satisfies both equations."),
         ("Хосыг шалгаж, шийд мөн эсэхийг тогтоох.", "Test a pair and decide whether it is a solution."),
         ("Хоёр тэгшитгэлд хоёуланд нь орлуулна.", "Substitute into both equations."))


@A.kind("direct", 1, [((3, 1), (1, 1, 4), (2, -1, 5)), ((2, 5), (3, 1, 11), (1, -1, -3)), ((-1, 4), (2, 1, 2), (1, 3, 11))])
def _(p, e, f):
    x, y = p
    return P(f"${pt(x, y)}$ хос ${sysm(eq(*e), eq(*f))}$ системийн шийд мөн үү? Хоёр тооцоогоо бичээрэй.", f"Is ${pt(x, y)}$ a solution of ${sysm(eq(*e), eq(*f))}$? Show both calculations.",
             (f"тийм, ${e[2]} = {e[2]}$ ба ${f[2]} = {f[2]}$", f"yes, ${e[2]} = {e[2]}$ and ${f[2]} = {f[2]}$"),
             [((f"үгүй, хоёр дахь нь ${f[2]+2} \\ne {f[2]}$", f"no, the second gives ${f[2]+2} \\ne {f[2]}$"), "arith"), ((f"үгүй, эхнийх нь ${e[2]-1} \\ne {e[2]}$", f"no, the first gives ${e[2]-1} \\ne {e[2]}$"), "arith"), (("үгүй, аль нь ч биелэхгүй", "no, neither works"), "arith")],
             (f"${both(e[0], e[1], x, y)} = {e[2]}$, ${both(f[0], f[1], x, y)} = {f[2]}$.",) * 2, ("Нэг тэгшитгэл биелэх нь хангалтгүй.", "One equation is not enough."), [ck(*e, x, y), ck(*f, x, y)])


@A.kind("explain", 1, [((4, 2), (1, 1, 6), (1, -1, 3)), ((1, 3), (2, 1, 5), (3, -1, 1)), ((5, 0), (1, 2, 5), (2, -3, 8))])
def _(p, e, f):
    x, y = p
    v = f[0]*x + f[1]*y
    return P(f"${pt(x, y)}$ хос ${sysm(eq(*e), eq(*f))}$ системийн шийд биш. Биелэхгүй байгаа тэгшитгэлийг олж, зүүн талд нь хэд гарахыг бичээрэй.", f"${pt(x, y)}$ is not a solution of ${sysm(eq(*e), eq(*f))}$. Find the equation that fails and write what its left side comes to.",
             f"${v}$", [(f"${e[2]}$", "one-equation", ("Энэ нь эхний тэгшитгэл, тэр нь биелж байна.", "That is the first equation, and it holds.")), (f"${f[2]}$", "arith", ("Энэ нь баруун тал. Зүүн талыг бодоорой.", "That is the right side. Work out the left side.")), (f"${f[0]*x - f[1]*y}$", "sign"), (f"${v+1}$", "arith"), (f"${v+2}$", "arith")],
             (f"Эхнийх биелнэ: ${e[2]} = {e[2]}$. Хоёр дахьд ${v}$ гарна, ${f[2]}$ биш.", f"The first holds: ${e[2]} = {e[2]}$. The second gives ${v}$, not ${f[2]}$."), ("Хоёр тэгшитгэлийг ээлжлэн шалгаарай.", "Check the equations one at a time."), [ck(*e, x, y), f"Ne({v}, {f[2]})"])


@A.kind("figure", 1, [((1, 1), (-1, 3)), ((2, -4), (-1, 2)), ((-1, -1), (2, 5))])
def _(p, q):
    (m, b), (n, c) = p, q
    x = Q(c - b, m - n)
    y = m * x + b
    return P("Зурагт системийн хоёр шулууныг өгчээ. Системийн шийдийг бичээрэй.", "The graph shows the two lines of a system. Write the solution of the system.", f"${pt(x, y)}$", pw(x, y, (f"${pt(0, b)}$", "one-equation", ("Энэ цэг зөвхөн нэг шулуун дээр байна.", "This point is on one line only."))),
             (f"Огтлолцлын цэг хоёр шулуун дээр хоёуланд нь оршино: ${pt(x, y)}$.", f"The crossing point is on both lines: ${pt(x, y)}$."), ("Хоёр шулуунд хоёуланд нь хамаарах цэгийг ол.", "Find the point that belongs to both lines."), [f"Eq({m}*({x})+({b}), {y})", f"Eq({n}*({x})+({c}), {y})"], fig=plane(lines=[p, q]))


@A.kind("figure", 2, [((1, 2), (1, -2)), ((-2, 3), (-2, -1)), ((Q(1, 2), 1), (Q(1, 2), -3))])
def _(p, q):
    m = Q(p[0])
    return P("Зургийн хоёр шулууны систем хэдэн шийдтэй вэ? Яагаад?", "How many solutions does the system of these two lines have? Why?", ("шийдгүй, шулуунууд параллель", "none, the lines are parallel"),
             [(("нэг, зургаас гадуур огтлолцоно", "one, they meet outside the picture"), "slopes", ("Налалт ижил тул хаана ч огтлолцохгүй.", "The slopes are equal, so they never meet.")), (("хоёр, хоёр шулуун байгаа", "two, there are two lines"), "wrong-reason"), (("төгсгөлгүй олон, налалт ижил", "infinitely many, the slopes are equal"), "parallel-same")],
             (f"Хоёулангийнх нь налалт ${rat(m)}$, $y$ тэнхлэгийг огтлох цэг өөр. Нийтлэг цэггүй.", f"Both have slope ${rat(m)}$ and they cross the $y$-axis at different points. There is no common point."), ("Нийтлэг цэг байна уу?", "Is there a common point?"), [f"Ne({p[1]}, {q[1]})"], fig=plane(lines=[p, q]))


@A.kind("figure", 2, [([(0, 1, 2, 3), (1, 3, 5, 7), (7, 6, 5, 4)], 2, 5), ([(1, 2, 3, 4), (9, 7, 5, 3), (3, 4, 5, 6)], 3, 5), ([(-1, 0, 1, 2), (-4, -1, 2, 5), (4, 3, 2, 1)], 1, 2)])
def _(t, x, y):
    xs, f, g = t
    T = table(["$x$", *[f"${v}$" for v in xs]], [["$f(x)$", *[f"${v}$" for v in f]], ["$g(x)$", *[f"${v}$" for v in g]]])
    return P(f"$y = f(x)$, $y = g(x)$ системийн шийдийг хүснэгтээс олоорой.{T}", f"Use the table to solve the system $y = f(x)$, $y = g(x)$.{T}", f"${pt(x, y)}$",
             [(f"${pt(y, x)}$", "swap-xy"), (f"${pt(xs[0], f[0])}$", "one-equation"), (f"${pt(xs[3], g[3])}$", "one-equation"), (f"${pt(x, y+1)}$", "arith")],
             (f"$x = {x}$ үед хоёр мөрийн утга тэнцүү: ${y} = {y}$.", f"At $x = {x}$ the two rows agree: ${y} = {y}$."), ("Хоёр мөрийн утга аль баганад тэнцэж байна вэ?", "In which column are the two rows equal?"), [f"Eq({f[xs.index(x)]}, {g[xs.index(x)]})", f"Eq({f[1]-f[0]}, {f[2]-f[1]})"])


@A.kind("reverse", 2, [((2, 3), (4, 1), (1, -5)), ((-1, 5), (3, 2), (2, -1)), ((6, -2), (1, 4), (3, 5))])
def _(p, u, v):
    x, y = p
    a, b = u[0]*x + u[1]*y, v[0]*x + v[1]*y
    return P(f"${pt(x, y)}$ нь ${sysm(eq(u[0], u[1], 'a'), eq(v[0], v[1], 'b'))}$ системийн шийд. $a$ ба $b$-г олоорой.", f"${pt(x, y)}$ is the solution of ${sysm(eq(u[0], u[1], 'a'), eq(v[0], v[1], 'b'))}$. Find $a$ and $b$.", f"$a = {a},\\ b = {b}$",
             [(f"$a = {b},\\ b = {a}$", "reversed", ("$a$ ба $b$-г сольжээ.", "$a$ and $b$ are swapped.")), (f"$a = {u[0]*y+u[1]*x},\\ b = {v[0]*y+v[1]*x}$", "swap-xy"), (f"$a = {u[0]*x-u[1]*y},\\ b = {v[0]*x-v[1]*y}$", "sign"), (f"$a = {a+1},\\ b = {b}$", "arith")],
             (f"$a = {both(u[0], u[1], x, y)} = {a}$, $b = {both(v[0], v[1], x, y)} = {b}$.",) * 2, ("Хосыг хоёр тэгшитгэлд орлуулаарай.", "Substitute the pair into both equations."), [ck(*u, a, x, y), ck(*v, b, x, y)])


@A.kind("open", 2, [(3, 2), (-2, 4), (1, -5)])
def _(x, y):
    return P(f"Шийд нь ${pt(x, y)}$ байх системийн нэг тэгшитгэл $x + y = {x+y}$. Хоёр дахь тэгшитгэлийг $x - y = c$ хэлбэрээр бичээрэй.", f"A system has solution ${pt(x, y)}$ and one equation is $x + y = {x+y}$. Write the second equation in the form $x - y = c$.", f"$x - y = {x-y}$",
             [(f"$x - y = {y-x}$", "reversed", ("Хасах дарааллыг сольжээ.", "Subtracted in the wrong order.")), (f"$x - y = {x+y}$", "sign"), (f"$x - y = {x*y}$", "wrong-reason"), (f"$x - y = {x-y+1}$", "arith")],
             (f"$c = {x} - {par(y)} = {x-y}$.",) * 2, ("$x$, $y$-ийн утгыг орлуулаарай.", "Put in the values of $x$ and $y$."), [f"Eq({x}-({y}), {x-y})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дасгал: юуг орлуулах вэ?", "Drill: set up the substitution"),
         ("Системийг бүү бод. Зөвхөн нэг хувьсагчтай болсон тэгшитгэлийг бичнэ.", "Do not solve the system. Write only the equation in one unknown."),
         ("Орлуулах аргын эхний алхмыг зөв хийх.", "Make the first step of substitution correctly."),
         ("Орлуулж буй илэрхийллийг үргэлж хаалтад бичнэ.", "Always put the substituted expression in brackets."))


@B.kind("stripped-drill", 1, [(2, 1, 3, 1, 11), (3, -2, 1, 1, 10), (4, 3, 2, 1, 15)])
def _(m, b, p, q, c):
    s = lin(m, b)
    return P(f"$y = {s}$ илэрхийллийг ${eq(p, q, c)}$ тэгшитгэлд орлуулж бичээрэй.", f"Substitute $y = {s}$ into ${eq(p, q, c)}$.", f"${cf(p, 'x')} + ({s}) = {c}$",
             [(f"${cf(p, 'x')} + {m}x = {c}$", "no-brackets", (f"Сул гишүүнийг орхижээ.", "The constant term was left out.")), (f"${s} + y = {c}$", "swap-xy", ("$x$-ийг биш, $y$-ийг орлуулна.", "Replace $y$, not $x$.")), (f"${cf(p, 'x')} - ({s}) = {c}$", "sign")],
             (f"$y$-ийн оронд бүх илэрхийллийг хаалттай бичнэ: ${cf(p, 'x')} + ({s}) = {c}$.", f"Put the whole expression in place of $y$, in brackets: ${cf(p, 'x')} + ({s}) = {c}$."), ("$y$ хаана байна вэ?", "Where is $y$?"), [f"Eq(expand({p}*x + ({m}*x + ({b}))), expand({p+m}*x + ({b})))"])


@B.kind("stripped-drill", 2, [(1, 4, 5, -2, 7), (2, -1, 3, -4, 9), (3, 2, 2, -3, 1)])
def _(m, b, p, q, c):
    s = lin(m, b)
    k = -q
    return P(f"$y = {s}$ илэрхийллийг ${eq(p, q, c)}$ тэгшитгэлд орлуулаад хаалтыг нээгээрэй.", f"Substitute $y = {s}$ into ${eq(p, q, c)}$ and remove the brackets.", f"${p}x {sg(q*m)}x {sg(q*b)} = {c}$".replace("1x", "x") if abs(q*m) == 1 else f"${p}x {sg(q*m)}x {sg(q*b)} = {c}$",
             [(f"${p}x {sg(q*m)}x {sg(b)} = {c}$", "no-brackets"), (f"${p}x {sg(q*m)}x {sg(-q*b)} = {c}$", "sign", ("Сөрөг коэффициент хоёр гишүүнд хоёуланд нь үржигдэнэ.", "The negative coefficient multiplies both terms.")), (f"${p}x {sg(-q*m)}x {sg(-q*b)} = {c}$", "sign")],
             (f"${p}x - {k}({s}) = {c}$. Хаалт нээхэд ${p}x {sg(q*m)}x {sg(q*b)} = {c}$.", f"${p}x - {k}({s}) = {c}$. Removing the brackets gives ${p}x {sg(q*m)}x {sg(q*b)} = {c}$."), ("Хасах тэмдэг хаалтын хоёр гишүүнд нөлөөлнө.", "The minus affects both terms in the brackets."), [f"Eq(expand({p}*x + ({q})*({m}*x + ({b}))), expand({p}*x + ({q*m})*x + ({q*b})))"])


@B.kind("stripped-drill", 1, [(1, 5, 12), (1, -3, 8), (1, 2, -7)])
def _(a, b, c):
    ex = f"{c} {sg(-b)}y"
    return P(f"${eq(a, b, c)}$ тэгшитгэлээс $x$-ийг $y$-ээр илэрхийлээрэй.", f"Express $x$ in terms of $y$ from ${eq(a, b, c)}$.", f"$x = {ex}$", [(f"$x = {c} {sg(b)}y$", "sign", ("Нөгөө талд шилжихэд тэмдэг солигдоно.", "The sign changes when a term moves across.")), (f"$x = {-c} {sg(b)}y$", "sign"), (f"$x = {c + (-b)}y$", "wrong-reason", ("Тоо ба $y$-тэй гишүүнийг нэгтгэж болохгүй.", "A number and a $y$ term do not combine."))],
             (f"${abs(b)}y$ гишүүнийг баруун талд шилжүүлнэ: $x = {ex}$.", f"Move ${abs(b)}y$ to the right: $x = {ex}$."), ("$x$-ийг ганцааранг нь үлдээгээрэй.", "Get $x$ alone."), [f"Eq(expand(({c} + ({-b})*y) + ({b})*y), {c})"])


@B.kind("stripped-drill", 2, [(3, -4, -1, 8), (5, 2, 3, 10), (2, 7, -3, -8)])
def _(m, b, n, c):
    return P(f"$y = {lin(m, b)}$, $y = {lin(n, c)}$ системээс зөвхөн $x$ агуулсан тэгшитгэл бичээрэй.", f"From $y = {lin(m, b)}$ and $y = {lin(n, c)}$ write an equation with $x$ only.", f"${lin(m, b)} = {lin(n, c)}$",
             [(f"${lin(m, b)} + {lin(n, c)} = 0$" if n > 0 else f"${lin(m, b)} {lin(n, c).replace('-', '- ', 1)} = 0$", "wrong-reason", ("Хоёулаа ижил $y$-тэй тэнцүү тул хоорондоо тэнцүү.", "Both equal the same $y$, so they equal each other.")), (f"${lin(m, b)} = {lin(-n, c)}$", "sign"), (f"${lin(m, 0)} = {lin(n, 0)}$", "arith", ("Сул гишүүдийг орхижээ.", "The constants were left out."))],
             (f"Хоёр тал нэг $y$-тэй тэнцүү: ${lin(m, b)} = {lin(n, c)}$.", f"Both sides equal the same $y$: ${lin(m, b)} = {lin(n, c)}$."), ("Хоёр илэрхийлэл хоёулаа $y$.", "Both expressions are $y$."), [f"Ne({m}, {n})"])


@B.kind("stripped-drill", 1, [(4, 3, -1), (-2, 2, 5), (3, -5, 4)])
def _(x, m, b):
    y = m * x + b
    return P(f"$x = {x}$ гэж олсон. $y = {lin(m, b)}$ бол системийн шийдийг бүтнээр нь бичээрэй.", f"You found $x = {x}$. If $y = {lin(m, b)}$, write the full solution of the system.", f"${pt(x, y)}$", pw(x, y, (f"${pt(x, m*x)}$", "arith", ("Сул гишүүнийг орхижээ.", "The constant was left out."))),
             (f"$y = {m} \\cdot {par(x)} {sg(b)} = {y}$.",) * 2, ("$y$-ийг ч олох хэрэгтэй.", "You need $y$ as well."), [f"Eq({m}*({x})+({b}), {y})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Орлуулах арга", "Substitution"),
         ("Нэг хувьсагчийг илэрхийлж, нөгөө тэгшитгэлд орлуулна. Хариуг шалгана.", "Express one unknown, substitute into the other equation, and check."),
         ("Системийг орлуулах аргаар бодох.", "Solve a system by substitution."),
         ("Коэффициент нь $1$ байгаа хувьсагчийг илэрхийлэх нь хялбар.", "It is easiest to express an unknown with coefficient $1$."))


@C.kind("direct", 1, [(2, (3, 1)), (3, (2, 2)), (4, (1, 3))])
def _(m, uv):
    p, q = uv
    x = {2: 3, 3: 2, 4: 1}[m]
    y = m * x
    c = p * x + q * y
    return P(f"Системийг бодоорой: ${sysm(f'y = {m}x', eq(p, q, c))}$", f"Solve the system: ${sysm(f'y = {m}x', eq(p, q, c))}$", f"${pt(x, y)}$", pw(x, y, (f"$x = {x}$", "stopped")),
             (f"${cf(p, 'x')} + {'' if q == 1 else q}({m}x) = {c}$, ${p+q*m}x = {c}$, $x = {x}$, $y = {m} \\cdot {x} = {y}$.",) * 2, ("$y$-ийн оронд орлуулаарай.", "Replace $y$."), [f"Eq({m}*{x}, {y})", ck(p, q, c, x, y)])


@C.kind("direct", 2, [((2, 1), 3, 2, (2, 5)), ((3, -4), 2, 1, (3, 5)), ((-1, 6), 4, 3, (2, 4))])
def _(e, p, q, s):
    (m, b), (x, y) = e, s
    c = p * x + q * y
    return P(f"Системийг орлуулах аргаар бодоорой: ${sysm(f'y = {lin(m, b)}', eq(p, q, c))}$", f"Solve by substitution: ${sysm(f'y = {lin(m, b)}', eq(p, q, c))}$", f"${pt(x, y)}$", pw(x, y, (f"${pt(Q(c - b, p + q*m), m*Q(c - b, p + q*m)+b)}$", "no-brackets")) if q != 1 else pw(x, y),
             (f"${p}x + {'' if q == 1 else q}({lin(m, b)}) = {c}$, ${lin(p+q*m, q*b)} = {c}$, $x = {x}$, $y = {y}$.",) * 2, ("Илэрхийллийг хаалтад бичээрэй.", "Put the expression in brackets."), [f"Eq({m}*{x}+({b}), {y})", ck(p, q, c, x, y)])


@C.kind("direct", 2, [((3, -1), (-1, 7), (2, 5)), ((2, -5), (-3, 10), (3, 1)), ((4, 3), (1, -3), (-2, -5))])
def _(e, f, s):
    x, y = s
    return P(f"Системийг бодоорой: ${sysm(f'y = {lin(*e)}', f'y = {lin(*f)}')}$", f"Solve the system: ${sysm(f'y = {lin(*e)}', f'y = {lin(*f)}')}$", f"${pt(x, y)}$", pw(x, y, (f"${pt(0, e[1])}$", "one-equation")),
             (f"${lin(*e)} = {lin(*f)}$, ${e[0]-f[0]}x = {f[1]-e[1]}$, $x = {x}$. $y = {e[0]} \\cdot {par(x)} {sg(e[1])} = {y}$.",) * 2, ("Хоёр илэрхийллийг тэнцүүлээрэй.", "Set the two expressions equal."), [f"Eq({e[0]}*({x})+({e[1]}), {y})", f"Eq({f[0]}*({x})+({f[1]}), {y})"])


@C.kind("multi-step", 2, [((1, 3), (2, -1), (4, 2)), ((1, -2), (3, 1), (5, 1)), ((1, 4), (3, 2), (-3, 2))])
def _(e, f, s):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y
    return P(f"$x$-ийг илэрхийлж, системийг бодоорой: ${sysm(eq(*e, c), eq(*f, d))}$", f"Express $x$ and solve: ${sysm(eq(*e, c), eq(*f, d))}$", f"${pt(x, y)}$", pw(x, y, (f"$y = {y}$", "stopped")),
             (f"$x = {c} {sg(-e[1])}y$. ${f[0]}({c} {sg(-e[1])}y) {'-' if f[1] < 0 else '+'} {cf(abs(f[1]), 'y')} = {d}$, $y = {y}$, $x = {x}$.",) * 2, ("Эхний тэгшитгэлээс $x$-ийг ганцааранг нь үлдээгээрэй.", "Get $x$ alone in the first equation."), [ck(*e, c, x, y), ck(*f, d, x, y)])


@C.kind("multi-step", 3, [((2, 3), 1, 12), ((5, -2), 3, 9), ((3, 4), 2, 22)])
def _(e, k, c):
    # y = x + k ; a x + b y = c
    a, b = e
    x = Q(c - b*k, a + b)
    while x.q != 1:
        c += 1
        x = Q(c - b*k, a + b)
    y = x + k
    return P(f"$y$ нь $x$-ээс {W(k,'ins')} их, ${eq(a, b, c)}$. $x$, $y$-ийг олоорой.", f"$y$ is ${k}$ more than $x$, and ${eq(a, b, c)}$. Find $x$ and $y$.", f"$x = {x},\\ y = {y}$", [(f"$x = {y},\\ y = {x}$", "swap-xy"), (f"$x = {x},\\ y = {x-k}$", "sign"), (f"$x = {x+1},\\ y = {y+1}$", "arith")],
             (f"$y = x + {k}$. ${a}x {'-' if b < 0 else '+'} {abs(b)}(x + {k}) = {c}$, ${a+b}x = {c-b*k}$, $x = {x}$, $y = {y}$.",) * 2, ("Эхний өгүүлбэрийг тэгшитгэл болгоорой.", "Turn the sentence into an equation."), [ck(a, b, c, x, y), f"Eq({y}-({x}), {k})"])


@C.kind("reverse", 3, [((2, 3), 5, 2), ((-1, 4), 3, 1), ((3, -2), 4, 3)])
def _(s, m, k):
    x, y = s
    b = y - m * x
    c = k * x + y
    return P(f"$y = {m}x + b$ ба ${eq(k, 1, c)}$ шулуун $x = {x}$ үед огтлолцоно. $b$-г олоорой.", f"The lines $y = {m}x + b$ and ${eq(k, 1, c)}$ cross where $x = {x}$. Find $b$.", f"${b}$", [(f"${y}$", "stopped", ("Энэ нь огтлолцлын цэгийн $y$.", "That is the $y$ of the crossing point.")), (f"${y+m*x}$", "sign"), (f"${c}$", "arith"), (f"${b+1}$", "arith")],
             (f"Хоёр дахь тэгшитгэлээс $y = {c} - {val(k, x)} = {y}$. ${y} = {m} \\cdot {par(x)} + b$, $b = {b}$.", f"From the second equation $y = {c} - {val(k, x)} = {y}$. ${y} = {m} \\cdot {par(x)} + b$, so $b = {b}$."), ("Эхлээд огтлолцлын цэгийн $y$-ийг ол.", "Find the $y$ of the crossing point first."), [ck(k, 1, c, x, y), f"Eq({m}*({x})+({b}), {y})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Устгах арга", "Elimination"),
         ("Нэг хувьсагчийн коэффициентыг тэнцүүлээд, нэмэх эсвэл хасах үйлдлээр устгана.", "Match the coefficients of one unknown, then add or subtract to remove it."),
         ("Системийг нэмэх, хасах аргаар бодох.", "Solve a system by adding or subtracting the equations."),
         ("Тэмдэг эсрэг бол нэмнэ, ижил бол хасна.", "Opposite signs: add. Same signs: subtract."))


def elim(e, f, s, how, n):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y
    return c, d


@D.kind("stripped-drill", 1, [((3, 2), (5, -2), "+"), ((4, 3), (1, 3), "-"), ((2, -5), (2, 3), "-")])
def _(e, f, o):
    c, d = sum(e), sum(f)
    v = "y" if abs(e[1]) == abs(f[1]) else "x"
    add = o == "+"
    r = (("нэмнэ", "add"), ("хасна", "subtract"))
    g, w = (r[0], r[1]) if add else (r[1], r[0])
    u = "x" if v == "y" else "y"
    return P(f"${sysm(eq(*e, c), eq(*f, d))}$ системийн аль хувьсагч шууд устах вэ? Тэгшитгэлүүдийг нэмэх үү, хасах уу?", f"Which unknown of ${sysm(eq(*e, c), eq(*f, d))}$ can be removed at once? Do you add or subtract?", (f"${v}$, {g[0]}", f"${v}$, {g[1]}"),
             [((f"${v}$, {w[0]}", f"${v}$, {w[1]}"), "add-not-subtract", ("Тэмдгүүдийг жишээрэй: ижил бол хасна, эсрэг бол нэмнэ.", "Compare the signs: same means subtract, opposite means add.")), ((f"${u}$, {g[0]}", f"${u}$, {g[1]}"), "arith", ("Энэ хувьсагчийн коэффициентууд тэнцүү биш.", "The coefficients of this unknown are not equal.")), ((f"${u}$, {w[0]}", f"${u}$, {w[1]}"), "arith", ("Энэ хувьсагчийн коэффициентууд тэнцүү биш.", "The coefficients of this unknown are not equal."))],
             ((f"${v}$-ийн коэффициентууд " + ("эсрэг тэмдэгтэй тул нэмнэ." if add else "ижил тул хасна.")), (f"The coefficients of ${v}$ " + ("are opposite, so add." if add else "are the same, so subtract."))), ("Аль хувьсагчийн коэффициентууд тэнцүү юм бэ?", "Which unknown has matching coefficients?"), [f"Eq({abs(e[1] if v == 'y' else e[0])}, {abs(f[1] if v == 'y' else f[0])})"])


@D.kind("direct", 1, [((1, 1), (1, -1), (7, 3)), ((2, 3), (4, -3), (3, 2)), ((3, -5), (2, 5), (4, 1))])
def _(e, f, s):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y
    return P(f"Тэгшитгэлүүдийг нэмж бодоорой: ${sysm(eq(*e, c), eq(*f, d))}$", f"Solve by adding the equations: ${sysm(eq(*e, c), eq(*f, d))}$", f"${pt(x, y)}$", pw(x, y, (f"$x = {x}$", "stopped")),
             (f"Нэмбэл ${e[0]+f[0]}x = {c+d}$, $x = {x}$. Орлуулахад $y = {y}$.", f"Adding gives ${e[0]+f[0]}x = {c+d}$, so $x = {x}$. Substituting gives $y = {y}$."), ("Нэмэхэд аль хувьсагч алга болох вэ?", "Which unknown disappears when you add?"), [ck(*e, c, x, y), ck(*f, d, x, y)])


@D.kind("direct", 2, [((5, 2), (3, 2), (2, 4)), ((3, 4), (3, 1), (5, -1)), ((7, -2), (4, -2), (3, 5))])
def _(e, f, s):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y
    byy = e[1] == f[1]
    l = f"{e[0]-f[0]}x = {c-d}" if byy else f"{e[1]-f[1]}y = {c-d}"
    return P(f"Нэг тэгшитгэлээс нөгөөг хасаж бодоорой: ${sysm(eq(*e, c), eq(*f, d))}$", f"Solve by subtracting one equation from the other: ${sysm(eq(*e, c), eq(*f, d))}$", f"${pt(x, y)}$", pw(x, y, ((f"$x = {x}$" if byy else f"$y = {y}$"), "stopped")),
             (f"Хасвал ${l}$. Шийд ${pt(x, y)}$.", f"Subtracting gives ${l}$. The solution is ${pt(x, y)}$."), ("Хасахдаа гишүүн бүрийг хасна.", "Subtract every term."), [ck(*e, c, x, y), ck(*f, d, x, y)])


@D.kind("multi-step", 2, [((2, 1), (3, -2), (4, 1), 2), ((1, 3), (4, -1), (2, 5), 3), ((5, 2), (1, -1), (1, 3), 2)])
def _(e, f, s, k):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y
    first = abs(e[1]) * k == abs(f[1])
    g = (e[0]*k, e[1]*k, c*k) if first else (f[0]*k, f[1]*k, d*k)
    h = (*f, d) if first else (*e, c)
    n = ("Эхний", "first") if first else ("Хоёр дахь", "second")
    return P(f"Нэг тэгшитгэлийг тоогоор үржүүлж, системийг бодоорой: ${sysm(eq(*e, c), eq(*f, d))}$", f"Multiply one equation by a number and solve: ${sysm(eq(*e, c), eq(*f, d))}$", f"${pt(x, y)}$", pw(x, y),
             (f"{n[0]} тэгшитгэлийг {W(k,'ins')} үржүүлнэ: ${eq(*g)}$. Нэмбэл ${g[0]+h[0]}x = {g[2]+h[2]}$, $x = {x}$, $y = {y}$.", f"Multiply the {n[1]} equation by ${k}$: ${eq(*g)}$. Adding gives ${g[0]+h[0]}x = {g[2]+h[2]}$, $x = {x}$, $y = {y}$."), ("$y$-ийн коэффициентуудыг тэнцүүлээрэй.", "Match the coefficients of $y$."), [ck(*e, c, x, y), ck(*f, d, x, y), f"Eq({g[1]}+({h[1]}), 0)"])


@D.kind("multi-step", 3, [((2, 3), (5, -2), (1, 4)), ((3, 4), (2, -3), (5, 2)), ((4, 5), (3, -2), (2, -3))])
def _(e, f, s):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y
    p, q = -f[1], e[1]
    return P(f"Хоёр тэгшитгэлийг хоёуланг нь үржүүлж, системийг бодоорой: ${sysm(eq(*e, c), eq(*f, d))}$", f"Multiply both equations and solve: ${sysm(eq(*e, c), eq(*f, d))}$", f"${pt(x, y)}$", pw(x, y),
             (f"Эхнийг {W(p,'ins')}, хоёр дахийг {W(q,'ins')} үржүүлнэ: ${eq(e[0]*p, e[1]*p, c*p)}$, ${eq(f[0]*q, f[1]*q, d*q)}$. Нэмбэл ${e[0]*p+f[0]*q}x = {c*p+d*q}$, $x = {x}$, $y = {y}$.", f"Multiply the first by ${p}$ and the second by ${q}$: ${eq(e[0]*p, e[1]*p, c*p)}$, ${eq(f[0]*q, f[1]*q, d*q)}$. Adding gives ${e[0]*p+f[0]*q}x = {c*p+d*q}$, $x = {x}$, $y = {y}$."), ("$y$-ийн коэффициентуудын хамгийн бага ерөнхий хуваагдагчийг ол.", "Find the least common multiple of the coefficients of $y$."), [ck(*e, c, x, y), ck(*f, d, x, y), f"Eq({e[1]*p}+({f[1]*q}), 0)"])


@D.kind("multi-step", 3, [((3, 2), (2, 3), (5, 1)), ((4, 1), (1, 4), (3, 2)), ((5, 3), (3, 5), (2, 6))])
def _(e, f, s):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y
    k = e[0] + f[0]
    return P(f"Системийг бодолгүйгээр $x + y$-ийн утгыг олоорой: ${sysm(eq(*e, c), eq(*f, d))}$", f"Find $x + y$ without solving the system: ${sysm(eq(*e, c), eq(*f, d))}$", f"${x+y}$", [(f"${c+d}$", "stopped", ("Коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient.")), (f"${abs(x-y)}$", "add-not-subtract", ("Энэ нь ялгавар.", "That is the difference.")), (f"${x+y+1}$", "arith"), (f"${c-d}$", "add-not-subtract")],
             (f"Нэмбэл ${k}x + {k}y = {c+d}$, иймд $x + y = {x+y}$.", f"Adding gives ${k}x + {k}y = {c+d}$, so $x + y = {x+y}$."), ("Хоёр тэгшитгэлийг нэмээрэй.", "Add the two equations."), [ck(*e, c, x, y), ck(*f, d, x, y), f"Eq({c+d}, {k}*{x+y})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хэдэн шийдтэй вэ?", "How many solutions?"),
         ("Бодохоосоо өмнө налалт ба сул гишүүнийг жишнэ.", "Before solving, compare the slopes and the constants."),
         ("Нэг шийдтэй, шийдгүй, төгсгөлгүй олон шийдтэй системийг ялгах.", "Tell apart systems with one, no and infinitely many solutions."),
         ("Налалт өөр: нэг. Налалт ижил, огтлол өөр: шийдгүй. Хоёулаа ижил: төгсгөлгүй олон.", "Different slopes: one. Same slope, different intercepts: none. Both the same: infinitely many."))
ONE, NO, INF = ("нэг шийдтэй", "one solution"), ("шийдгүй", "no solution"), ("төгсгөлгүй олон шийдтэй", "infinitely many solutions")


def many(k, reason):
    """Options with the right count and a reason to it."""
    return [(t, {0: "slopes", 1: "parallel-same", 2: "parallel-same"}[i]) for i, t in enumerate((ONE, NO, INF)) if i != k] + [(("хоёр шийдтэй", "two solutions"), "wrong-reason", ("Хоёр шулуун яг хоёр цэгт огтлолцож болохгүй.", "Two lines cannot meet in exactly two points."))]


@E.kind("direct", 1, [((3, 2), (3, -5), 1), ((2, 4), (-2, 4), 0), ((-1, 6), (-1, 1), 1)])
def _(p, q, k):
    return P(f"Хэдэн шийдтэй вэ? ${sysm(f'y = {lin(*p)}', f'y = {lin(*q)}')}$", f"How many solutions? ${sysm(f'y = {lin(*p)}', f'y = {lin(*q)}')}$", (ONE, NO, INF)[k], many(k, 0),
             (f"Налалтууд ${p[0]}$ ба ${q[0]}$, огтлолууд ${p[1]}$ ба ${q[1]}$. " + ("Налалт өөр тул нэг цэгт огтлолцоно." if k == 0 else "Налалт ижил, огтлол өөр тул параллель."), f"The slopes are ${p[0]}$ and ${q[0]}$, the intercepts ${p[1]}$ and ${q[1]}$. " + ("Different slopes, so the lines meet once." if k == 0 else "Same slope, different intercepts, so they are parallel.")), ("Налалтуудыг жишээрэй.", "Compare the slopes."), [f"{'Ne' if k == 0 else 'Eq'}({p[0]}, {q[0]})", *([f"Ne({p[1]}, {q[1]})"] if k else [])])


@E.kind("explain", 2, [((1, 2, 5), 3), ((2, -1, 4), 2), ((3, 1, -2), 4)])
def _(e, k):
    f = tuple(k * v for v in e)
    return P(f"Хэдэн шийдтэй вэ? Хоёр тэгшитгэл хоорондоо ямар холбоотой вэ? ${sysm(eq(*e), eq(*f))}$", f"How many solutions? How are the two equations related? ${sysm(eq(*e), eq(*f))}$", (f"төгсгөлгүй олон, хоёр дахь нь эхнийхийг {W(k,'ins')} үржүүлсэн", f"infinitely many, the second is the first times ${k}$"),
             [(("шийдгүй, тэгшитгэлүүд өөр", "none, the equations are different"), "parallel-same"), (("нэг, хоёр тэгшитгэл нэг шийд өгнө", "one, two equations give one solution"), "wrong-reason", ("Хоёр дахь тэгшитгэл шинэ мэдээлэл өгөхгүй байна.", "The second equation adds nothing new.")), ((f"${k}$ шийдтэй, коэффициент {W(k,'ins')} үржигдсэн", f"${k}$ solutions, the coefficients are ${k}$ times as large"), "wrong-reason")],
             (f"${k}({eq(*e).split(' = ')[0]}) = {k} \\cdot {par(e[2])} = {f[2]}$. Нэг шулууны хоёр бичлэг.", f"${k}({eq(*e).split(' = ')[0]}) = {k} \\cdot {par(e[2])} = {f[2]}$. Two ways of writing one line."), ("Нэг тэгшитгэлийг үржүүлж нөгөөг гаргаж болох уу?", "Can one equation be multiplied to give the other?"), [f"Eq({k*e[0]}, {f[0]})", f"Eq({k*e[1]}, {f[1]})", f"Eq({k*e[2]}, {f[2]})"])


@E.kind("explain", 2, [((1, 1, 4), 2, 10), ((2, -3, 1), 3, 7), ((1, 5, -2), 4, 6)])
def _(e, k, d):
    f = (k*e[0], k*e[1], d)
    l = eq(*e).split(" = ")[0]
    return P(f"Эхний тэгшитгэлийг {W(k,'ins')} үржүүлээд хоёр дахьтай жишээрэй. Систем хэдэн шийдтэй вэ? ${sysm(eq(*e), eq(*f))}$", f"Multiply the first equation by ${k}$ and compare it with the second. How many solutions are there? ${sysm(eq(*e), eq(*f))}$", (f"шийдгүй, ${k*e[2]} \\ne {d}$", f"none, ${k*e[2]} \\ne {d}$"),
             [((f"төгсгөлгүй олон, зүүн тал ижил", "infinitely many, the left sides match"), "parallel-same"), ((f"нэг, ${k*e[2]} \\ne {d}$", f"one, ${k*e[2]} \\ne {d}$"), "slopes"), ((f"хоёр, ${k*e[2]}$ ба ${d}$", f"two, ${k*e[2]}$ and ${d}$"), "wrong-reason")],
             (f"${eq(f[0], f[1], k*e[2])}$, гэтэл хоёр дахь нь ${eq(*f)}$. Нэг илэрхийлэл хоёр өөр утгатай байж болохгүй.", f"${eq(f[0], f[1], k*e[2])}$, but the second says ${eq(*f)}$. One expression cannot have two values."), ("Зүүн талууд ижил болох уу?", "Do the left sides become equal?"), [f"Ne({k*e[2]}, {d})"])


@E.kind("reverse", 2, [((4, 3), 7), ((-2, 5), 1), ((5, -1), 6)])
def _(p, c):
    m, b = p
    return P(f"$y = {lin(m, b)}$ ба $y = kx + {c}$ систем шийдгүй байх $k$-г олоорой.", f"For which $k$ does the system $y = {lin(m, b)}$, $y = kx + {c}$ have no solution?", f"$k = {m}$", [(f"$k = {-m}$", "sign"), (f"$k = {b}$", "slopes", ("Энэ нь огтлол, налалт биш.", "That is the intercept, not the slope.")), (f"$k = {rat(Q(1, m))}$", "slopes"), ((f"$k \\ne {m}$",) * 2, "slopes", ("Налалт өөр бол шулуунууд огтлолцоно.", "If the slopes differ, the lines meet."))],
             (f"Параллель байхын тулд налалт ижил: $k = {m}$. Огтлолууд ${b} \\ne {c}$.", f"To be parallel the slopes must be equal: $k = {m}$. The intercepts ${b} \\ne {c}$."), ("Ямар үед хоёр шулуун огтлолцохгүй вэ?", "When do two lines never meet?"), [f"Ne({b}, {c})"])


@E.kind("reverse", 3, [((2, 3, 4), 3), ((1, -4, 5), 2), ((5, 2, 3), 4)])
def _(e, k):
    return P(f"Систем төгсгөлгүй олон шийдтэй байх $a$-г олоорой: ${sysm(eq(*e), eq(k*e[0], k*e[1], 'a'))}$", f"Find $a$ so that the system has infinitely many solutions: ${sysm(eq(*e), eq(k*e[0], k*e[1], 'a'))}$", f"$a = {k*e[2]}$", [(f"$a = {e[2]}$", "parallel-same", ("Баруун талыг бас үржүүлэх хэрэгтэй.", "The right side has to be multiplied too.")), (f"$a = {k+e[2]}$", "arith"), (f"$a = {-k*e[2]}$", "sign"), (f"$a = 0$", "wrong-reason")],
             (f"Хоёр дахь тэгшитгэл эхнийхийг {W(k,'ins')} үржүүлсэн байх ёстой: $a = {k} \\cdot {e[2]} = {k*e[2]}$.", f"The second equation must be ${k}$ times the first: $a = {k} \\cdot {e[2]} = {k*e[2]}$."), ("Зүүн тал хэд дахин өссөн бэ?", "By what factor did the left side grow?"), [f"Eq({k}*{e[2]}, {k*e[2]})"])


@E.kind("multi-step", 2, [((2, 1), (4, 2), 8, 6), ((3, -1), (6, -2), 5, 1), ((1, 2), (3, 6), 4, 9)])
def _(e, f, c, d):
    r = f[0] // e[0]
    return P(f"Нямаа системийг бодож байгаад $0 = {r*c-d}$ гэсэн мөр гаргав. Энэ юу гэсэн үг вэ? ${sysm(eq(*e, c), eq(*f, d))}$", f"While solving, Nyamaa got the line $0 = {r*c-d}$. What does it mean? ${sysm(eq(*e, c), eq(*f, d))}$", ("систем шийдгүй", "the system has no solution"), [(("шийд нь $0$", "the solution is $0$"), "wrong-reason", ("Хувьсагч хоёулаа устсан, утга олдоогүй.", "Both unknowns vanished, no value was found.")), (("төгсгөлгүй олон шийдтэй", "infinitely many solutions"), "parallel-same", ("Энэ нь $0 = 0$ гарсан үед үнэн.", "That is when you get $0 = 0$.")), ((f"$x = {r*c-d}$",) * 2, "wrong-reason")],
             (f"$0 = {r*c-d}$ хэзээ ч үнэн биш. Иймд хоёр тэгшитгэлийг зэрэг хангах хос байхгүй.", f"$0 = {r*c-d}$ is never true, so no pair satisfies both equations."), ("Энэ тэнцэтгэл үнэн үү?", "Is that equality true?"), [f"Ne({r*c-d}, 0)", f"Eq({r*e[1]}, {f[1]})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
          ("Хоёр үл мэдэгдэгчийг нэрлэж, хоёр тэгшитгэл бичнэ. Хариуг нөхцөлд шалгана.", "Name two unknowns and write two equations. Check the answer in the story."),
          ("Бодит бодлогоос систем зохиож бодох.", "Build a system from a story and solve it."),
          ("Нэг тэгшитгэл тоо ширхэгийг, нөгөө нь мөнгө, насыг, эсвэл уртыг илэрхийлнэ.", "One equation counts things, the other gives money, ages or lengths."))


@G_.kind("modelling", 1, [(30, 6), (45, 11), (52, 14)])
def _(s, d):
    x, y = Q(s + d, 2), Q(s - d, 2)
    if x.q != 1:
        d += 1
        x, y = Q(s + d, 2), Q(s - d, 2)
    return P(f"Хоёр тооны нийлбэр ${s}$, ялгавар ${d}$. Хоёр тоог олоорой.", f"The sum of two numbers is ${s}$ and their difference is ${d}$. Find the numbers.", f"${x},\\ {y}$", [(f"${s},\\ {d}$", "wrong-story"), (f"${s-d},\\ {d}$", "wrong-story", ("Ялгавар нь тоонуудын нэг биш.", "The difference is not one of the numbers.")), (f"${rat(Q(s,2))},\\ {rat(Q(s,2)-d)}$", "arith"), (f"${x+1},\\ {y-1}$", "arith")],
             (f"$x + y = {s}$, $x - y = {d}$. $2x = {s+d}$, $x = {x}$, $y = {y}$.",) * 2, ("Хоёр тэгшитгэлийг нэмээрэй.", "Add the two equations."), [f"Eq({x}+{y}, {s})", f"Eq({x}-{y}, {d})"])


@G_.kind("modelling", 2, [(20, 3000, 1500, 8), (35, 4000, 2500, 15), (24, 5000, 3000, 9)])
def _(n, a, b, x):
    t = a*x + b*(n-x)
    y = n - x
    return P(f"Тоглолтод ${n}$ тасалбар зарж ${big(t)}$ төгрөг цуглуулав. Том хүний тасалбар ${a}$, хүүхдийнх ${b}$ төгрөг. Тус бүрээс хэдийг зарсан бэ?", f"A concert sold ${n}$ tickets for ${big(t)}$ tugriks. An adult ticket is ${a}$ and a child ticket ${b}$ tugriks. How many of each were sold?", (f"том хүн ${x}$, хүүхэд ${y}$", f"${x}$ adult, ${y}$ child"),
             [((f"том хүн ${y}$, хүүхэд ${x}$", f"${y}$ adult, ${x}$ child"), "reversed"), ((f"том хүн ${x+1}$, хүүхэд ${y-1}$", f"${x+1}$ adult, ${y-1}$ child"), "arith"), ((f"том хүн ${x-2}$, хүүхэд ${y+2}$", f"${x-2}$ adult, ${y+2}$ child"), "arith")],
             (f"$x + y = {n}$, ${a}x + {b}y = {big(t)}$. $y = {n} - x$ гэж орлуулбал ${a-b}x = {big(t-b*n)}$, $x = {x}$, $y = {y}$.", f"$x + y = {n}$, ${a}x + {b}y = {big(t)}$. With $y = {n} - x$ we get ${a-b}x = {big(t-b*n)}$, $x = {x}$, $y = {y}$."), ("Нэг тэгшитгэл тоогоор, нэг нь мөнгөөр.", "One equation for the count, one for the money."), [f"Eq({x}+{y}, {n})", f"Eq({a}*{x}+{b}*{y}, {t})"])


@G_.kind("modelling", 2, [(3, 2, 1, 4, 600, 1200), (2, 5, 4, 1, 1500, 800), (5, 2, 3, 4, 700, 900)])
def _(a, b, c, d, u, v):
    s, t = a*u + b*v, c*u + d*v
    return P(f"${a}$ дэвтэр, ${b}$ үзэг ${big(s)}$ төгрөг. ${c}$ дэвтэр, ${d}$ үзэг ${big(t)}$ төгрөг. Нэг дэвтэр, нэг үзэг тус бүр хэдэн төгрөг вэ?", f"${a}$ notebooks and ${b}$ pens cost ${big(s)}$ tugriks. ${c}$ notebooks and ${d}$ pens cost ${big(t)}$ tugriks. What does one of each cost?".replace("1$ notebooks", "1$ notebook"), (f"дэвтэр ${u}$, үзэг ${v}$", f"notebook ${u}$, pen ${v}$"),
             [((f"дэвтэр ${v}$, үзэг ${u}$", f"notebook ${v}$, pen ${u}$"), "reversed"), ((f"дэвтэр ${u+100}$, үзэг ${v-100}$", f"notebook ${u+100}$, pen ${v-100}$"), "arith"), ((f"дэвтэр ${u-100}$, үзэг ${v+100}$", f"notebook ${u-100}$, pen ${v+100}$"), "arith")],
             (f"${eq(a, b, big(s))}$, ${eq(c, d, big(t))}$. $x = {u}$, $y = {v}$.",) * 2, ("Нэг хувьсагчийн коэффициентыг тэнцүүлээрэй.", "Match the coefficients of one unknown."), [f"Eq({a}*{u}+{b}*{v}, {s})", f"Eq({c}*{u}+{d}*{v}, {t})"])


@G_.kind("modelling", 2, [(15, 48, 33), (20, 70, 45), (12, 40, 26)])
def _(n, legs, _z):
    x = Q(legs - 2*n, 2)
    y = n - x
    return P(f"Хашаанд хонь ба тахиа нийт ${n}$ байна. Хөлийн тоо нийт ${legs}$. Хонь хэд, тахиа хэд вэ?", f"A yard holds ${n}$ sheep and hens altogether, with ${legs}$ legs. How many sheep and how many hens are there?", (f"хонь ${x}$, тахиа ${y}$", f"${x}$ sheep, ${y}$ hens"),
             [((f"хонь ${y}$, тахиа ${x}$", f"${y}$ sheep, ${x}$ hens"), "reversed"), ((f"хонь ${rat(Q(legs,4))}$, тахиа ${rat(n-Q(legs,4))}$", f"${rat(Q(legs,4))}$ sheep, ${rat(n-Q(legs,4))}$ hens"), "wrong-story", ("Тахианы хөлийг тооцоогүй байна.", "The hens' legs were not counted.")), ((f"хонь ${x+1}$, тахиа ${y-1}$", f"${x+1}$ sheep, ${y-1}$ hens"), "arith"), ((f"хонь ${x-1}$, тахиа ${y+1}$", f"${x-1}$ sheep, ${y+1}$ hens"), "arith")],
             (f"$x + y = {n}$, $4x + 2y = {legs}$. $2x = {legs} - {2*n} = {legs-2*n}$, $x = {x}$, $y = {y}$.",) * 2, ("Хонь дөрвөн хөлтэй, тахиа хоёр хөлтэй.", "A sheep has four legs, a hen has two."), [f"Eq({x}+{y}, {n})", f"Eq(4*{x}+2*{y}, {legs})"])


@G_.kind("modelling", 3, [(36, 3, 6), (40, 4, 8), (50, 5, 5)])
def _(s, k, f):
    # father + son = s ; f years later father = m*son'
    from sympy import symbols
    son = Q(s, k + 1)
    if son.q != 1:
        s = (k + 1) * (s // (k + 1))
        son = Q(s, k + 1)
    dad = k * son
    return P(f"Аав хүү хоёрын нас нийлээд ${s}$. Аавын нас хүүгийнхээс ${k}$ дахин их. ${f}$ жилийн дараа аав хүүгээсээ хэдэн насаар ах байх вэ?", f"A father and son are ${s}$ years old together. The father is ${k}$ times as old as the son. By how many years will the father be older in ${f}$ years?", (f"${dad-son}$ нас", f"${dad-son}$ years"),
             [((f"${dad-son+f}$ нас", f"${dad-son+f}$ years"), "wrong-story", ("Насны зөрүү өөрчлөгддөггүй: хоёулаа адил нэмэгдэнэ.", "The difference in age never changes: both get older equally.")), ((f"${dad}$ нас", f"${dad}$ years"), "stopped", ("Энэ нь аавын одоогийн нас.", "That is the father's age now.")), ((f"${son}$ нас", f"${son}$ years"), "stopped", ("Энэ нь хүүгийн одоогийн нас.", "That is the son's age now.")), ((f"${k*(son+f)-(son+f)}$ нас", f"${k*(son+f)-(son+f)}$ years"), "wrong-story")],
             (f"$x + y = {s}$, $x = {k}y$. $y = {son}$, $x = {dad}$. Зөрүү ${dad} - {son} = {dad-son}$, хэзээ ч өөрчлөгдөхгүй.", f"$x + y = {s}$, $x = {k}y$. $y = {son}$, $x = {dad}$. The difference is ${dad} - {son} = {dad-son}$ and it never changes."), ("Насны зөрүү жил бүр өөрчлөгдөх үү?", "Does the difference in ages change each year?"), [f"Eq({dad}+{son}, {s})", f"Eq({k}*{son}, {dad})"])


@G_.kind("modelling", 2, [(34, 5), (46, 7), (60, 10)])
def _(p, d):
    l, w = Q(p // 2 + d, 2), Q(p // 2 - d, 2)
    if l.q != 1:
        d += 1
        l, w = Q(p // 2 + d, 2), Q(p // 2 - d, 2)
    return P(f"Тэгш өнцөгт талбайн периметр ${p}$ м, урт нь өргөнөөсөө ${d}$ м их. Талбайг олоорой.", f"A rectangular plot has perimeter ${p}$ m and is ${d}$ m longer than it is wide. Find its area.", (f"${l*w}$ м²", f"${l*w}$ m²"),
             [((f"${l+w}$ м²", f"${l+w}$ m²"), "stopped", ("Энэ нь урт ба өргөний нийлбэр.", "That is the length plus the width.")), ((f"${(p-w)*w}$ м²", f"${(p-w)*w}$ m²"), "wrong-story", ("Периметр хоёр урт, хоёр өргөнөөс бүрдэнэ.", "A perimeter has two lengths and two widths.")), ((f"${l*w+d}$ м²", f"${l*w+d}$ m²"), "arith")],
             (f"$2x + 2y = {p}$, $x - y = {d}$. $x = {l}$, $y = {w}$, талбай ${l} \\cdot {w} = {l*w}$ м².", f"$2x + 2y = {p}$, $x - y = {d}$. $x = {l}$, $y = {w}$, and the area is ${l} \\cdot {w} = {l*w}$ m²."), ("Эхлээд урт, өргөнийг ол.", "Find the length and the width first."), [f"Eq(2*{l}+2*{w}, {p})", f"Eq({l}-{w}, {d})"])


@G_.kind("compare", 3, [(5000, 200, 2000, 350), (8000, 150, 3000, 400), (6000, 100, 1500, 250)])
def _(b, m, c, n):
    x = Q(b - c, n - m)
    y = b + m * x
    return P(f"А багц сард ${b}$ төгрөг, минутад ${m}$ төгрөг. Б багц сард ${c}$ төгрөг, минутад ${n}$ төгрөг. Хэдэн минут ярихад төлбөр тэнцэх вэ? Түүнээс олон ярих хүнд аль багц хямд вэ?", f"Plan A costs ${b}$ tugriks a month plus ${m}$ a minute. Plan B costs ${c}$ a month plus ${n}$ a minute. For how many minutes do they cost the same? Which is cheaper for someone who talks more?", (f"${rat(x)}$ минут, А багц", f"${rat(x)}$ minutes, plan A"),
             [((f"${rat(x)}$ минут, Б багц", f"${rat(x)}$ minutes, plan B"), "reversed", ("Минутын үнэ багатай нь удаан ярихад хямд.", "The lower price per minute wins for long calls.")), ((f"${rat(x+5)}$ минут, А багц", f"${rat(x+5)}$ minutes, plan A"), "arith"), ((f"${rat(x/2)}$ минут, Б багц", f"${rat(x/2)}$ minutes, plan B"), "arith")],
             (f"${b} + {m}x = {c} + {n}x$, ${b-c} = {n-m}x$, $x = {rat(x)}$. А багцний минутын үнэ бага.", f"${b} + {m}x = {c} + {n}x$, ${b-c} = {n-m}x$, $x = {rat(x)}$. Plan A has the lower price per minute."), ("Хоёр төлбөрийг тэнцүүлээрэй.", "Set the two costs equal."), [f"Eq({b}+{m}*{x}, {c}+{n}*{x})", f"{m} < {n}"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдаатай алхмыг нэрлээд зөв шийдийг бичнэ.", "Name the wrong step and give the right solution."),
         ("Орлуулах, устгах аргын түгээмэл алдааг таних.", "Recognise the usual mistakes in substitution and elimination."),
         ("Хариуг хоёр тэгшитгэлд хоёуланд нь шалгана.", "Check the answer in both equations."))


@G.kind("find-the-mistake", 1, [((3, 2), (1, 1), (1, -2)), ((1, 5), (2, 1), (1, 1)), ((4, 1), (1, 3), (2, -1))])
def _(s, e, f):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y + 3
    # x', y' true solution
    D_ = e[0]*f[1] - e[1]*f[0]
    X_, Y_ = Q(c*f[1] - e[1]*d, D_), Q(e[0]*d - c*f[0], D_)
    return P(f"Содном ${pt(x, y)}$ хосыг зөвхөн эхний тэгшитгэлд шалгаад «шийд мөн» гэв. Зөв үү? ${sysm(eq(*e, c), eq(*f, d))}$", f"Sodnom checked ${pt(x, y)}$ in the first equation only and said it is the solution. Is that right? ${sysm(eq(*e, c), eq(*f, d))}$", (f"үгүй, хоёр дахьд ${d-3} \\ne {d}$", f"no, the second gives ${d-3} \\ne {d}$"),
             [(("тийм, нэг шалгалт хангалттай", "yes, one check is enough"), "one-equation"), ((f"үгүй, эхнийхэд ${c+1} \\ne {c}$", f"no, the first gives ${c+1} \\ne {c}$"), "arith"), ((f"тийм, хоёр дахьд ${d} = {d}$", f"yes, the second gives ${d} = {d}$"), "arith")],
             (f"${eq(*f, d)}$ тэгшитгэлийн зүүн тал ${d-3}$ болно, ${d}$ биш.", f"The left side of ${eq(*f, d)}$ becomes ${d-3}$, not ${d}$."), ("Хоёр дахь тэгшитгэлд орлуулаарай.", "Substitute into the second equation."), [ck(*e, c, x, y), ck(*f, d - 3, x, y)])


@G.kind("find-the-mistake", 2, [((2, 3), 3, -2, 0), ((1, -4), 5, -3, 0), ((3, 1), 7, -2, 0)])
def _(e, p, q, _z):
    m, b = e
    k = -q
    x = 6 if p + q*m == 1 else 2
    y = m*x + b
    c = p*x + q*y
    return P(f"Цэрэн $y = {lin(m, b)}$ илэрхийллийг ${eq(p, q, c)}$ тэгшитгэлд орлуулаад ${p}x - {k*m}x {sg(b)} = {c}$ гэж бичив. Алдааг засаж, системийг бодоорой.", f"Tseren put $y = {lin(m, b)}$ into ${eq(p, q, c)}$ and wrote ${p}x - {k*m}x {sg(b)} = {c}$. Fix the mistake and solve the system.", f"${pt(x, y)}$",
             [(f"${pt(Q(c-b, p-k*m), m*Q(c-b, p-k*m)+b)}$", "no-brackets"), (f"${pt(Q(c-k*b, p-k*m), m*Q(c-k*b, p-k*m)+b)}$", "sign"), (f"${pt(y, x)}$", "swap-xy"), (f"${pt(x+1, y+m)}$", "arith")],
             (f"$-{k}$ хоёр гишүүнд хоёуланд нь үржигдэнэ: ${p}x - {k*m}x {sg(-k*b)} = {c}$. $x = {x}$, $y = {y}$.", f"$-{k}$ multiplies both terms: ${p}x - {k*m}x {sg(-k*b)} = {c}$. $x = {x}$, $y = {y}$."), ("Орлуулгад хаалт тавиарай.", "Use brackets in the substitution."), [f"Eq({m}*{x}+({b}), {y})", ck(p, q, c, x, y)])


@G.kind("find-the-mistake", 2, [((5, 3), (2, 3), (3, 1)), ((4, 7), (1, 7), (2, 3)), ((6, 5), (4, 5), (4, -1))])
def _(e, f, s):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y
    return P(f"Байгаль хоёр тэгшитгэлийг нэмээд «$y$ устлаа, ${e[0]+f[0]}x = {c+d}$» гэв. Алдааг тайлбарлаж, системийг бодоорой: ${sysm(eq(*e, c), eq(*f, d))}$", f"Baigal added the equations and said “$y$ is gone, ${e[0]+f[0]}x = {c+d}$”. Explain the mistake and solve: ${sysm(eq(*e, c), eq(*f, d))}$", (f"хасах ёстой байсан, ${pt(x, y)}$", f"they should be subtracted, ${pt(x, y)}$"),
             [((f"алдаагүй, $x = {rat(Q(c+d, e[0]+f[0]))}$", f"no mistake, $x = {rat(Q(c+d, e[0]+f[0]))}$"), "add-not-subtract"), ((f"хасах ёстой байсан, ${pt(y, x)}$", f"they should be subtracted, ${pt(y, x)}$"), "swap-xy"), ((f"үржүүлэх ёстой байсан, ${pt(x+1, y)}$", f"they should be multiplied, ${pt(x+1, y)}$"), "wrong-reason")],
             (f"$y$-ийн коэффициентууд ижил тэмдэгтэй: нэмбэл ${e[1]+f[1]}y$ үлдэнэ. Хасвал ${e[0]-f[0]}x = {c-d}$, $x = {x}$, $y = {y}$.", f"The coefficients of $y$ have the same sign: adding leaves ${e[1]+f[1]}y$. Subtracting gives ${e[0]-f[0]}x = {c-d}$, $x = {x}$, $y = {y}$."), (f"${e[1]}y + {f[1]}y$ хэд вэ?", f"What is ${e[1]}y + {f[1]}y$?"), [ck(*e, c, x, y), ck(*f, d, x, y)])


@G.kind("find-the-mistake", 2, [((3, 2), (3, -4), (4, 1)), ((5, 1), (5, -2), (2, 3)), ((2, 5), (2, -1), (3, 2))])
def _(e, f, s):
    x, y = s
    c, d = e[0]*x + e[1]*y, f[0]*x + f[1]*y
    w = e[1] + f[1]
    ws = f"{cf(w, 'y')} = {c-d}"
    return P(f"Дорж хоёр тэгшитгэлийг хасаад ${ws}$ гэж гаргав: ${sysm(eq(*e, c), eq(*f, d))}$ Зөв мөрийг бичиж, $y$-ийг олоорой.", f"Dorj subtracted the equations and got ${ws}$: ${sysm(eq(*e, c), eq(*f, d))}$ Write the right line and find $y$.", f"${e[1]-f[1]}y = {c-d},\\ y = {y}$",
             [(f"${ws},\\ y = {rat(Q(c-d, w))}$", "sign", ("Сөрөг гишүүнийг хасахад нэмэгдэнэ.", "Subtracting a negative term adds it.")), (f"${e[1]-f[1]}y = {c+d},\\ y = {rat(Q(c+d, e[1]-f[1]))}$", "arith", ("Баруун талыг ч хасна.", "The right sides are subtracted too.")), (f"${e[1]-f[1]}y = {c-d},\\ y = {y+1}$", "arith")],
             (f"${cf(e[1], 'y')} - ({cf(f[1], 'y')}) = {e[1]-f[1]}y$. ${e[1]-f[1]}y = {c-d}$, $y = {y}$.",) * 2, ("Хасах тэмдэг гишүүн бүрийн тэмдгийг солино.", "The minus changes the sign of every term."), [ck(*e, c, x, y), ck(*f, d, x, y), f"Eq({e[1]-f[1]}*{y}, {c-d})"])


@G.kind("find-the-mistake", 1, [(2, 7, 2, 1), (-3, 4, -3, -4), (5, 0, 5, 9)])
def _(m, b, n, c):
    return P(f"Ганаа «$y = {lin(m, b)}$ ба $y = {lin(n, c)}$ налалт нь ижил тул төгсгөлгүй олон шийдтэй» гэв. Зөв үү? Засаарай.", f"Ganaa says “$y = {lin(m, b)}$ and $y = {lin(n, c)}$ have the same slope, so there are infinitely many solutions”. Correct this.", ("шийдгүй, огтлолууд нь өөр", "no solution, the intercepts differ"),
             [(("зөв, налалт ижил", "it is right, the slopes are equal"), "parallel-same"), (("нэг шийдтэй, огтлолууд нь өөр", "one solution, the intercepts differ"), "slopes"), (("хоёр шийдтэй, хоёр шулуун", "two solutions, two lines"), "wrong-reason")],
             (f"$x = 0$ үед $y = {b}$ ба $y = {c}$: өөр цэгүүд. Параллель шулуунууд огтлолцохгүй.", f"At $x = 0$, $y = {b}$ and $y = {c}$: different points. Parallel lines never meet."), ("Хоёр шулуун нэг цэгтэй юу?", "Do the lines share a point?"), [f"Ne({b}, {c})"])


@G.kind("find-the-mistake", 3, [(12, 500, 100, 0, 5), (18, 1000, 500, 0, 8), (25, 5000, 1000, 0, 10)])
def _(n, a, b, _t, x):
    y = n - x
    t = a*x + b*y
    return P(f"${n}$ мөнгөн дэвсгэрт байна: зарим нь ${a}$, бусад нь ${b}$ төгрөгийнх, нийт ${big(t)}$ төгрөг. Оюун $x + y = {big(t)}$, ${a}x + {b}y = {n}$ гэж бичив. Засаад бодоорой.", f"There are ${n}$ banknotes, some of ${a}$ and the rest of ${b}$ tugriks, ${big(t)}$ tugriks in all. Oyun wrote $x + y = {big(t)}$, ${a}x + {b}y = {n}$. Fix this and solve.", f"$x = {x},\\ y = {y}$", [(f"$x = {y},\\ y = {x}$", "reversed"), (f"$x = {x+1},\\ y = {y-1}$", "arith"), (f"$x = {x-1},\\ y = {y+1}$", "arith")],
             (f"Тоо ширхэг: $x + y = {n}$. Мөнгө: ${a}x + {b}y = {big(t)}$. ${a-b}x = {big(t-b*n)}$, $x = {x}$, $y = {y}$.", f"Count: $x + y = {n}$. Money: ${a}x + {b}y = {big(t)}$. ${a-b}x = {big(t-b*n)}$, $x = {x}$, $y = {y}$."), ("$x + y$ юуг илэрхийлж байна вэ?", "What does $x + y$ stand for?"), [f"Eq({x}+{y}, {n})", f"Eq({a}*{x}+{b}*{y}, {t})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Аль арга тохиромжтой вэ?", "Choosing a method"),
         ("Тохирох аргаараа бодоод, хариугаа шалгана.", "Use the method that suits the system. Check the answer."),
         ("Системд тохирох аргыг сонгож, бутархай, хаалттай системийг бодох.", "Choose a method that fits, and handle brackets and fractions."),
         ("Эхлээд тэгшитгэлүүдийг $ax + by = c$ хэлбэрт оруулна.", "First put the equations in the form $ax + by = c$."))


@H.kind("explain", 1, [("y = 4x - 1", "3x + 2y = 9", (1, 3), "s"), ("5x + 3y = 21", "2x - 3y = 0", (3, 2), "e"), ("x = 2y + 5", "4x - y = 13", (3, -1), "s")])
def _(e, f, s, k):
    r = (("орлуулах арга", "substitution"), ("устгах арга", "elimination"))
    g, w = (r[0], r[1]) if k == "s" else (r[1], r[0])
    x, y = s
    T = lambda q: q.replace("4x", "4*x").replace("3x", "3*x").replace("5x", "5*x").replace("2x", "2*x").replace("2y", "2*y").replace("3y", "3*y")
    ch = [f"Eq(({T(z).split(' = ')[0]}).subs({{x: {x}, y: {y}}}), ({T(z).split(' = ')[1]})*1)" for z in ()]
    ev = lambda z: [str(eval(T(q), {"x": x, "y": y})) for q in z.split(" = ")]
    return P(f"Аль арга илүү хурдан бэ? Тэр аргаараа бодоорой: ${sysm(e, f)}$", f"Which method is quicker? Use it to solve: ${sysm(e, f)}$", (f"{g[0]}, ${pt(x, y)}$", f"{g[1]}, ${pt(x, y)}$"),
             [((f"{w[0]}, ${pt(y, x)}$", f"{w[1]}, ${pt(y, x)}$"), "swap-xy"), ((f"{g[0]}, ${pt(x+1, y)}$", f"{g[1]}, ${pt(x+1, y)}$"), "arith"), ((f"{g[0]}, ${pt(y, x)}$", f"{g[1]}, ${pt(y, x)}$"), "swap-xy")],
             (("Нэг хувьсагч аль хэдийн илэрхийлэгдсэн тул орлуулна." if k == "s" else "$y$-ийн коэффициентууд эсрэг тул нэмнэ.") + f" Шийд ${pt(x, y)}$.", ("One unknown is already expressed, so substitute." if k == "s" else "The coefficients of $y$ are opposite, so add.") + f" The solution is ${pt(x, y)}$."), ("Тэгшитгэлүүдийн хэлбэрийг хараарай.", "Look at the form of the equations."), [f"Eq({ev(z)[0]}, {ev(z)[1]})" for z in (e, f)])


@H.kind("multi-step", 2, [((2, 1), (3, 5), (4, 1)), ((3, 2), (1, -1), (5, 2)), ((4, -1), (2, 3), (1, 6))])
def _(e, f, s):
    x, y = s
    a, b = e
    # a(x + 1) + b y = c ; f normal
    c, d = a*(x+1) + b*y, f[0]*x + f[1]*y
    e1 = f"{a}(x + 1) {'-' if b < 0 else '+'} {cf(abs(b), 'y')} = {c}"
    return P(f"Хаалтыг нээж, системийг бодоорой: ${sysm(e1, eq(*f, d))}$", f"Remove the brackets and solve: ${sysm(e1, eq(*f, d))}$", f"${pt(x, y)}$", pw(x, y, (f"${pt(x+1, y)}$", "no-brackets", ("Энэ нь $x + 1$-ийн утга.".replace("$x + 1$-ийн", "хаалтан доторх илэрхийллийн"), "That is the value of the bracket."))),
             (f"Эхнийх нь ${eq(a, b, c-a)}$ болно. ${eq(*f, d)}$. Шийд ${pt(x, y)}$.", f"The first becomes ${eq(a, b, c-a)}$. ${eq(*f, d)}$. The solution is ${pt(x, y)}$."), ("Коэффициентыг хаалтын хоёр гишүүнд үржүүлээрэй.", "Multiply both terms in the brackets."), [ck(a, b, c-a, x, y), ck(*f, d, x, y)])


@H.kind("multi-step", 3, [(2, 3, (4, 3)), (3, 2, (6, 4)), (4, 5, (8, 5))])
def _(p, q, s):
    x, y = s
    c = x // p + y // q if y % q == 0 else None
    c = Q(x, p) + Q(y, q)
    d = x - y
    e1 = f"{F('x', p)} + {F('y', q)} = {rat(c)}"
    return P(f"Бутархайгаас салж, системийг бодоорой: ${sysm(e1, eq(1, -1, d))}$", f"Clear the fractions and solve: ${sysm(e1, eq(1, -1, d))}$", f"${pt(x, y)}$", pw(x, y),
             (f"Эхнийг {W(p*q,'ins')} үржүүлнэ: ${eq(q, p, rat(c*p*q))}$. $x = y + {d}$ гэж орлуулбал $y = {y}$, $x = {x}$.", f"Multiply the first by ${p*q}$: ${eq(q, p, rat(c*p*q))}$. With $x = y + {d}$, $y = {y}$ and $x = {x}$."), ("Хуваариудын хамгийн бага ерөнхий хуваагдагчаар үржүүлнэ.", "Multiply by the least common multiple of the denominators."), [f"Eq(Rational({x},{p})+Rational({y},{q}), Rational({c.p},{c.q}))", f"Eq({x}-{y}, {d})"])


@H.kind("figure", 2, [((2, -1), (-1, 5)), ((1, 0), (-2, 6)), ((-1, 4), (1, -2))])
def _(p, q):
    (m, b), (n, c) = p, q
    x = Q(c - b, m - n)
    y = m*x + b
    e, f = f"y = {lin(m, b)}", f"y = {lin(n, c)}"
    return P("Зургийн хоёр шулууны тэгшитгэлийг бичиж систем зохиогоод, шийдийг нь тооцоогоор олоорой.", "Write the equations of the two lines as a system and find its solution by calculation.", f"${e},\\ {f},\\ {pt(x, y)}$",
             [(f"$y = {lin(b, m)},\\ y = {lin(c, n)},\\ {pt(x, y)}$", "slopes", ("Налалт ба огтлолыг сольжээ.", "Slope and intercept are swapped.")), (f"${e},\\ {f},\\ {pt(y, x) if x != y else pt(x, -y)}$", "swap-xy"), (f"$y = {lin(-m, b)},\\ y = {lin(-n, c)},\\ {pt(-x, y)}$", "sign", ("Налалтын тэмдэг буруу.", "The signs of the slopes are wrong.")), (f"${e},\\ {f},\\ {pt(x+1, y)}$", "arith")],
             (f"${lin(m, b)} = {lin(n, c)}$, $x = {x}$, $y = {y}$.",) * 2, ("Шулуун бүрийн налалт ба огтлолыг уншаарай.", "Read the slope and intercept of each line."), [f"Eq({m}*{x}+({b}), {y})", f"Eq({n}*{x}+({c}), {y})"], fig=plane(lines=[p, q]))


@H.kind("multi-step", 3, [(4, 1, 3), (5, 2, 1), (3, 3, 2)])
def _(a, u, v):
    # point (u, v) is where lines y = kx and x + y = u+v meet... find k
    k = Q(v, u)
    s = u + v
    return P(f"$y = kx$ шулуун $x + y = {s}$, ${eq(a, -1, a*u - v)}$ хоёр шулууны огтлолцлын цэгийг дайрна. $k$-г олоорой.", f"The line $y = kx$ passes through the point where $x + y = {s}$ and ${eq(a, -1, a*u - v)}$ meet. Find $k$.", f"${rat(k)}$", [(f"${rat(1/k)}$" if k != 1 else "$-1$", "swap-xy"), (f"${rat(-k) if k != 1 else 2}$", "sign"), (f"${a}$", "slopes", ("Энэ нь өөр шулууны налалт.", "That is the slope of another line.")), (f"${s}$", "stopped")],
             (f"Нэмбэл ${a+1}x = {s + a*u - v}$, $x = {u}$, $y = {v}$. ${v} = k \\cdot {u}$, $k = {rat(k)}$.", f"Adding gives ${a+1}x = {s + a*u - v}$, $x = {u}$, $y = {v}$. ${v} = k \\cdot {u}$, so $k = {rat(k)}$."), ("Эхлээд огтлолцлын цэгийг ол.", "Find the crossing point first."), [f"Eq({u}+{v}, {s})", ck(a, -1, a*u - v, u, v)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Хэд хэдэн алхам шаардана.", "Stretch problems that take several steps."),
         ("Системийг шинэ нөхцөлд ашиглах.", "Use systems in an unfamiliar setting."),
         ("Мэдэхгүй зүйлээ нэрлээд, тэгшитгэл тус бүр юуг илэрхийлэхийг бичнэ.", "Name the unknowns and write what each equation says."))


@X.kind("modelling", 5, [(47,), (36,), (59,)])
def _(n):
    a, b = divmod(n, 10)
    s, r = a + b, 10*b + a - n
    return P(f"Хоёр оронтой тооны цифрүүдийн нийлбэр ${s}$. Цифрүүдийн байрыг солиход тоо {W(r,'ins')} ихсэнэ. Анхны тоог олоорой.", f"The digits of a two-digit number add to ${s}$. Swapping the digits makes the number ${r}$ larger. Find the number.", f"${n}$", [(f"${10*b+a}$", "reversed", ("Энэ нь цифрийг нь сольсны дараах тоо.", "That is the number after the swap.")), (f"${10*(a-1)+b+1}$", "arith"), (f"${10*(a+1)+b-1}$", "arith")],
             (f"Аравтын цифр $x$, нэгжийн цифр $y$. $x + y = {s}$, $(10y + x) - (10x + y) = {r}$, $y - x = {r//9}$. $x = {a}$, $y = {b}$.", f"Let the tens digit be $x$ and the units digit $y$. $x + y = {s}$, $(10y + x) - (10x + y) = {r}$, so $y - x = {r//9}$. $x = {a}$, $y = {b}$."), ("Тоог $10x + y$ гэж бичээрэй.", "Write the number as $10x + y$."), [f"Eq({a}+{b}, {s})", f"Eq(10*{b}+{a}-{n}, {r})"])


@X.kind("multi-step", 5, [((1, 2, 3),), ((2, 5, 1),), ((4, 3, 6),)])
def _(t):
    x, y, z = t
    p, q, r = x + y, y + z, x + z
    e = "\\begin{cases} x + y = %d \\\\ y + z = %d \\\\ x + z = %d \\end{cases}" % (p, q, r)
    return P(f"Гурван тэгшитгэлийг нэг дор нэмж, $x$, $y$, $z$-ийг олоорой: ${e}$", f"Add all three equations and find $x$, $y$ and $z$: ${e}$", f"$x = {x},\\ y = {y},\\ z = {z}$", [(f"$x = {z},\\ y = {y},\\ z = {x}$", "swap-xy", ("$x$ ба $z$-ийн байрыг сольжээ.", "$x$ and $z$ are swapped.")), (f"$x = {p},\\ y = {q},\\ z = {r}$", "wrong-reason", ("Эдгээр нь хос нийлбэрүүд.", "Those are the sums of pairs.")), (f"$x = {x+1},\\ y = {y-1},\\ z = {z+1}$", "arith")],
             (f"$2(x + y + z) = {p+q+r}$, $x + y + z = {x+y+z}$. $z = {x+y+z} - {p} = {z}$, $x = {x+y+z} - {q} = {x}$, $y = {x+y+z} - {r} = {y}$.",) * 2, ("Нэмбэл хувьсагч бүр хоёр удаа гарна.", "Each unknown appears twice in the sum."), [f"Eq({x}+{y}, {p})", f"Eq({y}+{z}, {q})", f"Eq({x}+{z}, {r})"])


@X.kind("modelling", 5, [(24, 2, 3), (60, 3, 5), (48, 3, 4)])
def _(d, t1, t2):
    # downstream d in t1, upstream d in t2
    dn, up = Q(d, t1), Q(d, t2)
    v, w = (dn + up) / 2, (dn - up) / 2
    return P(f"Завь урсгалын дагуу ${d}$ км замыг ${t1}$ цагт, урсгал сөрж мөн тэр замыг ${t2}$ цагт туулав. Завины хурд ба урсгалын хурдыг олоорой.", f"A boat covers ${d}$ km downstream in ${t1}$ hours and the same distance upstream in ${t2}$ hours. Find the speed of the boat in still water and the speed of the current.", (f"${rat(v)}$ ба ${rat(w)}$ км/ц", f"${rat(v)}$ and ${rat(w)}$ km/h"),
             [((f"${rat(dn)}$ ба ${rat(up)}$ км/ц", f"${rat(dn)}$ and ${rat(up)}$ km/h"), "stopped", ("Энэ нь урсгалын дагуу ба сөрсөн хурд.", "Those are the speeds with and against the current.")), ((f"${rat(w)}$ ба ${rat(v)}$ км/ц", f"${rat(w)}$ and ${rat(v)}$ km/h"), "reversed"), ((f"${rat(v)}$ ба ${rat(2*w)}$ км/ц", f"${rat(v)}$ and ${rat(2*w)}$ km/h"), "arith", ("Ялгаврыг хоёрт хуваах үлджээ.", "The difference still has to be halved."))],
             (f"$x + y = {rat(dn)}$, $x - y = {rat(up)}$. $2x = {rat(dn+up)}$, $x = {rat(v)}$, $y = {rat(w)}$.",) * 2, ("Урсгалын дагуу хурдууд нэмэгдэнэ, сөрөхөд хасагдана.", "The speeds add downstream and subtract upstream."), [f"Eq((Rational({v.p},{v.q})+Rational({w.p},{w.q}))*{t1}, {d})", f"Eq((Rational({v.p},{v.q})-Rational({w.p},{w.q}))*{t2}, {d})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
