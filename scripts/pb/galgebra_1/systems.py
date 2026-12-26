# -*- coding: utf-8 -*-
"""Algebra 1 · Systems of equations.

Skill: find the pair that makes two linear equations true at once, from a
graph, by substitution or by elimination; say how many solutions there are and
what that means; turn a story with two unknowns into a system.
What goes wrong: a point on one line taken for the solution, only the left
side multiplied, an expression put back into the equation it came from, 0 = 0
read as the solution (0, 0), "5 less than" written the wrong way round.
Can do it: sees the structure that saves work, works back from the solution to
an unknown coefficient, and models a story with two linked facts.
"""
from bank_kit import WHY, F, P, Part, Q, S, W, big, geo_fig, lin, par, plane, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "systems-of-equations", "alg1-se"
TITLE = ("Тэгшитгэлийн систем", "Systems of Equations")
BLURB = ("Графикаар, орлуулах ба устгах аргаар бодох, шийдийн тоог тогтоох, параметртэй систем, өгүүлбэртэй бодлого.",
         "Solving by graph, substitution and elimination, counting solutions, systems with a parameter, and word problems.")
MASTERY = {
    "skill": ("Хоёр шугаман тэгшитгэлийн системийг графикаар, орлуулах ба устгах аргаар бодож, шийдийн тоог тогтоож, бодит нөхцөлийг системээр илэрхийлнэ.",
              "Solve a system of two linear equations by graph, substitution or elimination, say how many solutions it has, and model a situation with it."),
    "mistakes": [
        ("Нэг тэгшитгэлийг хангах хосыг системийн шийд гэж үзэх.", "Taking a pair that satisfies one equation for the solution of the system."),
        ("Тэгшитгэлийг үржүүлэхдээ баруун талыг орхих.", "Leaving out the right side when multiplying an equation."),
        ("Илэрхийллийг гаргаж авсан тэгшитгэлдээ буцааж орлуулах.", "Substituting an expression back into the equation it came from."),
        ("$0 = 0$ гарахад шийд нь $(0,\\ 0)$ гэж бодох.", "Reading $0 = 0$ as the solution $(0,\\ 0)$."),
        ("«$5$-аар бага» гэснийг эсрэг дарааллаар хасаж бичих.", "Subtracting in the wrong order for “$5$ less than”."),
    ],
    "canDo": ("Системийн бүтцийг ашиглан хялбар замаар бодож, өгсөн шийдээс үл мэдэгдэх коэффициентыг олж, өгүүлбэртэй бодлогоор систем зохионо.",
              "Use the structure of a system to save work, find an unknown coefficient from a given solution, and build a system from a story."),
}
WHY.update({
    "one-equation": ("Энэ хос нэг тэгшитгэлийг хангаж, нөгөөг нь хангахгүй.", "This pair satisfies one equation but not the other."),
    "swap-xy": ("$x$ ба $y$-ийн утгын байрыг сольжээ.", "The values of $x$ and $y$ are swapped."),
    "sign": ("Тэмдгээ дахин шалгаарай.", "Check the signs again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Хариугаа нөхцөлд орлуулж шалгаарай.", "There is a slip in the calculation. Test the answer in the conditions."),
    "stopped": ("Энэ бол завсрын утга. Юуг асуусныг дахин уншаарай.", "That is a value on the way. Read again what is asked."),
    "count": ("Хосуудыг нэг бүрчлэн жагсааж тоолоорой.", "List the pairs one by one and count them."),
    "wrong-story": ("Энэ хариу бодлогын нэг нөхцөлийг хангахгүй.", "This answer does not meet one of the conditions of the story."),
    "right-side": ("Тэгшитгэлийн баруун талыг бас үржүүлнэ.", "The right side of the equation is multiplied too."),
    "flip": ("Тэнцэтгэл бишийн тэмдэг эсрэг байна. Нэг тоо авч шалгаарай.", "The inequality points the wrong way. Test one number."),
    "one-of-two": ("Хоёр хариутай. Нэгийг нь орхижээ.", "There are two answers. One is missing."),
    "claim": ("Хэд хэдэн жишээ зурж шалгаарай.", "Draw a few examples and test the claim."),
    "slopes": ("Хоёр шулууны налалт ба $y$ тэнхлэгийг огтлох цэгийг жишээрэй.", "Compare the slopes of the two lines and where they cross the $y$-axis."),
    "reversed": ("Хоёр хэмжигдэхүүнийг сольжээ.", "The two quantities are swapped."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def cf(k, v):
    k = Q(k)
    return v if k == 1 else "-" + v if k == -1 else rat(k) + v


def ex(*ts):
    """ex((3, 'x'), (-2, 'y')) -> 3x - 2y."""
    out = ""
    for k, v in ts:
        if k == 0:
            continue
        t = cf(abs(Q(k)), v) if v else rat(abs(Q(k)))
        out += (("-" if k < 0 else "") if not out else (" - " if k < 0 else " + ")) + t
    return out or "0"


def eq(a, b, c, x="x", y="y"):
    return f"{ex((a, x), (b, y))} = {rat(c)}"


def two(*es):
    return "\\begin{cases} " + " \\\\ ".join(es) + " \\end{cases}"


def at(a, b, p):
    return a * p[0] + b * p[1]


def ck(a, b, c, x, y):
    return f"Eq({S(a)}*{S(x)} + {S(b)}*{S(y)}, {S(c)})"


def put(a, b, p):
    """The left side ax + by with the pair put in."""
    f = lambda k, v: par(v) if k == 1 else f"{rat(k)} \\cdot {par(v)}"
    return f"{rat(p[0]) if a == 1 else '-' + par(p[0]) if a == -1 else f(a, p[0])} {'-' if b < 0 else '+'} {f(abs(b), p[1])}"


def pp(p):
    return f"${pt(*p)}$"


def pw(p, *extra):
    """Wrong pairs: the named ones first, then the usual slips."""
    x, y = p
    return [*extra, (pp((y, x)), "swap-xy"), (pp((-x, y)), "sign", ("$x$-ийн тэмдэг эсрэг байна.", "The sign of $x$ is the opposite.")),
            (pp((x, -y)), "sign", ("$y$-ийн тэмдэг эсрэг байна.", "The sign of $y$ is the opposite.")), (pp((x + 1, y)), "arith"), (pp((x, y + 1)), "arith")]


def solve(e, f):
    """The solution of a1x + b1y = c1, a2x + b2y = c2."""
    (a, b, c), (p, q, r) = e, f
    d = Q(a * q - b * p)
    assert d
    return Q(c * q - b * r) / d, Q(a * r - c * p) / d


def cross(p, q):
    x = Q(q[1] - p[1]) / Q(p[0] - q[0])
    return x, p[0] * x + p[1]


ALWAYS, SOME, NEVER = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")


def claim(k, why3):
    """Wrong words for an always / sometimes / never question."""
    return [(w, "claim", y) for w, y in zip([w for w in (ALWAYS, SOME, NEVER) if w is not k], why3)] + [
        (("тогтоох боломжгүй", "it cannot be decided"), "claim", ("Боломжтой. Жишээ аваад дүгнэнэ.", "It can. Take examples and decide."))]


THREE = (" Хариуг «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр бичээрэй.", " Answer with one of the words “always”, “sometimes”, “never”.")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Шийд ба график", "Solutions and graphs"),
         ("Системийн шийд бол хоёр тэгшитгэлийг зэрэг хангах $(x,\\ y)$ хос.", "A solution of a system is a pair $(x,\\ y)$ that satisfies both equations."),
         ("Системийн шийдийг график ба хүснэгтээс унших.", "Read the solution of a system from a graph or a table."),
         ("Хоёр шулууны огтлолцох цэгийг олоод хоёр тэгшитгэлд хоёуланд нь шалгана.", "Find the point where the two lines meet and check it in both equations."))


@A.kind("figure", 1, [(((-1, -1), (Q(1, 2), 2), (Q(-1, 2), -2)), "pr"), (((1, -2), (-1, 0), (3, 0)), "qr"), (((-1, 0), (2, 0), (-2, -4)), "pr")])
def _(ls, two_):
    i, j = ["pqr".index(c) for c in two_]
    k = 3 - i - j
    s, o1, o2 = cross(ls[i], ls[j]), cross(ls[i], ls[k]), cross(ls[j], ls[k])
    a, b, c = "pqr"[i], "pqr"[j], "pqr"[k]
    no = lambda u: (f"Энэ цэгт ${u}$ ба ${c}$ шулуун огтлолцоно.", f"That is where lines ${u}$ and ${c}$ meet.")
    return P(f"Зурагт $p$, $q$, $r$ шулууныг өгчээ. ${a}$ ба ${b}$ шулууны тэгшитгэлээс тогтох системийн шийдийг $(x,\\ y)$ хэлбэрээр бичээрэй.", f"The figure shows the lines $p$, $q$ and $r$. Write the solution of the system made of the equations of ${a}$ and ${b}$ in the form $(x,\\ y)$.",
             pp(s), [(pp(o1), "one-equation", no(a)), (pp(o2), "one-equation", no(b)), *pw(s)],
             (f"${a}$ ба ${b}$ шулуун {pp(s)} цэгт огтлолцоно. Энэ цэг хоёр тэгшитгэлийг зэрэг хангана.", f"Lines ${a}$ and ${b}$ meet at {pp(s)}. This point satisfies both equations."),
             (f"${c}$ шулууныг тооцохгүй.", f"Leave line ${c}$ out."), [f"Eq({S(l[0])}*{S(s[0])} + ({l[1]}), {S(s[1])})" for l in (ls[i], ls[j])], fig=plane(lines=[(*l, c_) for l, c_ in zip(ls, "pqr")]))


@A.kind("figure", 1, [((1, 2, 8), (3, -1, 3), [(0, 4), (4, 2), (2, 3), (1, 0)]), ((2, 1, 4), (1, -1, 5), [(3, -2), (1, 2), (2, -3), (0, 4)]), ((1, -3, -7), (4, 1, -2), [(2, 3), (0, -2), (-4, 1), (-1, 2)])])
def _(e, f, ps):
    s = solve(e, f)
    rows = [[pp(p), n(at(*e[:2], p)), n(at(*f[:2], p))] for p in ps]
    first = [p for p in ps if at(*e[:2], p) == e[2] and p != s]
    second = [p for p in ps if at(*f[:2], p) == f[2] and p != s]
    assert s in ps and first and second
    T = table(["$(x,\\ y)$", f"${ex((e[0], 'x'), (e[1], 'y'))}$", f"${ex((f[0], 'x'), (f[1], 'y'))}$"], rows)
    return P(f"Хүснэгтэд хоёр илэрхийллийн утгыг дөрвөн хосын хувьд тооцжээ.{T}${two(eq(*e), eq(*f))}$ системийн шийдийг хүснэгтээс олоорой.", f"The table gives the values of two expressions for four pairs.{T}Use the table to find the solution of ${two(eq(*e), eq(*f))}$.",
             pp(s), [(pp(first[0]), "one-equation", ("Энэ хос зөвхөн эхний тэгшитгэлийг хангана.", "This pair satisfies only the first equation.")), (pp(second[0]), "one-equation", ("Энэ хос зөвхөн хоёр дахь тэгшитгэлийг хангана.", "This pair satisfies only the second equation.")), *pw(s)],
             (f"{pp(s)} хосын мөрөнд ${rat(e[2])}$ ба ${rat(f[2])}$ гэсэн хоёр утга зэрэг гарсан.", f"In the row of {pp(s)} both values, ${rat(e[2])}$ and ${rat(f[2])}$, appear together."),
             ("Хоёр баганын утга хоёулаа таарах мөрийг хайгаарай.", "Look for the row in which both columns fit."), [ck(*e, *s), ck(*f, *s)])


@A.kind("figure", 2, [((-4, -3), (-2, -1), (5, 0), (4, 1)), ((-5, 4), (-3, 2), (3, 5), (2, 3)), ((-5, -3), (-3, -2), (1, 5), (2, 3))])
def _(a, b, c, d):
    L = lambda u, v: (Q(v[1] - u[1], v[0] - u[0]), u[1] - Q(v[1] - u[1], v[0] - u[0]) * u[0])
    p, q = L(a, b), L(c, d)
    s = cross(p, q)
    assert all(v.q == 1 and abs(v) <= 6 for v in s)
    return P("$AB$ ба $CD$ хэрчмийг хоёр тийш нь үргэлжлүүлж шулуун болгов. Эдгээр шулуун ямар цэгт огтлолцох вэ?", "The segments $AB$ and $CD$ are extended in both directions to make lines. At what point do these lines meet?",
             pp(s), pw(s), (f"$AB$ шулуун $y = {lin(*p)}$, $CD$ шулуун $y = {lin(*q)}$. ${lin(*p)} = {lin(*q)}$ тэгшитгэлээс $x = {rat(s[0])}$, $y = {rat(s[1])}$.", f"Line $AB$ is $y = {lin(*p)}$ and line $CD$ is $y = {lin(*q)}$. From ${lin(*p)} = {lin(*q)}$ we get $x = {rat(s[0])}$, $y = {rat(s[1])}$."),
             ("Шулуун бүрийн налалтаар алхаж цэгүүдийг нь үргэлжлүүлээрэй.", "Use the slope of each line to step on to its next points."), [f"Eq({S(l[0])}*{S(s[0])} + {S(l[1])}, {S(s[1])})" for l in (p, q)],
             fig=plane(paths=[[a, b], [c, d]], points=[(*a, "A"), (*b, "B"), (*c, "C"), (*d, "D")]))


@A.kind("figure", 2, [((2, -1), (-1, 5)), ((Q(1, 2), 2), (-1, -1)), ((3, 2), (1, -2))])
def _(p, q):
    s = cross(p, q)
    z = -Q(q[1]) / q[0]
    l, r = lin(*p), lin(*q)
    return P(f"Зурагт $y = {l}$ ба $y = {r}$ шулууныг зуржээ. ${l} = {r}$ тэгшитгэлийн шийдийг зургаас олоорой.", f"The figure shows the lines $y = {l}$ and $y = {r}$. Use it to solve the equation ${l} = {r}$.",
             f"$x = {rat(s[0])}$", [(f"$x = {rat(s[1])}$", "swap-xy", ("Энэ нь огтлолцох цэгийн $y$. Тэгшитгэлд зөвхөн $x$ байгаа.", "That is the $y$ of the crossing point. The equation has only $x$.")),
                                  (f"$x = {rat(z)}$", "one-equation", (f"Энд зөвхөн $y = {r}$ шулуун $x$ тэнхлэгийг огтолно.", f"There only the line $y = {r}$ crosses the $x$-axis.")), (f"$x = {rat(-s[0])}$", "sign"), (f"$x = {rat(s[0]+3)}$", "arith")],
             (f"Хоёр талын утга шулуунууд огтлолцох газар тэнцэнэ. Огтлолцох цэг {pp(s)} тул $x = {rat(s[0])}$.", f"The two sides are equal where the lines meet. They meet at {pp(s)}, so $x = {rat(s[0])}$."),
             ("Хоёр шулууны $y$ ямар $x$-д тэнцэж байна вэ?", "For which $x$ do the two lines have the same $y$?"), [f"Eq({S(p[0])}*{S(s[0])}+({p[1]}), {S(q[0])}*{S(s[0])}+({q[1]}))"], fig=plane(lines=[p, q]))


@A.kind("figure", 2, [((3, -1), (-1, 8)), ((-2, 7), (1, -4)), ((1, 6), (4, 2))])
def _(p, q):
    f = lambda l, x: l[0] * x + l[1]
    s = cross(p, q)
    k = int(s[0])
    assert s[0] != k
    T = table(["$x$", *[n(i) for i in range(5)]], [["$f(x)$", *[n(f(p, i)) for i in range(5)]], ["$g(x)$", *[n(f(q, i)) for i in range(5)]]])
    a = lambda i: f"${i} < x < {i+1}$"
    big_, small = ("их", "larger") if f(p, k) > f(q, k) else ("бага", "smaller"), ("бага", "smaller") if f(p, k) > f(q, k) else ("их", "larger")
    return P(f"$f$ ба $g$ нь шугаман функц.{T}$y = f(x)$, $y = g(x)$ системийн шийдийн $x$ ямар хоёр дараалсан бүхэл тооны хооронд байх вэ? Давхар тэнцэтгэл бишээр бичээрэй.", f"The functions $f$ and $g$ are linear.{T}Between which two consecutive integers is the $x$ of the solution of $y = f(x)$, $y = g(x)$? Write a double inequality.",
             a(k), [(a(i), "arith", (f"$x = {i}$ ба $x = {i+1}$ үед аль функц их болох нь солигдохгүй байна.", f"From $x = {i}$ to $x = {i+1}$ the larger one stays the larger one.")) for i in range(4) if i != k],
             (f"$x = {k}$ үед $f(x)$ нь $g(x)$-ээс {big_[0]}, $x = {k+1}$ үед {small[0]}. Иймд шулуунууд энэ хоёрын хооронд огтлолцоно.", f"At $x = {k}$ the value $f(x)$ is {big_[1]} than $g(x)$, and at $x = {k+1}$ it is {small[1]}. So the lines meet between them."),
             ("Аль функцийн утга их болохыг багана бүрд жишээрэй.", "In each column compare which function has the larger value."), [f"({f(p,k)} - ({f(q,k)}))*({f(p,k+1)} - ({f(q,k+1)})) < 0"])


@A.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    st, k, w3, why, c = [
        (("Хос системийн эхний тэгшитгэлийг хангаж байвал тэр хос системийн шийд болно.", "If a pair satisfies the first equation of a system, it is a solution of the system."), SOME,
         [("$x + y = 5$, $x - y = 1$ системийн эхний тэгшитгэлийг $(1,\\ 4)$ хангана, харин хоёр дахийг хангахгүй.", "For $x + y = 5$, $x - y = 1$ the pair $(1,\\ 4)$ satisfies the first equation but not the second."), ("Системийн шийд өөрөө эхний тэгшитгэлийг бас хангадаг.", "A solution of the system satisfies the first equation too.")],
         ("$(1,\\ 4)$ ба $(3,\\ 2)$ хоёул $x + y = 5$ тэгшитгэлийг хангана. Гэтэл $x + y = 5$, $x - y = 1$ системийн шийд нь зөвхөн $(3,\\ 2)$.", "Both $(1,\\ 4)$ and $(3,\\ 2)$ satisfy $x + y = 5$, but only $(3,\\ 2)$ is a solution of $x + y = 5$, $x - y = 1$."), ["Eq(1+4, 5)", "Ne(1-4, 1)", "Eq(3+2, 5)", "Eq(3-2, 1)"]),
        (("Хос системийн шийд бол тэр хос хоёр тэгшитгэлийг гишүүнчлэн нэмэхэд гарах тэгшитгэлийг бас хангана.", "If a pair is a solution of a system, it also satisfies the equation we get by adding the two equations."), ALWAYS,
         [("Тэнцүү зүйл дээр тэнцүү зүйл нэмбэл үргэлж тэнцүү байна.", "Adding equals to equals always gives equals."), ("Нэг жишээ аваад шалгахад л биелж байгаа нь харагдана.", "One example already shows that it can hold.")],
         ("Хоёр тэнцэтгэл хоёул үнэн бол зүүн талуудын нийлбэр баруун талуудын нийлбэртэй тэнцүү.", "If both equalities are true, the sum of the left sides equals the sum of the right sides."), ["Eq(expand((a+b)+(c-b)), a+c)"]),
        (("Хоёр шугаман тэгшитгэлийн систем яг хоёр шийдтэй байна.", "A system of two linear equations has exactly two solutions."), NEVER,
         [("Нэг шийдтэй систем олон бий.", "Many systems have one solution."), ("Хоёр шулуун хоёр цэгээр давхцвал бүх цэгээрээ давхцана.", "If two lines share two points, they share all of them.")],
         ("Хоёр цэгийг дайрсан шулуун ганц байдаг. Хоёр шийдтэй бол шулуунууд давхцаж, шийд нь төгсгөлгүй олон болно.", "Only one line passes through two points. With two solutions the lines would coincide, and there would be infinitely many."), ["Eq(solve(m*1+b-(n*1+c), b)[0], n+c-m)", "Eq((n+c-m)-c, n-m)"])][i]
    return P(f"Өгүүлбэр хэр үнэн бэ? «{st[0]}»" + THREE[0], f"How often is this statement true? “{st[1]}”" + THREE[1], k, claim(k, w3), why, ("Системийн шийд гэдгийн тодорхойлолтыг санаарай.", "Remember what a solution of a system is."), c)


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Орлуулах арга", "Substitution"),
         ("Нэг хувьсагчийг илэрхийлж, нөгөө тэгшитгэлд хаалттай орлуулна.", "Express one unknown and substitute it, in brackets, into the other equation."),
         ("Хялбар илэрхийллийг олж, орлуулах аргаар бодох.", "Find the easy expression and solve by substitution."),
         ("Коэффициент нь $1$ эсвэл $-1$ байгаа хувьсагчийг илэрхийлнэ.", "Express an unknown whose coefficient is $1$ or $-1$."))


@B.kind("stripped-drill", 1, [((5, 3, 12), (2, -1, 7), "y"), ((3, 4, 5), (1, -5, 8), "x"), ((2, 5, 9), (7, 1, -3), "y")])
def _(e, f, v):
    a, b, c = f
    # v = k*other + m
    k, m, o = (Q(-a, b), Q(c, b), "x") if v == "y" else (Q(-b, a), Q(c, a), "y")
    u = lambda i, j: f"${v} = {lin(i, j, o)}$"
    w = (-k, m), (k, -m), (-k, -m)
    return P(f"${two(eq(*e), eq(*f))}$ системээс нэг хувьсагчийг бутархай гаргахгүйгээр илэрхийлж болно. Тэр хувьсагчийг нөгөөгөөр нь илэрхийлж бичээрэй. Системийг бодох шаардлагагүй.", f"In the system ${two(eq(*e), eq(*f))}$ one unknown can be expressed without fractions. Express it in terms of the other. Do not solve the system.",
             u(k, m), [(u(*x), "sign", ("Гишүүн нөгөө тал руу шилжихэд болон $-1$-д хуваахад тэмдэг өөрчлөгдөнө.", "Signs change when a term moves across and when you divide by $-1$.") if (b if v == "y" else a) == -1 else ("Гишүүн нөгөө тал руу шилжихэд тэмдэг нь өөрчлөгдөнө.", "The sign of a term changes when it moves across.")) for x in w],
             (f"${v}$-ийн коэффициент ${rat(b if v == 'y' else a)}$ тул ${eq(*f)}$ тэгшитгэлээс ${v} = {lin(k, m, o)}$.", f"The coefficient of ${v}$ is ${rat(b if v == 'y' else a)}$, so ${eq(*f)}$ gives ${v} = {lin(k, m, o)}$."),
             ("Ямар хувьсагчийн коэффициент $1$ эсвэл $-1$ байна вэ?", "Which unknown has the coefficient $1$ or $-1$?"), [f"Eq(expand({a}*({'x' if v == 'y' else f'{S(k)}*y+{S(m)}'}) + ({b})*({f'{S(k)}*x+{S(m)}' if v == 'y' else 'y'})), {c})", f"Eq(abs({b if v == 'y' else a}), 1)"])


@B.kind("direct", 1, [((1, 1), 3, 2, "x", (5, 2)), ((1, -1), 5, 2, "y", (4, 1)), ((2, 1), 4, -1, "x", (3, -5))])
def _(g, k, m, v, s):
    c = at(*g, s)
    d = k * c + m * (s[0] if v == "x" else s[1])
    G = ex((g[0], "x"), (g[1], "y"))
    val = s[0] if v == "x" else s[1]
    e2 = f"{k}({G}) {'-' if m < 0 else '+'} {cf(abs(m), v)} = {d}"
    return P(f"Системийг хаалт нээхгүйгээр бодоорой: ${two(f'{G} = {c}', e2)}$", f"Solve the system without removing the brackets: ${two(f'{G} = {c}', e2)}$",
             pp(s), pw(s), (f"Хаалттай илэрхийллийн оронд ${c}$-ийг тавина: ${k} \\cdot {par(c)} {'-' if m < 0 else '+'} {cf(abs(m), v)} = {d}$, ${v} = {val}$. ${G} = {c}$ тэгшитгэлээс шийд нь {pp(s)}.".replace(f"${c}$-ийг", W(abs(c), "acc")), f"Put ${c}$ in place of the bracket: ${k} \\cdot {par(c)} {'-' if m < 0 else '+'} {cf(abs(m), v)} = {d}$, so ${v} = {val}$. Then ${G} = {c}$ gives {pp(s)}."),
             ("Хаалтан доторх илэрхийллийн утга мэдэгдэж байна.", "The value of the bracket is already known."), [ck(*g, c, *s), f"Eq({k}*({c}) + ({m})*({val}), {d})"])


@B.kind("reverse", 2, [((2, -3), 3, 2, 15), ((-1, 4), 5, 3, 10), ((3, 1), 8, -2, 4)])
def _(l, a, q, c):
    m, b = l
    t = a + q * m
    r = f"{lin(t, q*b)} = {c}"
    x = Q(c - q * b, t)
    return P(f"$y = {lin(*l)}$ илэрхийллийг ${eq(1, q, c, 'ax')}$ тэгшитгэлд орлуулж хялбарчлахад ${r}$ гарав. $a$-г олоорой.", f"Substituting $y = {lin(*l)}$ into ${eq(1, q, c, 'ax')}$ and simplifying gave ${r}$. Find $a$.",
             n(a), [(n(t), "stopped", (f"Энэ коэффициентод ${lin(*l)}$ илэрхийллээс гарсан $x$ бас орсон.", f"This coefficient also contains the $x$ that came from ${lin(*l)}$.")), (n(t + q * m), "sign", ("Орлуулгаас гарсан гишүүнийг хасахын оронд нэмжээ.", "The term from the substitution was added instead of taken away.")), (n(t - m), "arith", (f"$y$-ийн өмнөх ${q}$ коэффициентыг мартжээ.", f"The coefficient ${q}$ of $y$ was forgotten.")), (n(a + 1), "arith")],
             (f"$ax {'-' if q < 0 else '+'} {abs(q)}({lin(*l)}) = {c}$ тул $x$-ийн коэффициент $a {sg(q*m)}$. $a {sg(q*m)} = {t}$, $a = {a}$.", f"$ax {'-' if q < 0 else '+'} {abs(q)}({lin(*l)}) = {c}$, so the coefficient of $x$ is $a {sg(q*m)}$. From $a {sg(q*m)} = {t}$ we get $a = {a}$."),
             ("Орлуулсны дараа $x$-тэй хоёр гишүүн гарна.", "After substituting there are two terms with $x$."), [f"Eq(expand({a}*x + ({q})*({m}*x+({b}))), expand({t}*x + ({q*b})))"])


@B.kind("multi-step", 2, [((2, 3), (3, 1), 3), ((5, 2), (1, -2), 3), ((3, 4), (2, 3), 2)])
def _(r, e, k):
    s = (r[0] * k, r[1] * k)
    c = at(*e, s)
    t = at(*e, r)
    j = lambda a, q: f"{q}k" if a == 1 else f"{a} \\cdot {q}k"
    sub = f"{j(e[0], r[0])} {'-' if e[1] < 0 else '+'} {j(abs(e[1]), r[1])}"
    one = ("", "") if t == 1 else (f"${t}k = {c}$, ", f"${t}k = {c}$, ")
    return P(f"$x : y = {r[0]} : {r[1]}$ ба ${eq(*e, c)}$ бол $(x,\\ y)$ хосыг олоорой.", f"$x : y = {r[0]} : {r[1]}$ and ${eq(*e, c)}$. Find the pair $(x,\\ y)$.",
             pp(s), pw(s, (pp(r), "stopped", ("Энэ бол харьцаа. Хоёр тоог ижил тоогоор үржүүлэх үлджээ.", "That is the ratio. Both numbers still have to be multiplied by the same number."))),
             (f"$x = {r[0]}k$, $y = {r[1]}k$ гэвэл ${sub} = {c}$, {one[0]}$k = {k}$. Иймд $x = {s[0]}$, $y = {s[1]}$.", f"Let $x = {r[0]}k$ and $y = {r[1]}k$. Then ${sub} = {c}$, {one[1]}so $k = {k}$. So $x = {s[0]}$, $y = {s[1]}$."),
             (f"$x = {r[0]}k$, $y = {r[1]}k$ гэж тэмдэглээрэй.", f"Write $x = {r[0]}k$ and $y = {r[1]}k$."), [ck(*e, c, *s), f"Eq({s[0]}*{r[1]}, {s[1]}*{r[0]})"])


@B.kind("multi-step", 2, [(("x = 2y", "y = z + 1"), (8, 4, 3), "2(z + 1) + (z + 1) + z", "4z + 3", "z"), (("y = 3x", "z = y - 2"), (2, 6, 4), "x + 3x + (3x - 2)", "7x - 2", "x"), (("x = y + 3", "z = 2x"), (4, 1, 8), "(y + 3) + y + 2(y + 3)", "4y + 9", "y")])
def _(es, s, long, short, v):
    x, y, z = s
    t = x + y + z
    an = lambda a, b, c: f"$x = {a},\\ y = {b},\\ z = {c}$"
    val = dict(zip("xyz", s))[v]
    from sympy import sympify
    J = lambda e: e.replace("2x", "2*x").replace("2y", "2*y").replace("3x", "3*x").replace("4z", "4*z").replace("7x", "7*x").replace("4y", "4*y").replace("2(", "2*(")
    ok = [f"Eq({sympify(J(e.split(' = ')[0])).subs(dict(x=x, y=y, z=z))}, {sympify(J(e.split(' = ')[1])).subs(dict(x=x, y=y, z=z))})" for e in es]
    return P(f"Гурван үл мэдэгдэгчтэй системийг бодоорой: ${two(*es, f'x + y + z = {t}')}$", f"Solve the system with three unknowns: ${two(*es, f'x + y + z = {t}')}$",
             an(*s), [(an(z, y, x), "swap-xy", ("$x$ ба $z$-ийн утгыг сольжээ.", "The values of $x$ and $z$ are swapped.")), (an(x + 1, y, z - 1), "arith"), (an(x, y + 1, z - 1), "arith")],
             (f"Бүгдийг ${v}$-ээр илэрхийлнэ: ${long} = {t}$, ${short} = {t}$, ${v} = {val}$. Иймд {an(*s)}.", f"Write everything in terms of ${v}$: ${long} = {t}$, ${short} = {t}$, ${v} = {val}$. So {an(*s)}."),
             (f"$x$, $y$, $z$ гурвыг зөвхөн ${v}$-ээр илэрхийлээрэй.", f"Write $x$, $y$ and $z$ using only ${v}$."), [*ok, f"Eq({x}+{y}+{z}, {t})", f"Eq(expand({J(long)} - ({J(short)})), 0)"])


@B.kind("reverse", 3, [((1, 7), (3, 3)), ((-1, 2), (2, 11)), ((2, -4), (5, 2))])
def _(p, q):
    a = Q(p[1] - q[1], q[0] - p[0])
    c = a * p[0] + p[1]
    assert a.q == 1
    an = lambda u, v: f"$a = {rat(u)},\\ c = {rat(v)}$"
    E1, E2 = (f"{ex((t[0], 'a'), (t[1], ''))} = c" for t in (p, q))
    return P(f"$ax + y = c$ тэгшитгэлийг {pp(p)} ба {pp(q)} хос хоёулаа хангана. $a$ ба $c$-г олоорой.", f"Both pairs {pp(p)} and {pp(q)} satisfy the equation $ax + y = c$. Find $a$ and $c$.",
             an(a, c), [(an(-a, c), "sign", ("$a$-гийн тэмдэг эсрэг байна.", "The sign of $a$ is the opposite.")), (an(-a, -a * p[0] + p[1]), "sign", ("Энэ нь шулууны налалт. $ax + y = c$ хэлбэрт $a$ эсрэг тэмдэгтэй.", "That is the slope of the line. In the form $ax + y = c$ the number $a$ has the opposite sign.")), (an(c, a), "reversed", ("$a$ ба $c$-гийн утгыг сольжээ.", "The values of $a$ and $c$ are swapped.")), (an(a, c + 1), "arith")],
             (f"Хосуудыг орлуулбал ${E1}$, ${E2}$. Хоёр зүүн талыг тэнцүүлбэл $a = {rat(a)}$, эндээс $c = {rat(c)}$.", f"Putting in the pairs gives ${E1}$ and ${E2}$. Setting the two left sides equal gives $a = {rat(a)}$, and then $c = {rat(c)}$."),
             ("Хос бүрийг орлуулахад $a$, $c$-тэй нэг тэгшитгэл гарна.", "Each pair gives one equation in $a$ and $c$."), [f"Eq({S(a)}*{t[0]} + ({t[1]}), {S(c)})" for t in (p, q)])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Устгах арга", "Elimination"),
         ("Нэг хувьсагчийн коэффициентыг тэнцүүлээд тэгшитгэлүүдийг нэмэх эсвэл хасна.", "Match the coefficients of one unknown, then add or subtract the equations."),
         ("Тэгшитгэлүүдийг үржүүлж, нэмж, хасаж нэг хувьсагчийг устгах.", "Multiply, add and subtract equations to remove one unknown."),
         ("Ижил тэмдэгтэй бол хасна, эсрэг тэмдэгтэй бол нэмнэ.", "Same signs: subtract. Opposite signs: add."))


@C.kind("reverse", 1, [((4, 3, 18), 9, 27), ((5, -2, 4), 8, 16), ((-1, 5, 11), 3, -3)])
def _(e, k, c):
    f = (k - e[0], -e[1], c - e[2])
    return P(f"Системийн хоёр тэгшитгэлийг нэмэхэд ${cf(k, 'x')} = {c}$ гарав. Эхний тэгшитгэл нь ${eq(*e)}$. Хоёр дахь тэгшитгэлийг бичээрэй.", f"Adding the two equations of a system gave ${cf(k, 'x')} = {c}$. The first equation is ${eq(*e)}$. Write the second equation.",
             f"${eq(*f)}$", [(f"${eq(k + e[0], e[1], c + e[2])}$", "arith", ("Нийлбэрээс эхний тэгшитгэлийг хасах ёстой. Энд нэмжээ.", "The first equation has to be taken away from the sum. Here it was added.")), (f"${eq(f[0], e[1], f[2])}$", "sign", ("Ингэвэл нэмэхэд $y$ устахгүй.", "Then $y$ does not disappear when you add.")), (f"${eq(f[0], f[1], c)}$", "right-side", ("Баруун талаас ч эхний тэгшитгэлийн тоог хасна.", "The number of the first equation is taken away on the right side too."))],
             (f"Нийлбэрээс эхнийхийг хасна: $x$-ийн коэффициент ${k} - {par(e[0])} = {f[0]}$, $y$-ийнх ${rat(f[1])}$, баруун тал ${c} - {par(e[2])} = {f[2]}$. Хариу ${eq(*f)}$.", f"Subtract the first from the sum: the coefficient of $x$ is ${k} - {par(e[0])} = {f[0]}$, that of $y$ is ${rat(f[1])}$, and the right side is ${c} - {par(e[2])} = {f[2]}$. The answer is ${eq(*f)}$."),
             ("Нийлбэрт $y$ алга болсон. Хоёр дахь тэгшитгэлд $y$ ямар коэффициенттэй байх вэ?", "The sum has no $y$. What coefficient must $y$ have in the second equation?"), [f"Eq(expand({e[0]}*x+({e[1]})*y+({f[0]})*x+({f[1]})*y), {k}*x)", f"Eq({e[2]}+({f[2]}), {c})"])


@C.kind("stripped-drill", 1, [((6, 5), (4, -3), "x", (2, 1)), ((3, 8), (5, 12), "y", (1, -1)), ((4, 7), (10, 3), "x", (-1, 2))])
def _(e, f, v, s):
    from math import gcd
    i = 0 if v == "x" else 1
    a, b, o, p = e[i], f[i], abs(e[1 - i]), abs(f[1 - i])
    g, h = gcd(a, b), gcd(o, p)
    r = (b // g, a // g)
    w = "x" if v == "y" else "y"
    return P(f"${two(eq(*e, at(*e, s)), eq(*f, at(*f, s)))}$ системээс ${v}$-ийг устгах гэж байна. Эхний тэгшитгэлийг $m$, хоёр дахийг $n$ тоогоор үржүүлээд, нэгээс нь нөгөөг хасна. Боломжтой хамгийн бага натурал $m$, $n$ тоог $(m,\\ n)$ хэлбэрээр бичээрэй.", f"We want to remove ${v}$ from the system ${two(eq(*e, at(*e, s)), eq(*f, at(*f, s)))}$. The first equation is multiplied by $m$, the second by $n$, and then one is subtracted from the other. Write the smallest natural numbers $m$ and $n$ that work as $(m,\\ n)$.",
             pp(r), [(pp((r[1], r[0])), "reversed", (f"Ингэж үржүүлбэл ${v}$-ийн коэффициент ${a*r[1]}$ ба ${b*r[0]}$ болно. Тэнцүү биш.", f"Then the coefficients of ${v}$ become ${a*r[1]}$ and ${b*r[0]}$. They are not equal.")), (pp((b, a)), "arith", ("Энэ хос болно, гэхдээ хамгийн бага нь биш.", "This works, but it is not the smallest pair.")), (pp((p // h, o // h)), "arith", (f"Эдгээр үржүүлэгч ${w}$-ийн коэффициентод тохирно.", f"These multipliers match the coefficients of ${w}$."))],
             (f"${a}$ ба ${b}$ тоонуудын хамгийн бага ерөнхий хуваагдагч ${a*r[0]}$. ${a} \\cdot {r[0]} = {b} \\cdot {r[1]} = {a*r[0]}$.", f"The least common multiple of ${a}$ and ${b}$ is ${a*r[0]}$. ${a} \\cdot {r[0]} = {b} \\cdot {r[1]} = {a*r[0]}$."),
             (f"${v}$-ийн хоёр коэффициентын хамгийн бага ерөнхий хуваагдагчийг олоорой.", f"Find the least common multiple of the two coefficients of ${v}$."), [f"Eq({a}*{r[0]}, {b}*{r[1]})", f"Eq(ilcm({a},{b}), {a*r[0]})"])


@C.kind("direct", 2, [(("3x = 2y + 5", "5y = 2x + 4"), (3, -2, 5), (-2, 5, 4), 2, 3, 1), (("2y = 5 - 3x", "4x = 8 - 3y"), (3, 2, 5), (4, 3, 8), 3, 2, -1), (("4 = 5x + 2y", "3x = y + 9"), (5, 2, 4), (3, -1, 9), 1, 2, 1)])
def _(es, e, f, k, m, sgn):
    s = solve(e, f)
    r = [k * u + sgn * m * v for u, v in zip(e, f)]
    g, h = [k * u for u in e], [m * u for u in f]
    j = 0 if r[1] == 0 else 1
    assert r[1 - j] == 0
    op = ("Нэмбэл", "Adding gives") if sgn > 0 else ("Эхнийхээс хоёр дахийг хасвал", "Subtracting the second from the first gives")
    return P(f"Тэгшитгэлүүдийг $ax + by = c$ хэлбэрт оруулаад системийг устгах аргаар бодоорой: ${two(*es)}$", f"Put the equations in the form $ax + by = c$ and solve the system by elimination: ${two(*es)}$",
             pp(s), pw(s), (f"${eq(*e)}$, ${eq(*f)}$. Коэффициентыг тэнцүүлбэл ${eq(*g)}$, ${eq(*h)}$. {op[0]} ${cf(r[j], 'xy'[j])} = {r[2]}${'' if r[j] == 1 else f", ${'xy'[j]} = {rat(s[j])}$"}. Шийд {pp(s)}.", f"${eq(*e)}$, ${eq(*f)}$. Matching the coefficients gives ${eq(*g)}$, ${eq(*h)}$. {op[1]} ${cf(r[j], 'xy'[j])} = {r[2]}${'' if r[j] == 1 else f", so ${'xy'[j]} = {rat(s[j])}$"}. The solution is {pp(s)}."),
             ("Хувьсагчтай гишүүдийг нэг талд цуглуулаарай.", "Collect the terms with unknowns on one side."), [ck(*e, *s), ck(*f, *s), *[f"Eq({z.replace(' = ', ', ').replace('5x','5*x').replace('3x','3*x').replace('2x','2*x').replace('4x','4*x').replace('2y','2*y').replace('5y','5*y').replace('3y','3*y')}).subs({{x: {s[0]}, y: {s[1]}}})" for z in es]])


@C.kind("figure", 2, [(("aba", "bba", "acb"), 5, 3, 2), (("bab", "aba", "cab"), 7, 2, 6), (("aab", "abb", "bcc"), 4, 6, 9)])
def _(g, a, b, c):
    v = dict(a=a, b=b, c=c)
    t = [sum(v[x] for x in r) for r in g]
    T = table(["$1$", "$2$", "$3$", ("Нийлбэр", "Sum")[0]], [[*[f"${x}$" for x in r], n(s)] for r, s in zip(g, t)])
    q = [(r.count("a"), r.count("b")) for r in g]
    k = g[2].count("c")
    rest = q[2][0] * a + q[2][1] * b
    return P(f"Хүснэгтийн үсэг бүр нэг тоог орлоно. Ижил үсэг ижил тоог илэрхийлнэ. Мөр бүрийн нийлбэр баруун талд нь байна.{T}$c$-г олоорой.", f"Each letter in the table stands for a number, and the same letter is always the same number. The sum of each row is at its right.{T.replace('Нийлбэр', 'Sum')}Find $c$.",
             n(c), [(n(a), "stopped", ("Энэ нь $a$-гийн утга.", "That is the value of $a$.")), (n(b), "stopped", ("Энэ нь $b$-гийн утга.", "That is the value of $b$.")), (n(a + b), "stopped", ("Энэ нь $a + b$ нийлбэр.", "That is the sum $a + b$.")), (n(c + 1), "arith")],
             (f"Эхний хоёр мөр: ${eq(*q[0], t[0], 'a', 'b')}$, ${eq(*q[1], t[1], 'a', 'b')}$. Эндээс $a = {a}$, $b = {b}$. Гурав дахь мөр: ${rest} + {cf(k, 'c')} = {t[2]}$, $c = {c}$.", f"The first two rows give ${eq(*q[0], t[0], 'a', 'b')}$ and ${eq(*q[1], t[1], 'a', 'b')}$, so $a = {a}$, $b = {b}$. The third row is ${rest} + {cf(k, 'c')} = {t[2]}$, and $c = {c}$."),
             ("Эхний хоёр мөрөнд зөвхөн $a$, $b$ байна. Тэр хоёроос эхлээрэй.", "The first two rows contain only $a$ and $b$. Start with them."), [f"Eq({'+'.join(str(v[x]) for x in r)}, {s})" for r, s in zip(g, t)])


@C.kind("direct", 2, [((3, 5), (2, -1), (4, 6)), ((5, -4), (1, 6), (10, 3)), ((4, 3), (12, 7), (-2, 5))])
def _(e, f, s):
    c, d = at(*e, s), at(*f, s)
    D = lambda v: f"{v/10:g}" if v % 10 else str(v // 10)

    def E1(a, b, r):
        k = lambda v: "" if v == 10 else D(abs(v))
        return f"{'-' if a < 0 else ''}{k(a)}x {'-' if b < 0 else '+'} {k(b)}y = {D(r)}"
    return P(f"Системийг бодоорой: ${two(E1(*e, c), E1(*f, d))}$", f"Solve the system: ${two(E1(*e, c), E1(*f, d))}$",
             pp(s), pw(s, (pp((Q(s[0], 10), Q(s[1], 10))), "right-side", ("Тэгшитгэлийн зөвхөн зүүн талыг $10$-аар үржүүлжээ.", "Only the left side of the equations was multiplied by $10$."))),
             (f"Хоёр тэгшитгэлийг $10$-аар үржүүлбэл ${eq(*e, c)}$, ${eq(*f, d)}$. Эндээс $x = {s[0]}$, $y = {s[1]}$.", f"Multiplying both equations by $10$ gives ${eq(*e, c)}$ and ${eq(*f, d)}$. From these $x = {s[0]}$, $y = {s[1]}$."),
             ("Эхлээд бүх аравтын бутархайг бүхэл тоо болгоорой.", "First turn all the decimals into whole numbers."), [ck(Q(e[0], 10), Q(e[1], 10), Q(c, 10), *s), ck(Q(f[0], 10), Q(f[1], 10), Q(d, 10), *s)])


@C.kind("compare", 3, [((3, 2), (2, -5), (4, 1)), ((4, 3), (1, -2), (2, 3)), ((5, -2), (3, 5), (-1, 2))])
def _(e, f, s):
    c, d = at(*e, s), at(*f, s)
    D = abs(e[0] * f[1] - e[1] * f[0])
    x, y = s
    assert e[1] * f[1] < 0
    k, m = abs(f[1]), abs(e[1])
    side = lambda u, v: ex((u, ""), (v, ""))
    return P(f"${two(eq(*e, c), eq(*f, d))}$ системээс Нямаа $x$-ийг устгаад ${D}y = {D*y}$ тэгшитгэл гаргав. Дорж $y$-ийг устгаад ${D}x = n$ тэгшитгэл гаргав. $n$-ийг олоорой.", f"From the system ${two(eq(*e, c), eq(*f, d))}$ Nyamaa removed $x$ and got ${D}y = {D*y}$. Dorj removed $y$ and got ${D}x = n$. Find $n$.",
             n(D * x), [(n(D * y), "swap-xy", ("Энэ тоо Нямаагийн тэгшитгэлийнх.", "That number belongs to Nyamaa's equation.")), (n(x), "stopped", (f"Энэ нь $x$. $n$ нь ${D}x$-ийн утга.", f"That is $x$, and $n$ is the value of ${D}x$.")), (n(k * c - m * d), "sign", ("$y$-ийн коэффициентууд эсрэг тэмдэгтэй тул хасах биш, нэмнэ.", "The coefficients of $y$ have opposite signs, so add instead of subtracting.")), (n(D * x + 1), "arith")],
             (f"$y$-ийг устгахдаа эхний тэгшитгэлийг {W(k, 'ins')}, хоёр дахийг {W(m, 'ins')} үржүүлж нэмнэ: $n = {side(k*c, m*d)} = {D*x}$. Шалгавал Нямаагийнхаас $y = {y}$, тэгэхээр $x = {x}$.", f"To remove $y$, multiply the first equation by ${k}$ and the second by ${m}$ and add: $n = {side(k*c, m*d)} = {D*x}$. As a check, Nyamaa's equation gives $y = {y}$, and then $x = {x}$."),
             ("Хоёр арга нэг ижил шийд өгнө.", "Both ways lead to the same solution."), [ck(*e, c, *s), ck(*f, d, *s), f"Eq({k}*({c})+{m}*({d}), {D*x})", f"Eq({k}*({e[0]})+{m}*({f[0]}), {D})"])


# ---------------------------------------------------------------- D
D_ = Part("D", 2, ("Шийдийн тоо", "The number of solutions"),
          ("Нэг шийдтэй, шийдгүй, төгсгөлгүй олон шийдтэй тохиолдлыг ялгана.", "Tell apart one solution, no solution and infinitely many solutions."),
          ("Систем хэдэн шийдтэй болохыг тогтоож, нөхцөлийг нь бичих.", "Decide how many solutions a system has and find the condition for it."),
          ("Хувьсагчид устаад үнэн тэнцэтгэл үлдвэл төгсгөлгүй олон шийдтэй, худал тэнцэтгэл үлдвэл шийдгүй.", "If the unknowns cancel, a true equality means infinitely many solutions and a false one means none."))


@D_.kind("stripped-drill", 1, [("a - 4", 4, 10), ("2a + 6", -3, 5), ("5 - a", 5, -8)])
def _(t, r, c):
    J = t.replace("2a", "2*a")
    from sympy import sympify
    z = sympify(J).subs("a", 0)
    return P(f"$a$ параметртэй системд орлуулах арга хэрэглэхэд $({t})x = {c}$ тэгшитгэл гарчээ. Систем шийдгүй байх $a$-г олоорой.", f"Substitution in a system with a parameter $a$ gave the equation $({t})x = {c}$. Find the $a$ for which the system has no solution.",
             n(r), [(n(-r), "sign", (f"$a = {-r}$ үед ${t}$ тэг болохгүй.", f"For $a = {-r}$ the expression ${t}$ is not zero.")), (n(0), "arith", (f"$a = 0$ үед ${z}x = {c}$ болж, нэг шийд гарна.", f"For $a = 0$ we get ${z}x = {c}$, which has one solution.")), (n(r + 1), "arith", (f"$a = {r+1}$ үед $x$-ийн коэффициент тэг биш тул нэг шийд гарна.", f"For $a = {r+1}$ the coefficient of $x$ is not zero, so there is one solution."))],
             (f"${t} = 0$ бол $0 \\cdot x = {c}$ болно. Ийм $x$ байхгүй. Эндээс $a = {r}$.", f"If ${t} = 0$, the equation becomes $0 \\cdot x = {c}$, and no $x$ fits. So $a = {r}$."),
             (f"$0 \\cdot x = {c}$ тэгшитгэл шийдтэй юү?", f"Does the equation $0 \\cdot x = {c}$ have a solution?"), [f"Eq(({J}).subs(a, {r}), 0)", f"Ne({c}, 0)"])


@D_.kind("reverse", 2, [((2, -3, 4), Q(3)), ((1, 4, -3), Q(-2)), ((4, 6, 10), Q(3, 2))])
def _(e, k):
    f = (k * e[0], k * e[1])
    c = k * e[2]
    w = e[2] + f[0] - e[0]
    return P(f"${two(eq(*e), f'{ex((f[0], chr(120)), (f[1], chr(121)))} = c')}$ систем $c$-гийн ганцхан утганд шийдтэй. Тэр утгыг олоорой.", f"The system ${two(eq(*e), f'{ex((f[0], chr(120)), (f[1], chr(121)))} = c')}$ has solutions for only one value of $c$. Find it.",
             n(c), [(n(e[2]), "right-side", ("Зүүн тал үржигдсэн бол баруун тал ч мөн адил үржигдэнэ.", "The left side was multiplied, so the right side must be multiplied in the same way.")), (n(-c), "sign"), (n(w), "arith", ("Коэффициентуудын ялгаврыг нэмжээ. Зүүн тал үржигдсэн, нэмэгдээгүй.", "The difference of the coefficients was added. The left side was multiplied, not added to.")), (n(0), "arith", (f"$c = 0$ үед хоёр шулуун параллель болж, шийдгүй.", "For $c = 0$ the lines are parallel and there is no solution."))],
             (f"Хоёр дахь тэгшитгэлийн зүүн тал нь эхнийхийг ${rat(k)}$ тоогоор үржүүлсэнтэй тэнцүү. Иймд $c = {rat(k)} \\cdot {par(e[2])} = {rat(c)}$ үед шулуунууд давхцаж, бусад үед параллель байна.", f"The left side of the second equation is ${rat(k)}$ times the first. So for $c = {rat(k)} \\cdot {par(e[2])} = {rat(c)}$ the lines coincide, and otherwise they are parallel."),
             ("Эхний тэгшитгэлийг ямар тоогоор үржүүлбэл хоёр дахийн зүүн тал гарах вэ?", "By what number must the first equation be multiplied to give the left side of the second?"), [f"Eq({S(k)}*{e[0]}, {S(f[0])})", f"Eq({S(k)}*({e[1]}), {S(f[1])})", f"Eq({S(k)}*({e[2]}), {S(c)})"])


@D_.kind("figure", 3, [((2, 3, 6), 1, 2), ((2, -1, 4), 3, 1), ((-1, 1, 3), 2, -5)])
def _(l, k, m):
    # the line; first equation k times it with a hidden, second m times it with b hidden
    p, q = [k * v for v in l], [m * v for v in l]
    X_, Y_ = Q(l[2], l[0]), Q(l[2], l[1])
    a, b = p[0], q[1]
    an = lambda u, v: f"$a = {rat(u)},\\ b = {rat(v)}$"
    e1 = f"ax {'-' if p[1] < 0 else '+'} {cf(abs(p[1]), 'y')} = {p[2]}"
    e2 = f"{cf(q[0], 'x')} + by = {q[2]}"
    return P(f"${two(e1, e2)}$ систем төгсгөлгүй олон шийдтэй. Зурагт түүний бүх шийдийг дүрсэлжээ. $a$ ба $b$-г олоорой.", f"The system ${two(e1, e2)}$ has infinitely many solutions. The figure shows all of them. Find $a$ and $b$.",
             an(a, b), [(an(b, a), "reversed", ("$a$ ба $b$-гийн утгыг сольжээ.", "The values of $a$ and $b$ are swapped.")), (an(-a, b), "sign", ("$a$-гийн тэмдэг эсрэг байна.", "The sign of $a$ is the opposite.")), (an(a, -b), "sign", ("$b$-гийн тэмдэг эсрэг байна.", "The sign of $b$ is the opposite.")), (an(X_, Y_), "stopped", ("Эдгээр нь шулуун тэнхлэгүүдийг огтлох цэгийн координат.", "Those are the coordinates where the line crosses the axes."))],
             (f"Шулуун {pp((X_, 0))} ба {pp((0, Y_))} цэгийг дайрна. ${pt(X_, 0)}$ цэгийг эхний тэгшитгэлд орлуулбал $a \\cdot {par(X_)} = {p[2]}$, $a = {a}$. ${pt(0, Y_)}$ цэгийг хоёр дахь тэгшитгэлд орлуулбал $b \\cdot {par(Y_)} = {q[2]}$, $b = {b}$.", f"The line passes through {pp((X_, 0))} and {pp((0, Y_))}. Putting ${pt(X_, 0)}$ into the first equation gives $a \\cdot {par(X_)} = {p[2]}$, so $a = {a}$. Putting ${pt(0, Y_)}$ into the second gives $b \\cdot {par(Y_)} = {q[2]}$, so $b = {b}$."),
             ("Шулуун тэнхлэгүүдийг ямар цэгт огтолж байна вэ? Тэр цэгүүдийг орлуулаарай.", "Where does the line cross the axes? Substitute those points."), [ck(*p, X_, 0), ck(*p, 0, Y_), ck(*q, X_, 0), ck(*q, 0, Y_)], fig=plane(lines=[(-Q(l[0], l[1]), Y_)]))


@D_.kind("open", 2, [((1, 2, 10), 3), ((3, 1, 17), 2), ((4, 3, 31), 2)])
def _(e, k):
    a, b, c = e
    L = [(x, (c - a * x) // b) for x in range(1, c) if (c - a * x) > 0 and (c - a * x) % b == 0]
    N = len(L)
    return P(f"$x$, $y$ нь натурал тоо. ${two(eq(*e), eq(k*a, k*b, k*c))}$ систем ийм хэдэн шийдтэй вэ?", f"$x$ and $y$ are natural numbers. How many such solutions does the system ${two(eq(*e), eq(k*a, k*b, k*c))}$ have?",
             n(N), [(("төгсгөлгүй олон", "infinitely many"), "count", ("Шулуун дээр төгсгөлгүй олон цэг бий, гэхдээ $x$, $y$ натурал тоо байх ёстой.", "The line has infinitely many points, but $x$ and $y$ must be natural numbers.")), (n(1), "count", ("Хоёр тэгшитгэл нэг шулууныг илэрхийлнэ. Нэгээс олон натурал хос бий.", "Both equations give the same line. There is more than one natural pair.")), (n(0), "count", (f"Хоёр дахь тэгшитгэл эхнийхийг {W(k, 'ins')} үржүүлсэн тул зөрчилгүй.", f"The second equation is ${k}$ times the first, so there is no contradiction.")), (n(N + 1), "count")],
             (f"Хоёр дахь тэгшитгэл эхнийхийг {W(k, 'ins')} үржүүлсэн тул нэг тэгшитгэл үлдэнэ. Натурал шийд: ${',\\ '.join(pt(*p) for p in L)}$. Нийт ${N}$.", f"The second equation is ${k}$ times the first, so only one equation is left. Its natural solutions are ${',\\ '.join(pt(*p) for p in L)}$. That is ${N}$."),
             ("Хоёр тэгшитгэл хоорондоо ямар холбоотой вэ? Дараа нь утгуудыг ээлжлэн шалгаарай.", "How are the two equations related? Then try the values in turn."), [f"Eq({N}, {'+'.join('1' for _ in L)})", *[f"Eq({a}*{p[0]}+{b}*{p[1]}, {c})" for p in L]])


@D_.kind("figure", 2, [((2, -3), (4, -2, 6), (1, 2, 4), "inf"), ((-3, 1), (3, 1, 5), (-1, 1, 2), 0), ((Q(1, 2), 1), (1, 2, 6), (2, 4, 8), 1)])
def _(l, e, xs, k):
    m, b = Q(-e[0], e[1]), Q(e[2], e[1])
    assert (k == "inf") == (m == l[0] and b == l[1]) and (k == 1) == (m != l[0])
    T = table(["$x$", *map(n, xs)], [["$y$", *[n(l[0] * x + l[1]) for x in xs]]])
    opt = {0: "$0$", 1: "$1$", "inf": ("төгсгөлгүй олон", "infinitely many")}
    end = {0: ("Налалт ижил, $y$ тэнхлэгийг огтлох цэг өөр тул шулуунууд параллель.", "The slopes are equal and the $y$-axis is crossed at different points, so the lines are parallel."), 1: ("Налалт өөр тул шулуунууд нэг цэгт огтлолцоно.", "The slopes differ, so the lines meet at one point."), "inf": ("Хоёр тэгшитгэл нэг шулууныг илэрхийлнэ.", "So both equations give one line.")}[k]
    return P(f"Системийн нэг тэгшитгэлийн шулуун хүснэгтийн цэгүүдийг дайрна.{T}Нөгөө тэгшитгэл нь ${eq(*e)}$. Систем хэдэн шийдтэй вэ? Хариуг $0$, $1$ эсвэл «төгсгөлгүй олон» гэж бичээрэй.", f"The line of one equation of a system passes through the points in the table.{T}The other equation is ${eq(*e)}$. How many solutions does the system have? Write $0$, $1$ or “infinitely many”.",
             opt[k], [(opt[j], "slopes") for j in opt if j != k] + [("$2$", "slopes", ("Хоёр шулуун яг хоёр цэгт огтлолцож болохгүй.", "Two lines cannot meet at exactly two points."))],
             (f"Хүснэгтийн шулуун $y = {lin(*l)}$, нөгөө нь $y = {lin(m, b)}$. {end[0]}", f"The line of the table is $y = {lin(*l)}$ and the other is $y = {lin(m, b)}$. {end[1]}"),
             ("Хүснэгтээс налалтыг олоод, хоёр тэгшитгэлийг $y = mx + b$ хэлбэрт оруулаарай.", "Find the slope from the table and write both equations as $y = mx + b$."), [f"Eq({S(e[0])}+({e[1]})*({S(m)}), 0)", f"{'Eq' if k != 1 else 'Ne'}({S(m)}, {S(l[0])})", f"{'Eq' if k == 'inf' else 'Ne'}({S(b)}, {S(l[1])})"])


@D_.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    st, k, w3, why, c = [
        (("Хоёр шулууны налалт хоёулаа эерэг бол тэдгээрийн систем яг нэг шийдтэй.", "If two lines both have a positive slope, their system has exactly one solution."), SOME,
         [("$y = 2x$ ба $y = 2x + 1$ шулуун огтлолцохгүй.", "The lines $y = 2x$ and $y = 2x + 1$ do not meet."), ("$y = 2x$ ба $y = 3x$ шулуун нэг цэгт огтлолцоно.", "The lines $y = 2x$ and $y = 3x$ meet at one point.")],
         ("$y = 2x$, $y = 3x$ систем нэг шийдтэй, харин $y = 2x$, $y = 2x + 1$ систем шийдгүй. Налалтын тэмдэг биш, налалтууд өөр байх нь чухал.", "The system $y = 2x$, $y = 3x$ has one solution, but $y = 2x$, $y = 2x + 1$ has none. What matters is that the slopes differ, not their sign."), ["Ne(2, 3)", "Ne(0, 1)"]),
        (("Налалт нь өөр хоёр шулуун $y$ тэнхлэгийг нэг цэгт огтолдог бол системийн шийдийн $x$ нь $0$ байна.", "If two lines with different slopes cross the $y$-axis at the same point, the $x$ of the solution of their system is $0$."), ALWAYS,
         [("Налалт өөр тул өөр огтлолцох цэг байхгүй.", "The slopes differ, so there is no other common point."), ("$y = 2x + 1$, $y = 3x + 1$ системийн шийдийг бодоод үзээрэй.", "Solve the system $y = 2x + 1$, $y = 3x + 1$ and see.")],
         ("$mx + b = kx + b$ тэгшитгэлээс $(m - k)x = 0$. $m \\ne k$ тул $x = 0$.", "From $mx + b = kx + b$ we get $(m - k)x = 0$. Since $m \\ne k$, $x = 0$."), ["Eq(expand((m*x+b)-(k*x+b) - (m-k)*x), 0)"]),
        (("Налалт нь өөр хоёр шулууны систем шийдгүй байна.", "A system of two lines with different slopes has no solution."), NEVER,
         [("$y = x$, $y = 2x$ системийг бодоод үзээрэй.", "Solve the system $y = x$, $y = 2x$ and see."), ("Налалт өөр бол $(m - k)x = c - b$ тэгшитгэл үргэлж шийдтэй.", "When the slopes differ, the equation $(m - k)x = c - b$ always has a solution.")],
         ("$mx + b = kx + c$ тэгшитгэлээс $(m - k)x = c - b$. $m \\ne k$ тул $x$ үргэлж олдоно.", "From $mx + b = kx + c$ we get $(m - k)x = c - b$. Since $m \\ne k$, there is always an $x$."), ["Eq(simplify(m*(c-b)/(m-k)+b - (k*(c-b)/(m-k)+c)), 0)"])][i]
    return P(f"Өгүүлбэр хэр үнэн бэ? «{st[0]}»" + THREE[0], f"How often is this statement true? “{st[1]}”" + THREE[1], k, claim(k, w3), why, ("Хоёр шулууныг $y = kx + b$, $y = px + c$ гэж бичээд жишээрэй.", "Write the lines as $y = mx + b$, $y = kx + c$ and compare."), c)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("График дээрх систем", "Systems on the graph"),
         ("Шулуунуудын байршлыг тэгшитгэлтэй нь холбож бодно.", "Link the position of the lines to their equations."),
         ("Графикийн мэдээллээс тэгшитгэл бичиж, системээр хариулах.", "Turn what the graph shows into equations and answer with a system."),
         ("Хоёр шулууны $y$ тэнцүү байх $x$-ийг олно.", "Find the $x$ at which the two lines have the same $y$."))


@E.kind("figure", 1, [((1, -2), (-2, 4)), ((-1, 1), (Q(1, 2), 4)), ((-2, 5), (1, -4))])
def _(p, q):
    s = cross(p, q)
    g = p[0] > q[0]
    t, o = (">", "<") if g else ("<", ">")
    x, y = map(rat, s)
    return P("Ямар $x$-д $p$ шулуун $q$ шулуунаас дээр байрлах вэ? Бүх утгыг тэнцэтгэл бишээр бичээрэй.", "For which $x$ is line $p$ above line $q$? Write all the values as an inequality.",
             f"$x {t} {x}$", [(f"$x {o} {x}$", "flip", ("Энэ хэсэгт $q$ шулуун дээр байна.", "In that part line $q$ is above.")), (f"$x {t} {y}$", "swap-xy", ("Энэ тоо огтлолцох цэгийн $y$. Асуулт $x$-ийн тухай.", "That number is the $y$ of the crossing point. The question is about $x$.")), (f"$x {'\\ge' if g else '\\le'} {x}$", "arith", ("Огтлолцох цэгт хоёр шулуун ижил өндөрт байна.", "At the crossing point the two lines are at the same height."))],
             (f"Шулуунууд {pp(s)} цэгт огтлолцоно. Энэ цэгийн {'баруун' if g else 'зүүн'} талд $p$ дээр байна.", f"The lines meet at {pp(s)}. To the {'right' if g else 'left'} of that point $p$ is above."),
             ("Огтлолцох цэгийн баруун ба зүүн талыг тусад нь хараарай.", "Look at the parts to the right and to the left of the crossing point."), [f"Eq({S(p[0])}*{S(s[0])}+({p[1]}), {S(q[0])}*{S(s[0])}+({q[1]}))", f"{S(p[0])} {t} {S(q[0])}"], fig=plane(lines=[(*p, "p"), (*q, "q")]))


@E.kind("figure", 2, [((1, -3), (-2, 24), (1, 2, 3)), ((-2, 1), (-1, 8), (0, 2, 4)), ((Q(1, 2), 2), (3, -28), (2, 4, 6))])
def _(p, q, xs):
    s = cross(p, q)
    f = lambda x: q[0] * x + q[1]
    assert abs(s[0]) > 6 and s[0] not in xs
    T = table(["$x$", *map(n, xs)], [["$y$", *[n(f(x)) for x in xs]]])
    return P(f"Системийн нэг шулууныг зурагт, нөгөө шулууны цэгүүдийг хүснэгтэд өгчээ.{T}Шийд нь зурагт багтахгүй. Системийн шийдийг олоорой.", f"One line of a system is shown in the figure, and points of the other line are in the table.{T}The solution is outside the figure. Find the solution of the system.",
             pp(s), pw(s, (pp((xs[2], f(xs[2]))), "one-equation", ("Энэ цэг зөвхөн хүснэгтийн шулуун дээр оршино.", "This point lies only on the line of the table."))),
             (f"Зургийн шулуун $y = {lin(*p)}$, хүснэгтийнх $y = {lin(*q)}$. ${lin(*p)} = {lin(*q)}$ тэгшитгэлээс $x = {rat(s[0])}$, $y = {rat(s[1])}$.", f"The line in the figure is $y = {lin(*p)}$ and that of the table is $y = {lin(*q)}$. From ${lin(*p)} = {lin(*q)}$ we get $x = {rat(s[0])}$, $y = {rat(s[1])}$."),
             ("Шулуун бүрийн тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "Write the equation of each line as $y = mx + b$."), [f"Eq({S(p[0])}*{S(s[0])}+({p[1]}), {S(s[1])})", f"Eq({q[0]}*{S(s[0])}+({q[1]}), {S(s[1])})"], fig=plane(lines=[p]))


@E.kind("reverse", 2, [(2, (1, 3, 12), "y"), (3, (2, -5, 8), "x"), (-2, (3, 4, -9), "x")])
def _(m, e, ax):
    X_, Y_ = Q(e[2], e[0]), Q(e[2], e[1])
    b = Y_ if ax == "y" else -m * X_
    o = Y_ if ax == "x" else -m * X_
    s = (X_, 0) if ax == "x" else (0, Y_)
    oth = "y" if ax == "x" else "x"
    return P(f"$y = {cf(m, 'x')} + b$ ба ${eq(*e)}$ шулуун ${ax}$ тэнхлэг дээр огтлолцоно. $b$-г олоорой.", f"The lines $y = {cf(m, 'x')} + b$ and ${eq(*e)}$ meet on the ${ax}$-axis. Find $b$.",
             n(b), [(n(o), "swap-xy", (f"Ийм $b$-д шулуунууд ${oth}$ тэнхлэг дээр огтлолцоно.", f"With this $b$ the lines meet on the ${oth}$-axis.")), (n(-b), "sign"), (n(e[2]), "stopped", ("Энэ тоо хоёр дахь тэгшитгэлийн баруун тал.", "That number is the right side of the second equation.")), (n(X_ if ax == "x" else X_), "stopped", ("Энэ нь хоёр дахь шулуун $x$ тэнхлэгийг огтлох газар.", "That is where the second line crosses the $x$-axis.")), (n(b + 1), "arith")],
             (f"${ax}$ тэнхлэг дээр ${oth} = 0$. ${eq(*e)}$ тэгшитгэлээс огтлолцох цэг нь {pp(s)}. $y = {cf(m, 'x')} + b$-д орлуулбал $b = {rat(b)}$.".replace("+ b$-д", "+ b$ тэгшитгэлд"), f"On the ${ax}$-axis ${oth} = 0$. From ${eq(*e)}$ the crossing point is {pp(s)}. Putting it into $y = {cf(m, 'x')} + b$ gives $b = {rat(b)}$."),
             (f"${ax}$ тэнхлэгийн цэгийн аль координат тэг вэ?", f"Which coordinate is zero on the ${ax}$-axis?"), [ck(*e, *s), f"Eq({m}*{S(s[0])}+{S(b)}, {S(s[1])})"])


@E.kind("reverse", 3, [((3, -1), (1, 5), 8), ((-1, 4), (1, -2), 4), ((4, 3), (1, -3), 9)])
def _(p, q, d):
    m, b = p[0] - q[0], p[1] - q[1]
    r = sorted([Q(d - b, m), Q(-d - b, m)])
    s = cross(p, q)
    an = lambda *v: "$" + ",\\ ".join(f"x = {rat(t)}" for t in v) + "$"
    dist = lin(m, b)
    return P(f"$y = {lin(*p)}$ ба $y = {lin(*q)}$ шулууныг босоо шулуунаар огтлоход үүсэх хоёр цэгийн хоорондох зай ${d}$ байв. Босоо шулуун дээрх $x$-ийн боломжит бүх утгыг олоорой.", f"A vertical line cuts $y = {lin(*p)}$ and $y = {lin(*q)}$ at two points that are ${d}$ units apart. Find all possible values of $x$ for the vertical line.",
             an(*r), [(an(r[1]), "one-of-two", ("Нөгөө талд бас нэг ийм шулуун бий.", "There is one more such line on the other side.")), (an(r[0]), "one-of-two", ("Нөгөө талд бас нэг ийм шулуун бий.", "There is one more such line on the other side.")), (an(s[0]), "stopped", ("Энд хоёр шулуун огтлолцож, зай тэг болно.", "There the two lines meet and the distance is zero.")), (an(-r[1], -r[0]), "sign")],
             (f"Зай нь $|({lin(*p)}) - ({lin(*q)})| = |{dist}|$. ${dist} = {d}$ эсвэл ${dist} = {-d}$. Эндээс $x = {rat(r[0])}$ ба $x = {rat(r[1])}$.", f"The distance is $|({lin(*p)}) - ({lin(*q)})| = |{dist}|$. So ${dist} = {d}$ or ${dist} = {-d}$, which gives $x = {rat(r[0])}$ and $x = {rat(r[1])}$."),
             ("Нэг $x$-д хоёр шулууны $y$-ийн ялгавар хэд байх вэ? Аль шулуун нь дээгүүр байхыг хоёр янзаар авч үзээрэй.", "What is the difference of the two $y$-values at one $x$? Think of either line being on top."), [f"Eq(Abs({m}*{S(t)}+({b})), {d})" for t in r])


@E.kind("figure", 3, [((5, -4), (4, 0), (-1, 2), (1, -3)), ((3, -4), (5, -1), (-1, 4), (2, -4)), ((-4, 0), (0, -2), (5, 5), (-3, -3))])
def _(a, b, c, d):
    if a == (-4, 0):  # the corners in order around the shape
        a, b, c, d = (-4, 0), (5, 5), (0, -2), (-3, -3)
    L = lambda u, v: (Q(v[1] - u[1], v[0] - u[0]), u[1] - Q(v[1] - u[1], v[0] - u[0]) * u[0])
    p, q = L(a, c), L(b, d)
    s = cross(p, q)
    assert min(a[0], c[0]) < s[0] < max(a[0], c[0]) and min(b[0], d[0]) < s[0] < max(b[0], d[0]) and s[0].q > 1
    P_ = [(a, "A"), (b, "B"), (c, "C"), (d, "D")]
    return P("$ABCD$ дөрвөн өнцөгтийн $AC$ ба $BD$ диагоналийн огтлолцох цэгийг тооцоолж олоорой. Координатыг бутархайгаар бичээрэй.", "Calculate the point where the diagonals $AC$ and $BD$ of the quadrilateral $ABCD$ meet. Write the coordinates as fractions.",
             pp(s), pw(s, (pp((Q(a[0] + c[0], 2), Q(a[1] + c[1], 2))), "one-equation", ("Энэ нь $AC$ хэрчмийн дундаж цэг.", "That is the midpoint of $AC$."))),
             (f"$AC$: $y = {lin(*p)}$. $BD$: $y = {lin(*q)}$. ${lin(*p)} = {lin(*q)}$ тэгшитгэлээс $x = {rat(s[0])}$, $y = {rat(s[1])}$.", f"$AC$: $y = {lin(*p)}$. $BD$: $y = {lin(*q)}$. From ${lin(*p)} = {lin(*q)}$ we get $x = {rat(s[0])}$, $y = {rat(s[1])}$."),
             ("Диагональ бүрийн шулууны тэгшитгэлийг хоёр оройгоор нь бичээрэй.", "Write the equation of each diagonal from its two end points."), [f"Eq({S(l[0])}*{S(s[0])}+{S(l[1])}, {S(s[1])})" for l in (p, q)],
             fig=plane(paths=[[a, b, c, d, a], [a, c], [b, d]], points=[(*v, l) for v, l in P_]))


@E.kind("figure", 3, [(12, 3, 2, 2), (14, 4, 1, 2), (16, 2, 3, 2)])
def _(d, u, v, ys):
    # Saraa leaves home at 0 and arrives after u hours, Bat comes the other way in v hours
    t = 1 / (Q(1, u) + Q(1, v))
    y = Q(d, u) * t
    fig = tuple(plane(x=(0, max(u, v) + 1), y=(0, d + ys), data=True, xStep=1, yStep=ys, xLabel=("Хугацаа (цаг)", "Time (hours)")[k], yLabel=("Сараагийн гэрээс (км)", "From Saraa's home (km)")[k], paths=[[(0, 0), (u, d)], [(0, d), (v, 0)]]) for k in (0, 1))
    km = lambda w: (f"${w}$ км", f"${w}$ km")
    from bank_kit import dec
    assert y % ys != 0 or t.q != 1
    return P("Сараа гэрээсээ сургууль руу, Бат сургуулиас Сараагийн гэр рүү нэг замаар нэгэн зэрэг гарав. График Сараагийн гэрээс хоёр хүн хүртэлх зайг үзүүлнэ. Тэд Сараагийн гэрээс хэдэн километрт уулзсан бэ? Тооцоолж олоорой.", "Saraa left home for school, and Bat left the school for Saraa's home at the same time along the same road. The graph shows how far each of them was from Saraa's home. How many kilometers from Saraa's home did they meet? Calculate it.",
             km(dec(y)), [(km(dec(d - y)), "reversed", ("Энэ нь сургуулиас хэмжсэн зай.", "That is the distance from the school.")), (km(dec(Q(d, 2))), "arith", ("Хоёр хүний хурд өөр тул замын яг дунд уулзахгүй.", "Their speeds are different, so they do not meet in the middle.")), (km(dec(t)), "stopped", ("Энэ тоо уулзах хүртэлх цаг, зай биш.", "That number is the time until they meet, not the distance.")), (km(dec(y + 1)), "arith")],
             (f"Сараа: $y = {cf(Q(d, u), 'x')}$. Бат: $y = {d} - {cf(Q(d, v), 'x')}$. Тэнцүүлбэл $x = {rat(t)}$ цаг, $y = {dec(y)}$ км.", f"Saraa: $y = {cf(Q(d, u), 'x')}$. Bat: $y = {d} - {cf(Q(d, v), 'x')}$. Setting them equal gives $x = {rat(t)}$ hours and $y = {dec(y)}$ km."),
             ("Хоёр хүний хурдыг графикийн эхлэл ба төгсгөлөөс олоорой.", "Find both speeds from the ends of the two graphs."), [f"Eq({S(Q(d,u))}*{S(t)}, {S(y)})", f"Eq({d}-{S(Q(d,v))}*{S(t)}, {S(y)})"], fig=fig)


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
          ("Хоёр үл мэдэгдэгчийг нэрлэж, хоёр нөхцөлөөр хоёр тэгшитгэл бичнэ.", "Name two unknowns and write one equation for each of the two facts."),
          ("Бодлогын нөхцөлөөр систем зохиож бодох.", "Build a system from a story and solve it."),
          ("Нөхцөл бүр нэг тэгшитгэл өгнө. Хариуг нөхцөлд нь шалгана.", "Each fact gives one equation. Check the answer in the story."))


@G_.kind("modelling", 2, [(0, 4, 6, 5, 3), (1, 3, 8, 4, 2), (2, 5, 4, 6, 3)])
def _(i, a, r, b, s):
    k = Q(r + s, b - a)
    N = a * k + r
    st, un = [
        ((f"Багш хүүхдүүдэд алим тараах гэж байна. Хүүхэд бүрд ${a}$ алим өгвөл ${r}$ алим илүү гарна. Хүүхэд бүрд ${b}$ алим өгвөл ${s}$ алим дутна. Нийт хэдэн алим байгаа вэ?", f"A teacher is giving out apples. With ${a}$ apples for each child, ${r}$ apples are left over. To give each child ${b}$ apples, ${s}$ more are needed. How many apples are there?"), ("алим", "apples")),
        ((f"Танхимд урт сандлууд бий. Сандал бүрд ${a}$ хүн суувал ${r}$ хүн зогсож үлдэнэ. Сандал бүрд ${b}$ хүн суувал ${s}$ суудал сул үлдэнэ. Танхимд хэдэн хүн байна вэ?", f"A hall has benches. With ${a}$ people on each bench, ${r}$ people are left standing. With ${b}$ people on each bench, ${s}$ seats stay empty. How many people are in the hall?"), ("хүн", "people")),
        ((f"Аяллын бүлэг майханд хонов. Майхан бүрд ${a}$ хүн орвол ${r}$ хүн багтахгүй. Майхан бүрд ${b}$ хүн орвол ${s}$ хүний зай илүү гарна. Бүлэг хэдэн хүнтэй вэ?", f"A travel group sleeps in tents. With ${a}$ people in each tent, ${r}$ people do not fit. With ${b}$ people in each tent, there is room for ${s}$ more. How many people are in the group?"), ("хүн", "people"))][i]
    who = (("Хүүхдийн", "children"), ("Сандлын", "benches"), ("Майхны", "tents"))[i]
    u = lambda v: (f"${rat(v)}$ {un[0]}", f"${rat(v)}$ {un[1]}")
    return P(*st, u(N), [(u(k), "stopped", ("Энэ нь нөгөө үл мэдэгдэгч. Нийт тоог асуусан.", "That is the other unknown. The question asks for the total.")), (u(a * k), "wrong-story", ("Илүү гарсныг нэмээгүй байна.", "The ones left over were not added.")), (u(b * k), "wrong-story", (f"Хоёр дахь нөхцөлийн ${s}$-ийг тооцоогүй байна.".replace(f"${s}$-ийг", W(s, "acc")), f"The ${s}$ of the second condition was left out.")), (u(N + 1), "wrong-story")],
             (f"{who[0]} тоо $x$, нийт {un[0]} $y$ гэе. $y = {a}x + {r}$, $y = {b}x - {s}$. ${a}x + {r} = {b}x - {s}$ тул $x = {rat(k)}$, $y = {rat(N)}$.", f"Let there be $x$ {who[1]} and $y$ {un[1]}. Then $y = {a}x + {r}$ and $y = {b}x - {s}$. From ${a}x + {r} = {b}x - {s}$ we get $x = {rat(k)}$, $y = {rat(N)}$."),
             ("Нийт тоог хоёр янзаар илэрхийлээд тэнцүүлээрэй.", "Write the total in two ways and set them equal."), [f"Eq({a}*{S(k)}+{r}, {S(N)})", f"Eq({b}*{S(k)}-{s}, {S(N)})", f"Eq({k.q}, 1)"])


@G_.kind("modelling", 2, [(34, 10, 4, 14), (36, 12, 4, 12), (37, 9, 5, 5)])
def _(m, c, p, q):
    k, l = Q(m - p, c - p), Q(m + q, c + q)
    assert k.q == l.q == 1
    u = lambda v: (f"${v}$ настай", f"${v}$ years old")
    return P(f"${p}$ жилийн өмнө ээжийн нас хүүгийнхээс ${k}$ дахин их байсан. ${q}$ жилийн дараа ${l}$ дахин их болно. Хүү одоо хэдэн настай вэ?", f"${p}$ years ago a mother was ${k}$ times as old as her son. In ${q}$ years she will be ${l}$ times as old. How old is the son now?",
             u(c), [(u(c - p), "stopped", (f"Энэ нь ${p}$ жилийн өмнөх нас.", f"That is his age ${p}$ years ago.")), (u(c + q), "stopped", (f"Энэ нь ${q}$ жилийн дараах нас.", f"That is his age in ${q}$ years.")), (u(m), "reversed", ("Энэ нь ээжийн нас.", "That is the mother's age.")), (u(c + 1), "wrong-story")],
             (f"$x$ нь ээжийн, $y$ нь хүүгийн нас. $x - {p} = {k}(y - {p})$, $x + {q} = {l}(y + {q})$. Эндээс $x = {k}y - {k*p-p}$, $x = {l}y + {l*q-q}$, $y = {c}$, $x = {m}$.", f"Let the mother be $x$ and the son $y$ years old. $x - {p} = {k}(y - {p})$, $x + {q} = {l}(y + {q})$. So $x = {k}y - {k*p-p}$ and $x = {l}y + {l*q-q}$, which gives $y = {c}$, $x = {m}$."),
             ("Хоёр хүний насыг өнгөрсөн ба ирээдүйн үед тус тусад нь бичээрэй.", "Write both ages for the past and for the future."), [f"Eq({m}-{p}, {k}*({c}-{p}))", f"Eq({m}+{q}, {l}*({c}+{q}))"])


@G_.kind("modelling", 2, [(3, 5, 12, "+"), (4, 4, 12, "-"), (6, 2, 14, "+")])
def _(k, r, y, o):
    x = k * y + r
    assert r < y
    t = x + y if o == "+" else x - y
    w = ("нийлбэр", "sum") if o == "+" else ("ялгавар", "difference")
    z = Q(t, k + 1) if o == "+" else Q(t, k - 1)
    x2 = t - z if o == "+" else t + z
    return P(f"Хоёр натурал тооны {w[0]} ${t}$. Их тоог бага тоонд хуваахад ногдвор ${k}$, үлдэгдэл ${r}$ гарна. Их тоог олоорой.", f"The {w[1]} of two natural numbers is ${t}$. Dividing the larger by the smaller gives the quotient ${k}$ and the remainder ${r}$. Find the larger number.",
             n(x), [(n(y), "reversed", ("Энэ нь бага тоо.", "That is the smaller number.")), (n(k * y), "wrong-story", ("Үлдэгдлийг нэмээгүй байна.", "The remainder was not added.")), (n(x + 1), "wrong-story"), (n(x - 1), "wrong-story")],
             (f"Их тоо $x$, бага тоо $y$ гэе. $x {o} y = {t}$, $x = {k}y + {r}$. Орлуулбал ${k + (1 if o == '+' else -1)}y + {r} = {t}$, $y = {y}$, $x = {x}$.", f"Let $x$ be the larger number and $y$ the smaller one. Then $x {o} y = {t}$ and $x = {k}y + {r}$. Substituting gives ${k + (1 if o == '+' else -1)}y + {r} = {t}$, so $y = {y}$, $x = {x}$."),
             ("Хуваагдагч нь хуваагчийг ногдвороор үржүүлээд үлдэгдлийг нэмсэнтэй тэнцүү.", "The dividend equals the divisor times the quotient plus the remainder."), [f"Eq({x} {o} {y}, {t})", f"Eq({k}*{y}+{r}, {x})", f"{r} < {y}"])


@G_.kind("figure", 2, [(24000, 36000, 28000, 12, 0), (18000, 30000, 26000, 9, 1), (20000, 45000, 30000, 10, 2)])
def _(a, b, c, m, i):
    x = Q(m * (b - c), b - a)
    y = m - x
    g = [(("үзэм", "raisins"), ("самар", "nuts")), (("ногоон цай", "green tea"), ("цэцгийн цай", "flower tea")), (("овъёос", "oats"), ("жимс", "dried fruit"))][i]
    T = lambda k: table([("Бүтээгдэхүүн", "Product")[k], ("$1$ кг-ын үнэ (₮)", "Price of $1$ kg (₮)")[k], ("Хэмжээ (кг)", "Amount (kg)")[k]], [[g[0][k].capitalize(), f"${big(a)}$", "$x$"], [g[1][k].capitalize(), f"${big(b)}$", "$y$"], [("Холимог", "Mixture")[k], f"${big(c)}$", f"${m}$"]])
    u = lambda v: (f"${rat(v)}$ кг", f"${rat(v)}$ kg")
    return P(f"Дэлгүүр хоёр бүтээгдэхүүнийг хольж худалдана. Холимгийн үнэ орцынхоо нийт үнэтэй тэнцүү.{T(0)}$x$-ийг олоорой.", f"A shop mixes two products and sells the mixture. The mixture costs as much as its two parts together.{T(1)}Find $x$.",
             u(x), [(u(y), "reversed", ("Энэ нь $y$, нөгөө бүтээгдэхүүний хэмжээ.", "That is $y$, the amount of the other product.")), (u(Q(m, 2)), "wrong-story", ("Тэнцүү хольвол холимгийн үнэ хоёр үнийн дундаж болно.", "With equal amounts the price of the mixture is the mean of the two prices.")), (u(x + 1), "wrong-story"), (u(x - 1), "wrong-story")],
             (f"$x + y = {m}$, ${a//1000}x + {b//1000}y = {c//1000} \\cdot {m} = {c*m//1000}$ (мянган төгрөг). $y = {m} - x$ гэж орлуулбал $x = {rat(x)}$, $y = {rat(y)}$.", f"$x + y = {m}$, ${a//1000}x + {b//1000}y = {c//1000} \\cdot {m} = {c*m//1000}$ (thousand tugriks). With $y = {m} - x$ we get $x = {rat(x)}$, $y = {rat(y)}$."),
             ("Нэг тэгшитгэлийг жингээр, нөгөөг нь мөнгөөр бичээрэй.", "Write one equation for the mass and one for the money."), [f"Eq({S(x)}+{S(y)}, {m})", f"Eq({a}*{S(x)}+{b}*{S(y)}, {c}*{m})", f"Eq({x.q}, 1)"])


@G_.kind("modelling", 3, [(400, 40, 100), (480, 40, 240), (900, 50, 450)])
def _(L, t, u):
    p, q = Q(L, t), Q(L, u)
    a, b = (p + q) / 2, (p - q) / 2
    assert a.q == b.q == 1
    ms = lambda v: (f"${rat(v)}$ м/с", f"${rat(v)}$ m/s")
    return P(f"Хоёр дугуйчин ${L}$ м урт тойрог замын нэг цэгээс зэрэг гарав. Эсрэг зүгт явбал тэд ${t}$ секундын дараа анх уулзана. Нэг зүгт явбал хурдан нь удаан дугуйчныг ${u}$ секундын дараа анх гүйцнэ. Хурдан дугуйчны хурдыг олоорой.", f"Two cyclists start together from one point of a circular track ${L}$ m long. In opposite directions they first meet after ${t}$ seconds. In the same direction the faster one first catches up with the slower one after ${u}$ seconds. Find the speed of the faster cyclist.",
             ms(a), [(ms(b), "reversed", ("Энэ нь удаан дугуйчны хурд.", "That is the speed of the slower cyclist.")), (ms(p), "stopped", ("Энэ нь хоёр хурдны нийлбэр.", "That is the sum of the two speeds.")), (ms(q), "stopped", ("Энэ нь хоёр хурдны ялгавар.", "That is the difference of the two speeds.")), (ms(a + 1), "wrong-story")],
             (f"Хурдан дугуйчны хурд $x$, удааных нь $y$ м/с гэе. Эсрэг зүгт хамтдаа нэг тойрог туулна: ${t}(x + y) = {L}$, $x + y = {rat(p)}$. Нэг зүгт хурдан нь нэг тойргоор илүү явна: ${u}(x - y) = {L}$, $x - y = {rat(q)}$. Нэмбэл $2x = {rat(p+q)}$, $x = {rat(a)}$.", f"Let the speeds be $x$ m/s for the faster and $y$ m/s for the slower cyclist. In opposite directions they cover one lap together: ${t}(x + y) = {L}$, so $x + y = {rat(p)}$. In the same direction the faster one goes one lap more: ${u}(x - y) = {L}$, so $x - y = {rat(q)}$. Adding gives $2x = {rat(p+q)}$ and $x = {rat(a)}$."),
             ("Гүйцэх үед хурдан дугуйчин яг нэг тойргоор илүү явсан байна.", "When the faster one catches up, it has gone exactly one lap more."), [f"Eq({t}*({a}+{b}), {L})", f"Eq({u}*({a}-{b}), {L})"])


def tiles(a, b, k):
    """A big rectangle cut into equal a-by-b ones. k = (2, 3): two lying on three standing; k = 3: one standing beside three lying."""
    pts, ob = {}, []

    def box(x, y, w, h):
        i = len(pts)
        q = [f"p{i+j}" for j in range(4)]
        pts.update(zip(q, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]))
        ob.append(polygon(*q))
    if isinstance(k, tuple):
        for i in range(k[1]):
            box(i * b, 0, b, a)
        for i in range(k[0]):
            box(i * a, a, a, b)
    else:
        box(0, 0, b, a)
        for i in range(k):
            box(b, i * b, a, b)
    return geo_fig(pts, ob, height=170)


@G_.kind("figure", 3, [((2, 3), 6, 4), ((3, 4), 8, 6), (3, 12, 4)])
def _(k, a, b):
    if isinstance(k, tuple):
        assert k[0] * a == k[1] * b
        N, w, h, e = sum(k), k[0] * a, a + b, (k[0], -k[1])
        E1, sd = f"{k[0]}x = {k[1]}y", (f"{k[0]}x", "x + y")
    else:
        assert a == k * b
        N, w, h, e = k + 1, a + b, a, (1, -k)
        E1, sd = f"x = {k}y", ("x + y", "x")
    p = 2 * (w + h)
    cx, cy = (p // 2 - h) * 0 + 2 * (k[0] + 1 if isinstance(k, tuple) else 2), 2
    u = lambda v: (f"${v}$ см²", f"${v}$ cm²")
    return P(f"Том тэгш өнцөгтийг ${N}$ ижил тэгш өнцөгтөд хуваажээ. Том тэгш өнцөгтийн периметр ${p}$ см. Нэг жижиг тэгш өнцөгтийн талбайг олоорой.", f"A large rectangle is divided into ${N}$ equal rectangles. The perimeter of the large rectangle is ${p}$ cm. Find the area of one small rectangle.",
             u(a * b), [(u(w * h), "stopped", ("Энэ нь том тэгш өнцөгтийн талбай.", "That is the area of the large rectangle.")), (u(a + b), "stopped", ("Урт, өргөнийг нэмжээ. Талбайг олохдоо үржүүлнэ.", "The length and the width were added. Multiply them for the area.")), (u(2 * (a + b)), "stopped", ("Энэ нь жижиг тэгш өнцөгтийн периметр.", "That is the perimeter of the small rectangle.")), (u(a * b + b), "arith")],
             (f"Жижиг тэгш өнцөгтийн урт $x$, өргөн $y$ см. Зургаас ${E1}$. Периметр $2({sd[0]} + {sd[1]}) = {p}$, өөрөөр хэлбэл ${eq(cx, cy, p)}$. $x = {a}$, $y = {b}$, талбай ${a} \\cdot {b} = {a*b}$ см².", f"Let a small rectangle be $x$ cm long and $y$ cm wide. The figure gives ${E1}$. The perimeter is $2({sd[0]} + {sd[1]}) = {p}$, that is ${eq(cx, cy, p)}$. So $x = {a}$, $y = {b}$ and the area is ${a} \\cdot {b} = {a*b}$ cm²."),
             ("Нэг ижил уртыг жижиг тэгш өнцөгтийн урт ба өргөнөөр хоёр янзаар илэрхийлээрэй.", "Write one and the same length in two ways with the length and the width of a small rectangle."), [f"Eq({e[0]}*{a}+({e[1]})*{b}, 0)", f"Eq({cx}*{a}+{cy}*{b}, {p})", f"Eq({N}*{a*b}, {w*h})"], fig=tiles(a, b, k))


@G_.kind("figure", 3, [(0, 10, 2, 3, 7), (1, 80, 8, 2, 5), (2, 30, 4, 4, 6)])
def _(i, h, r, p, q):
    H = lambda k: h + r * (k - 1)
    o = [(("аяга", "cups"), ("аяганы", "cup")), (("сандал", "chairs"), ("сандлын", "chair")), (("хувин", "buckets"), ("хувингийн", "bucket"))][i]
    T = lambda k: table([("Тоо", "Number")[k], ("Овоолгын өндөр (см)", "Height of the stack (cm)")[k]], [[n(p), n(H(p))], [n(q), n(H(q))]])
    u = lambda v: (f"${rat(v)}$ см", f"${rat(v)}$ cm")
    return P(f"Ижил {o[0][0]} нэг нэгнийхээ дотор орж овоологдоно. Нэгийг нэмэх бүрд овоолго ижил хэмжээгээр өндөрсөнө.{T(0)}Ганц {o[1][0]} өндрийг олоорой.".replace("Ижил сандал нэг нэгнийхээ дотор орж овоологдоно", "Ижил сандлуудыг дээр дээрээс нь давхарлан тавьжээ"), f"Equal {o[0][1]} are stacked one {'on' if i == 1 else 'inside'} another. Each one added makes the stack higher by the same amount.{T(1)}Find the height of a single {o[1][1]}.",
             u(h), [(u(r), "stopped", ("Энэ нь нэг нэмэхэд өсөх хэмжээ.", "That is how much each added one makes the stack grow.")), (u(h - r), "arith", ("Нэмэлтийг нэгээр илүү хасжээ. $n$ ширхгийн овоолгод $n - 1$ нэмэлт байна.", "One addition too many was taken away. A stack of $n$ has $n - 1$ additions.")), (u(Q(H(q), q)), "wrong-story", ("Овоолгын өндөр тоотойгоо пропорциональ биш.", "The height of the stack is not proportional to the number.")), (u(h + r), "arith", (f"Энэ нь $2$ ширхгийн овоолгын өндөр.", "That is the height of a stack of $2$."))],
             (f"Ганцынх нь өндөр $x$, нэг нэмэхэд $y$ см өснө. ${eq(1, p-1, H(p))}$, ${eq(1, q-1, H(q))}$. Хасвал ${cf(q-p, 'y')} = {H(q)-H(p)}$, $y = {r}$, $x = {h}$.", f"Let a single one be $x$ cm high and each added one give $y$ cm more. ${eq(1, p-1, H(p))}$, ${eq(1, q-1, H(q))}$. Subtracting gives ${cf(q-p, 'y')} = {H(q)-H(p)}$, so $y = {r}$, $x = {h}$."),
             (f"${p}$ ширхгийн овоолгод нэгийнх нь бүтэн өндөр ба ${p-1}$ нэмэлт байна.", f"A stack of ${p}$ has one full height and ${p-1}$ addition{'s' if p-1 != 1 else ''}."), [f"Eq({h}+{p-1}*{r}, {H(p)})", f"Eq({h}+{q-1}*{r}, {H(q)})"])


@G_.kind("modelling", 3, [(40, 10), (52, 18), (60, 24)])
def _(p, q):
    h, d = Q(p + q, 2), Q(p - q, 2)
    u = lambda v: (f"${rat(v)}$ см", f"${rat(v)}$ cm")
    return P(f"Сараа хайрцаг дээр зогсоход газарт зогсож буй Батаас ${p}$ см өндөр болно. Бат тэр хайрцаг дээр зогсоход газарт зогсож буй Сараагаас ${q}$ см өндөр болно. Хайрцгийн өндрийг олоорой.", f"When Saraa stands on a box, she is ${p}$ cm higher than Bat, who stands on the ground. When Bat stands on the same box, he is ${q}$ cm higher than Saraa, who stands on the ground. Find the height of the box.",
             u(h), [(u(d), "reversed", ("Энэ нь хоёр хүний өндрийн ялгавар.", "That is the difference in the heights of the two people.")), (u(p + q), "stopped", ("Нийлбэрт хайрцгийн өндөр хоёр удаа орно.", "The height of the box is counted twice in the sum.")), (u(p - q), "stopped", ("Хасахад хайрцгийн өндөр устаж, хоёр хүний өндрийн ялгавар хоёр дахин авагдана.", "Subtracting removes the box and leaves twice the difference in heights.")), (u(h + 5), "wrong-story")],
             (f"Сараа Батаас $y$ см өндөр, хайрцаг $x$ см гэвэл $x + y = {p}$, $x - y = {q}$. Нэмбэл $2x = {p+q}$, $x = {rat(h)}$.", f"Let Saraa be $y$ cm taller than Bat and the box $x$ cm high. Then $x + y = {p}$ and $x - y = {q}$. Adding gives $2x = {p+q}$, so $x = {rat(h)}$."),
             ("Хоёр хүний өндрийн ялгаврыг нэг үсгээр тэмдэглээрэй.", "Use one letter for the difference in the heights of the two people."), [f"Eq({S(h)}+{S(d)}, {p})", f"Eq({S(h)}-{S(d)}, {q})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтын алдааг олж, зөв хариуг бичнэ.", "Find the mistake in the solution and write the right answer."),
         ("Системийн бодолтын түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with systems."),
         ("Олсон хариугаа анхны хоёр тэгшитгэлд шалгана.", "Check the answer in the two original equations."))


@G.kind("find-the-mistake", 1, [((2, 3), (4, 1), 2, (1, 4)), ((3, -2), (9, 1), 3, (2, 1)), ((1, 5), (3, 4), 3, (-2, 3))])
def _(e, f, k, s):
    c, d = at(*e, s), at(*f, s)
    r = k * e[1] - f[1]
    assert k * e[0] == f[0]
    yw = Q(c - d, r)
    xw = Q(c - e[1] * yw, e[0])
    return P(f"${two(eq(*e, c), eq(*f, d))}$ системийн эхний тэгшитгэлийг Энхээ {W(k, 'ins')} үржүүлээд ${eq(k*e[0], k*e[1], c)}$ гэж бичив. Түүнээс хоёр дахийг хасаж ${cf(r, 'y')} = {c-d}$ гаргажээ. Алдааг засаж, системийн шийдийг бичээрэй.", f"In the system ${two(eq(*e, c), eq(*f, d))}$ Enkhee multiplied the first equation by ${k}$ and wrote ${eq(k*e[0], k*e[1], c)}$. Then she subtracted the second and got ${cf(r, 'y')} = {c-d}$. Correct the mistake and write the solution of the system.",
             pp(s), pw(s, (pp((xw, yw)), "right-side", ("Энэ хос Энхээгийн алдаатай тэгшитгэлээс гарна. Баруун талыг ч үржүүлнэ.", "This pair comes from the wrong equation. The right side is multiplied too."))),
             (f"Баруун талыг ч үржүүлнэ: ${eq(k*e[0], k*e[1], k*c)}$. Хоёр дахийг хасвал ${cf(r, 'y')} = {k*c-d}$, $y = {s[1]}$, $x = {s[0]}$.", f"The right side is multiplied as well: ${eq(k*e[0], k*e[1], k*c)}$. Subtracting the second gives ${cf(r, 'y')} = {k*c-d}$, so $y = {s[1]}$, $x = {s[0]}$."),
             ("Тэгшитгэлийг үржүүлэхэд хэдэн гишүүн үржигдэх ёстой вэ?", "How many terms must be multiplied when an equation is multiplied?"), [ck(*e, c, *s), ck(*f, d, *s), f"Ne({c}, {k*c})"])


@G.kind("find-the-mistake", 2, [((1, 4), "x", (3, -1), (2, 3)), ((-2, 1), "y", (4, 3), (-1, 3)), ((1, -3), "x", (2, 5), (5, 1))])
def _(e, v, f, s):
    c, d = at(*e, s), at(*f, s)
    X_ = lin(-e[1], c, "y") if v == "x" else lin(-e[0], c)
    if v == "x":
        X_ = f"{c} {'-' if e[1] > 0 else '+'} {cf(abs(e[1]), 'y')}"
        p0 = (c, 0)
    else:
        X_ = lin(2, c)
        p0 = (0, c)
    return P(f"${two(eq(*e, c), eq(*f, d))}$ системийн эхний тэгшитгэлээс Мөнх ${v} = {X_}$ гэж илэрхийлээд, түүнийгээ мөн эхний тэгшитгэлд орлуулжээ. ${c} = {c}$ гарсан тул төгсгөлгүй олон шийдтэй гэв. Системийн зөв шийдийг бичээрэй.", f"In the system ${two(eq(*e, c), eq(*f, d))}$ Munkh expressed ${v} = {X_}$ from the first equation and put it back into the first equation. He got ${c} = {c}$ and said there are infinitely many solutions. Write the correct solution of the system.",
             pp(s), pw(s, (pp(p0), "one-equation", ("Энэ хос зөвхөн эхний тэгшитгэлийг хангана.", "This pair satisfies only the first equation."))),
             (f"Илэрхийллийг хоёр дахь тэгшитгэлд орлуулна. ${v} = {X_}$ ба ${eq(*f, d)}$ тэгшитгэлээс $x = {s[0]}$, $y = {s[1]}$.", f"The expression goes into the second equation. From ${v} = {X_}$ and ${eq(*f, d)}$ we get $x = {s[0]}$, $y = {s[1]}$."),
             ("Аль тэгшитгэлийг огт ашиглаагүй байна вэ?", "Which of the two equations has not been used at all?"), [ck(*e, c, *s), ck(*f, d, *s), f"Ne({at(*f, p0)}, {d})"])


@G.kind("find-the-mistake", 2, [((1, -2, 6), 3, "x", 10), ((2, 1, 5), -2, "x", -1), ((3, -5, 1), 2, "y", 4)])
def _(e, k, v, r):
    f = [k * t for t in e]
    s = (Q(r), Q(e[2] - e[0] * r, e[1])) if v == "x" else (Q(e[2] - e[1] * r, e[0]), Q(r))
    o = s[1] if v == "x" else s[0]
    assert o.q == 1
    P2 = lambda z: pp((r, z) if v == "x" else (z, r))
    return P(f"${two(eq(*e), eq(*f))}$ системийг бодоход $0 = 0$ гарчээ. Сувд шийдийг $(0,\\ 0)$ гэж бичсэн нь буруу. Энэ системийн ${v} = {r}$ байх шийдийг бичээрэй.", f"Solving the system ${two(eq(*e), eq(*f))}$ gave $0 = 0$. Suvd wrote the solution $(0,\\ 0)$, and that is wrong. Write the solution of this system in which ${v} = {r}$.",
             pp(s), [(P2(0), "one-equation", (f"$0 = 0$ бол үнэн тэнцэтгэл. Энэ нь нөгөө хувьсагчийг тэг гэсэн үг биш.", "$0 = 0$ is a true equality. It does not say that the other unknown is zero.")), (P2(-o), "sign"), (pp((s[1], s[0])), "swap-xy"), (P2(o + 1), "arith")],
             (f"Хоёр тэгшитгэл нэг шулууныг илэрхийлнэ. Шулуун дээрх цэг бүр шийд. ${v} = {r}$ гэж ${eq(*e)}$ тэгшитгэлд орлуулбал {pp(s)}. Харин $(0,\\ 0)$ энэ тэгшитгэлийг хангахгүй.", f"Both equations describe one line, and every point of it is a solution. Putting ${v} = {r}$ into ${eq(*e)}$ gives {pp(s)}. The pair $(0,\\ 0)$ does not satisfy this equation."),
             ("$0 = 0$ гарвал шулуунууд давхцана. Шийд нь энэ шулуун дээр оршино.", "$0 = 0$ means that the lines coincide. The solution lies on that line."), [ck(*e, *s), ck(*f, *s), f"Ne({e[2]}, 0)"])


@G.kind("find-the-mistake", 2, [(0, 3, 2, 1800, 1500, Q(2), -1000), (1, 2, 1, 2200, 1100, Q(3), 1000), (2, 4, 2, 2000, 1500, Q(3, 2), 500)])
def _(i, a, b, u, v, k, off):
    t = a * u + b * v
    A_, B_ = k * a, k * b
    T, w = int(k * t), int(k * t) + off
    g = [(("хуушуур", "meat pastries"), ("аяга цай", "teas")), (("тасалбар", "tickets"), ("ундаа", "drinks")), (("дэвтэр", "notebooks"), ("үзэг", "pens"))][i]
    one = lambda s, c: s[:-1] if c == 1 else s
    tg = lambda x: (f"${big(x)}$ төгрөг", f"${big(x)}$ tugriks")
    return P(f"Нэг үнээр ${a}$ {g[0][0]}, ${b}$ {g[1][0]} авахад ${big(t)}$ төгрөг болсон. ${A_}$ {g[0][0]}, ${B_}$ {g[1][0]} авахад ${big(w)}$ төгрөг гэж тооцжээ. Хоёр дахь дүн буруу. Хэдэн төгрөг байх ёстой вэ?", f"${a}$ {g[0][1]} and ${b}$ {one(g[1][1], b)} cost ${big(t)}$ tugriks. At the same prices ${A_}$ {g[0][1]} and ${B_}$ {g[1][1]} were counted as ${big(w)}$ tugriks. The second amount is wrong. How many tugriks should it be?",
             tg(T), [(tg(2 * w - T), "arith"), (tg(t), "right-side", ("Энэ нь эхний дүн. Хоёр дахь удаа илүү их юм авсан.", "That is the first amount. More was bought the second time.")), (tg(int((k + 1) * t)), "arith", ("Хэт олон дахин авчээ. Тоо ширхэг хэд дахин өссөнийг шалгаарай.", "The multiplier is too large. Check how many times as much was bought.")), (tg(T + 2 * abs(off)), "arith")],
             (f"${A_} = {rat(k)} \\cdot {a}$, ${B_} = {rat(k)} \\cdot {b}$ тул дүн ч ${rat(k)}$ дахин өснө: ${rat(k)} \\cdot {big(t)} = {big(T)}$. ${big(w)}$ гэвэл систем шийдгүй болно.", f"${A_} = {rat(k)} \\cdot {a}$ and ${B_} = {rat(k)} \\cdot {b}$, so the amount is also ${rat(k)}$ times as large: ${rat(k)} \\cdot {big(t)} = {big(T)}$. With ${big(w)}$ the system would have no solution."),
             ("Хоёр дахь худалдан авалт эхнийхээс хэд дахин их вэ?", "How many times as large is the second purchase as the first?"), [f"Eq({S(k)}*{a}, {A_})", f"Eq({S(k)}*{b}, {B_})", f"Eq({A_}*{u}+{B_}*{v}, {T})", f"Ne({w}, {T})"])


@G.kind("find-the-mistake", 2, [(2, 5, 9), (3, 3, 10), (4, 10, 11)])
def _(k, d, x):
    y = k * x - d
    t = x + y
    xw = Q(t - d, 1 - k)
    an = lambda a, b: f"$x = {rat(a)},\\ y = {rat(b)}$"
    return P(f"$x$, $y$ хоёр тооны нийлбэр ${t}$. $y$ нь $x$-ийг {W(k, 'ins')} үржүүлснээс {W(d, 'ins')} бага. Тэмүүлэн $y = {d} - {k}x$ гэж бичжээ. Алдааг засаж, хоёр тоог олоорой.", f"The sum of the numbers $x$ and $y$ is ${t}$. The number $y$ is ${d}$ less than ${k}$ times $x$. Temuulen wrote $y = {d} - {k}x$. Correct the mistake and find both numbers.",
             an(x, y), [(an(xw, t - xw), "wrong-story", (f"Энэ нь $y = {d} - {k}x$ гэсэн алдаатай тэгшитгэлийн шийд.", f"That solves the wrong equation $y = {d} - {k}x$.")), (an(y, x), "swap-xy"), (an(Q(t - d, k + 1), t - Q(t - d, k + 1)), "wrong-story", (f"Энд $y$ нь $x$-ийг {W(k, 'ins')} үржүүлснээс {W(d, 'ins')} их болжээ.", f"Here $y$ is ${d}$ more than ${k}$ times $x$.")), (an(x + 1, y - 1), "wrong-story")],
             (f"${k}x$-ээс {W(d, 'acc')} хасна: $y = {k}x - {d}$. $x + {k}x - {d} = {t}$, ${k+1}x = {t+d}$, $x = {x}$, $y = {y}$.", f"Take ${d}$ away from ${k}x$: $y = {k}x - {d}$. Then $x + {k}x - {d} = {t}$, ${k+1}x = {t+d}$, so $x = {x}$, $y = {y}$."),
             (f"Юунаас юуг хасах вэ? $x = 20$ гэж авч шалгаарай.", "What is taken away from what? Test with $x = 20$."), [f"Eq({x}+{y}, {t})", f"Eq({k}*{x}-{d}, {y})"])


@G.kind("find-the-mistake", 2, [
    (("y = 2x - 5", "3x - y = 9"), ("3x - (2x - 5) = 9", "3x - 2x - 5 = 9", "x = 14", "y = 2 \\cdot 14 - 5 = 23"), 2, ("Хаалтын өмнө хасах тэмдэг байгаа тул $3x - 2x + 5 = 9$ болно.", "There is a minus before the bracket, so it should be $3x - 2x + 5 = 9$."), ["Eq(expand(3*x-(2*x-5)), expand(x+5))", "Ne(5, -5)"]),
    (("2x + 5y = 1", "4x + 3y = 9"), ("4x + 10y = 2", "7y = -7", "y = -1", "2x = 1 - 5 = -4"), 4, ("$2x + 5 \\cdot (-1) = 1$ тул $2x = 1 + 5 = 6$ болно.", "Since $2x + 5 \\cdot (-1) = 1$, it should be $2x = 1 + 5 = 6$."), ["Eq(2*3+5*(-1), 1)", "Eq(4*3+3*(-1), 9)", "Eq(10-3, 7)", "Eq(2-9, -7)"]),
    (("x + 3y = 7", "5x - 2y = 1"), ("5x + 15y = 7", "17y = 6", f"y = {F(6, 17)}", f"x = 7 - 3 \\cdot {F(6, 17)} = {F(101, 17)}"), 1, ("Баруун талыг ч $5$-аар үржүүлж $5x + 15y = 35$ болно.", "The right side is multiplied by $5$ too: $5x + 15y = 35$."), ["Ne(7, 35)", "Eq(5*7, 35)", "Eq(7-1, 6)", "Eq(7-3*Rational(6,17), Rational(101,17))"])])
def _(es, st, k, why, c):
    T = lambda j: table([("Алхам", "Step")[j], ("Бичсэн мөр", "Line written")[j]], [[n(i + 1), f"${s}$"] for i, s in enumerate(st)])
    good = (("Энэ алхам зөв.", "This step is right."), ("Энэ алхам өмнөх мөрөөсөө зөв гарсан. Алдаа өмнө нь гарчээ.", "This step follows correctly from the line before it. The mistake was made earlier."))
    return P(f"Билгүүн ${two(*es)}$ системийг ингэж бодов.{T(0)}Анхны алдаа хэддүгээр алхамд гарсан бэ? Дугаарыг нь бичээрэй.", f"Bilguun solved the system ${two(*es)}$ like this.{T(1)}In which step is the first mistake? Write its number.",
             n(k), [(n(i), "arith", good[0] if i < k else good[1]) for i in range(1, 5) if i != k],
             (f"Алдаа {k}-р алхамд гарсан.".replace(f"{k}-р", f"${k}$-р") + " " + why[0], f"The mistake is in step ${k}$. " + why[1]),
             ("Мөр бүрийг өмнөх мөртэй нь жишээрэй.", "Compare each line with the one before it."), c)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Бүтэц ба параметр", "Structure and parameters"),
         ("Бодож эхлэхээсээ өмнө системийн бүтцийг ажиглана.", "Look at the structure of the system before you start."),
         ("Системийн бүтцийг ашиглаж, параметрийг нөхцөлөөс нь олох.", "Use the structure of a system and find a parameter from a condition."),
         ("Нэмэх, хасах, шинэ хувьсагч оруулах нь тооцоог багасгана.", "Adding, subtracting or a new variable can save work."))


@H.kind("direct", 2, [(101, 99, (3, 2)), (47, 53, (4, -1)), (73, 27, (-2, 5))])
def _(a, b, s):
    c, d = at(a, b, s), at(b, a, s)
    x, y = s
    k = a - b
    return P(f"Том тоогоор үржүүлэхгүйгээр системийг бодоорой: ${two(eq(a, b, c), eq(b, a, d))}$", f"Solve the system without multiplying by large numbers: ${two(eq(a, b, c), eq(b, a, d))}$",
             pp(s), pw(s, (pp((x + y, x - y)), "stopped", ("Эдгээр нь $x + y$ ба $x - y$-ийн утга.", "Those are the values of $x + y$ and $x - y$."))),
             (f"Нэмбэл ${a+b}x + {a+b}y = {c+d}$, $x + y = {x+y}$. Эхнийхээс хоёр дахийг хасвал ${ex((k, 'x'), (-k, 'y'))} = {c-d}$, $x - y = {x-y}$. Эндээс $x = {x}$, $y = {y}$.", f"Adding gives ${a+b}x + {a+b}y = {c+d}$, so $x + y = {x+y}$. Subtracting the second from the first gives ${ex((k, 'x'), (-k, 'y'))} = {c-d}$, so $x - y = {x-y}$. Then $x = {x}$, $y = {y}$."),
             ("Хоёр тэгшитгэлийг нэг удаа нэмж, нэг удаа хасаарай.", "Add the two equations once and subtract them once."), [ck(a, b, c, *s), ck(b, a, d, *s)])


@H.kind("multi-step", 2, [((1, 2, 0), (0, 2, 1), 17, 11, "-", 1, "x - z"), ((1, 3, 2), (3, 1, 2), 20, 16, "+", 4, "x + y + z"), ((2, 5, 0), (0, 5, -4), 19, 3, "-", 2, "x + 2z")])
def _(e, f, c, d, o, k, t):
    L = lambda v: ex(*zip(v, "xyz"))
    sm = c + d if o == "+" else c - d
    r = Q(sm, k)
    g = [u + v if o == "+" else u - v for u, v in zip(e, f)]
    alt = c - d if o == "+" else c + d
    op = ("Нэмбэл", "Adding gives") if o == "+" else ("Эхнийхээс хоёр дахийг хасвал", "Subtracting the second from the first gives")
    J = t.replace("2z", "2*z")
    return P(f"${two(f'{L(e)} = {c}', f'{L(f)} = {d}')}$ бол ${t}$ илэрхийллийн утгыг олоорой.", f"Given the system ${two(f'{L(e)} = {c}', f'{L(f)} = {d}')}$, find the value of ${t}$.",
             n(r), [*([(n(sm), "stopped", (f"Энэ нь ${L(g)}$-ийн утга. Хуваах алхам үлджээ.".replace("$-ийн утга", "$ илэрхийллийн утга"), f"That is the value of ${L(g)}$. It still has to be divided."))] if k > 1 else []), (n(alt), "arith", ("Нэмэх, хасахын аль нь хэрэгтэй хэлбэрийг өгөхийг шалгаарай.", "Check whether adding or subtracting gives the form you need.")), (("олох боломжгүй", "it cannot be found"), "arith", ("$x$, $y$, $z$-ийг тус бүрд нь олох боломжгүй ч энэ илэрхийллийн утга олдоно.", "$x$, $y$ and $z$ cannot be found one by one, but this expression can.")), (n(-r), "sign"), (n(r + 1), "arith")],
             (f"{op[0]} ${L(g)} = {sm}$" + (f", {W(k, 'dat')} хуваахад ${t} = {rat(r)}$." if k > 1 else ". Нөгөө хувьсагч устана."), f"{op[1]} ${L(g)} = {sm}$" + (f", and dividing by ${k}$ gives ${t} = {rat(r)}$." if k > 1 else ". The other unknown disappears.")),
             ("Хувьсагч бүрийг олох шаардлагагүй. Хоёр тэгшитгэлийг нэмж эсвэл хасаж үзээрэй.", "You do not need each unknown. Try adding or subtracting the equations."), [f"Eq(expand(({'+'.join(f'({u})*{v}' for u, v in zip(e, 'xyz'))}) {o} ({'+'.join(f'({u})*{v}' for u, v in zip(f, 'xyz'))}) - {k}*({J})), 0)", f"Eq({c} {o} {d}, {k}*{S(r)})"])


@H.kind("reverse", 3, [((1, 1), (1, -1), 2, 2, 3, 4, (3, 2)), ((2, 1), (1, 3), -1, 5, 7, -2, (1, 4)), ((3, 1), (1, -2), 4, -3, 5, 3, (-2, 3))])
def _(e, f, q, r, a, b, s):
    c1, c2 = at(*e, s), at(*f, s)
    x, y = s
    ca, cb = a * x + q * y, r * x + b * y
    an = lambda u, v: f"$a = {u},\\ b = {v}$"
    ea = f"ax {'-' if q < 0 else '+'} {cf(abs(q), 'y')} = {ca}"
    eb = f"{cf(r, 'x')} + by = {cb}"
    return P(f"${two(eq(*e, c1), ea)}$ ба ${two(eq(*f, c2), eb)}$ систем нэг ижил шийдтэй. $a$ ба $b$-г олоорой.", f"The systems ${two(eq(*e, c1), ea)}$ and ${two(eq(*f, c2), eb)}$ have the same solution. Find $a$ and $b$.",
             an(a, b), [(an(b, a), "reversed", ("$a$ ба $b$-гийн утгыг сольжээ.", "The values of $a$ and $b$ are swapped.")), (an(x, y), "stopped", ("Эдгээр нь ижил шийдийн $x$ ба $y$.", "Those are the $x$ and $y$ of the common solution.")), (an(-a, b), "sign"), (an(a + 1, b), "arith")],
             (f"$a$, $b$ ороогүй хоёр тэгшитгэлээс систем зохионо: ${eq(*e, c1)}$, ${eq(*f, c2)}$. Шийд нь {pp(s)}. Орлуулбал $a \\cdot {par(x)} {sg(q*y)} = {ca}$, $a = {a}$, мөн ${rat(r*x)} + b \\cdot {par(y)} = {cb}$, $b = {b}$.", f"Take the two equations without $a$ and $b$ as a system: ${eq(*e, c1)}$, ${eq(*f, c2)}$. Its solution is {pp(s)}. Putting it in gives $a \\cdot {par(x)} {sg(q*y)} = {ca}$, so $a = {a}$, and ${rat(r*x)} + b \\cdot {par(y)} = {cb}$, so $b = {b}$."),
             ("Ижил шийд нь дөрвөн тэгшитгэлийг бүгдийг нь хангана. Мэдэгдэх коэффициенттэй хоёрыг нь аваарай.", "The common solution satisfies all four equations. Take the two with known coefficients."), [ck(*e, c1, *s), ck(*f, c2, *s), ck(a, q, ca, *s), ck(r, b, cb, *s)])


@H.kind("multi-step", 3, [((3, 2), (1, -1), (6, 5), "2x", "(y - 1)", (3, 6), (12, 4), "2x = {0}", "y - 1 = {0}"), ((2, 1), (1, -3), (5, -6), "(x + 2)", "3y", (3, -2), (7, -18), "x + 2 = {0}", "3y = {0}"), ((1, 5), (4, -1), (-3, 1), "(x - 4)", "2y", (1, Q(1, 2)), (-7, 2), "x - 4 = {0}", "2y = {0}")])
def _(e, f, s, X_, Y_, r, w, e1, e2):
    c, d = at(*e, s), at(*f, s)

    def T(k, z, first=False):
        z2 = z if z.startswith("(") or abs(k) == 1 else f"({z})"
        if abs(k) == 1 and first:
            z2 = z.strip("()")
        return (("-" if k < 0 else "") if first else (" - " if k < 0 else " + ")) + (str(abs(k)) if abs(k) != 1 else "") + z2
    N = lambda t, v: f"{T(t[0], X_, True)}{T(t[1], Y_)} = {v}"
    J = lambda z, v: f"({z.replace('2x', '2*x').replace('3y', '3*y').replace('2y', '2*y')}).subs({{x: {S(r[0])}, y: {S(r[1])}}})"
    return P(f"${two(eq(*e, c), eq(*f, d))}$ системийн шийд нь {pp(s)}. Үүнийг ашиглан ${two(N(e, c), N(f, d))}$ системийг бодоорой.", f"The solution of ${two(eq(*e, c), eq(*f, d))}$ is {pp(s)}. Use this to solve ${two(N(e, c), N(f, d))}$.",
             pp(r), [(pp(s), "stopped", ("Энэ нь эхний системийн шийд.", "That is the solution of the first system.")), (pp(w), "reversed", ("Үйлдлийг эсрэг зүгт хийжээ. Шинэ илэрхийллийн утга нь хуучин шийдтэй тэнцүү.", "The operations were done the wrong way round. The new expressions are equal to the old solution.")), *pw(r)],
             (f"Хоёр системийн бүтэц ижил. Иймд ${e1.format(s[0])}$ ба ${e2.format(s[1])}$. Эндээс $x = {rat(r[0])}$, $y = {rat(r[1])}$.", f"The two systems have the same structure. So ${e1.format(s[0])}$ and ${e2.format(s[1])}$, which gives $x = {rat(r[0])}$, $y = {rat(r[1])}$."),
             ("Эхний системийн $x$, $y$-ийн оронд хоёр дахьд юу байгааг жишээрэй.", "Compare what stands in the second system in place of the $x$ and $y$ of the first."), [ck(*e, c, *s), ck(*f, d, *s), f"Eq({J(X_, 0)}, {s[0]})", f"Eq({J(Y_, 0)}, {s[1]})"])


@H.kind("multi-step", 3, [((4, 3), (6, -3), (2, 3)), ((8, 3), (4, -2), (4, -1)), ((1, 2), (3, -1), (Q(1, 2), Q(1, 3)))])
def _(e, f, s):
    u, v = 1 / Q(s[0]), 1 / Q(s[1])
    c, d = at(*e, (u, v)), at(*f, (u, v))
    E1 = lambda t, z: f"{F(t[0], 'x')} {'-' if t[1] < 0 else '+'} {F(abs(t[1]), 'y')} = {rat(z)}"
    return P(f"Системийг бодоорой: ${two(E1(e, c), E1(f, d))}$", f"Solve the system: ${two(E1(e, c), E1(f, d))}$",
             pp(s), [(pp((u, v)), "stopped", (f"Эдгээр нь ${F(1, 'x')}$ ба ${F(1, 'y')}$-ийн утга.", f"Those are the values of ${F(1, 'x')}$ and ${F(1, 'y')}$.")), *pw(s)],
             (f"$u = {F(1, 'x')}$, $v = {F(1, 'y')}$ гэвэл ${eq(*e, c, 'u', 'v')}$, ${eq(*f, d, 'u', 'v')}$. Эндээс $u = {rat(u)}$, $v = {rat(v)}$. Иймд $x = {rat(s[0])}$, $y = {rat(s[1])}$.", f"Let $u = {F(1, 'x')}$ and $v = {F(1, 'y')}$. Then ${eq(*e, c, 'u', 'v')}$, ${eq(*f, d, 'u', 'v')}$, which gives $u = {rat(u)}$, $v = {rat(v)}$. So $x = {rat(s[0])}$, $y = {rat(s[1])}$."),
             (f"${F(1, 'x')}$ ба ${F(1, 'y')}$-ийг шинэ хувьсагчаар тэмдэглээрэй.", f"Use new variables for ${F(1, 'x')}$ and ${F(1, 'y')}$."), [f"Eq({t[0]}/{S(s[0])} + ({t[1]})/{S(s[1])}, {S(z)})" for t, z in ((e, c), (f, d))])


@H.kind("reverse", 3, [(("x + y = k", "x - y = 4"), "(k+4)/2", "(k-4)/2", (F("k + 4", 2), F("k - 4", 2)), "k > 4", [("k > -4", ("Энэ нь зөвхөн $x > 0$ байх нөхцөл.", "That only makes $x > 0$.")), ("k < 4", ("Тэмдэг эсрэг байна. $k = 0$ гэж авч шалгаарай.", "The sign is the wrong way round. Test $k = 0$.")), ("k > 0", ("$k = 2$ үед $y$ сөрөг гарна.", "For $k = 2$ the value of $y$ is negative."))], (5, 3)),
                       (("x + y = 6", "x - y = k"), "(6+k)/2", "(6-k)/2", (F("6 + k", 2), F("6 - k", 2)), "-6 < k < 6", [("k < 6", ("Энэ нь зөвхөн $y > 0$ байх нөхцөл.", "That only makes $y > 0$.")), ("k > -6", ("Энэ нь зөвхөн $x > 0$ байх нөхцөл.", "That only makes $x > 0$.")), ("0 < k < 6", ("$k = -2$ бас болно. Тэр үед $x = 2$, $y = 4$.", "$k = -2$ also works. Then $x = 2$, $y = 4$."))], (5, 7)),
                       (("2x + y = k", "x - y = 3"), "(k+3)/3", "(k-6)/3", (F("k + 3", 3), F("k - 6", 3)), "k > 6", [("k > -3", ("Энэ нь зөвхөн $x > 0$ байх нөхцөл.", "That only makes $x > 0$.")), ("k < 6", ("Тэмдэг эсрэг байна. $k = 0$ гэж авч шалгаарай.", "The sign is the wrong way round. Test $k = 0$.")), ("k > 0", ("$k = 3$ үед $y$ сөрөг гарна.", "For $k = 3$ the value of $y$ is negative."))], (7, 5))])
def _(es, xs, ys, L, an, w, tk):
    J = lambda z: z.replace("2x", "2*x")
    return P(f"${two(*es)}$ системийн шийдийн $x$, $y$ хоёулаа эерэг байх бүх $k$-г тэнцэтгэл бишээр бичээрэй.", f"In the solution of ${two(*es)}$ both $x$ and $y$ are positive. Write all such $k$ as an inequality.",
             f"${an}$", [(f"${t}$", "arith", y) for t, y in w],
             (f"Системийг бодвол $x = {L[0]}$, $y = {L[1]}$. $x > 0$ ба $y > 0$ нөхцөл зэрэг биелэхэд ${an}$.", f"Solving the system gives $x = {L[0]}$, $y = {L[1]}$. Both $x > 0$ and $y > 0$ hold when ${an}$."),
             ("Эхлээд $x$, $y$-ийг $k$-гаар илэрхийлээрэй.", "First write $x$ and $y$ in terms of $k$."), [*[f"Eq(expand(({J(z.split(' = ')[0])}).subs({{x: {xs}, y: {ys}}}) - ({z.split(' = ')[1]})), 0)" for z in es], f"And(({xs}).subs(k,{tk[0]}) > 0, ({ys}).subs(k,{tk[0]}) > 0)", f"Or(({xs}).subs(k,{tk[1]}) <= 0, ({ys}).subs(k,{tk[1]}) <= 0)"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхамтай бодлогууд. Үл мэдэгдэгчээ нэрлэж эхлээрэй.", "Problems with several steps. Start by naming the unknowns."),
         ("Системийн санааг шинэ нөхцөлд ашиглах.", "Use the idea of a system in a new situation."),
         ("Бүх үл мэдэгдэгчийг олох шаардлагатай эсэхийг эхлээд бодно.", "Decide first whether every unknown is really needed."))


@X.kind("figure", 4, [(12, 3, 6, 3, 2), (20, 4, 5, 4, 4), (18, 6, 9, 2, 3)])
def _(h, u, v, k, ys):
    # heights h(1 - t/u) and h(1 - t/v); the slow one is k times as high
    t = Q(k - 1) / (Q(k, u) - Q(1, v))
    a, b = Q(h, u), Q(h, v)
    assert 0 < t < u
    from bank_kit import dec
    hr = lambda w: (f"${dec(w)}$ цаг", f"${dec(w)}$ hours")
    fig = tuple(plane(x=(0, v + 1), y=(0, h + ys), data=True, xStep=1, yStep=ys, xLabel=("Хугацаа (цаг)", "Time (hours)")[j], yLabel=("Өндөр (см)", "Height (cm)")[j], paths=[[(0, h), (u, 0)], [(0, h), (v, 0)]]) for j in (0, 1))
    return P(f"Ижил өндөртэй хоёр лааг зэрэг асаав. График өндрийг нь үзүүлнэ. Асаанаас хойш хэдэн цагийн дараа нэг лаа нөгөөгөөсөө ${k}$ дахин өндөр байх вэ? Аравтын бутархайгаар бичээрэй.", f"Two candles of the same height were lit at the same time. The graph shows their heights. How many hours after lighting is one candle ${k}$ times as high as the other? Write a decimal.",
             hr(t), [(hr(u), "stopped", ("Энэ үед нэг лаа бүрэн шатаж дууссан.", "By then one candle has burned out.")), (hr(Q(u, 2)), "arith", (f"Энэ үед өндрүүдийн харьцаа ${k}$ биш.", f"At that time the ratio of the heights is not ${k}$.")), (hr(t / 2), "arith", (f"Энэ үед өндөр лаа нөгөөгөөсөө ${k}$ дахин өндөр болоогүй.", f"At that time the higher candle is not yet ${k}$ times as high.")), (hr(t + Q(1, 2)), "arith")],
             (f"Өндрүүд: $y = {h} - {cf(b, 'x')}$ ба $y = {h} - {cf(a, 'x')}$. ${h} - {cf(b, 'x')} = {k}({h} - {cf(a, 'x')})$, ${cf(k*a - b, 'x')} = {(k-1)*h}$, $x = {dec(t)}$.", f"The heights are $y = {h} - {cf(b, 'x')}$ and $y = {h} - {cf(a, 'x')}$. ${h} - {cf(b, 'x')} = {k}({h} - {cf(a, 'x')})$, ${cf(k*a - b, 'x')} = {(k-1)*h}$, so $x = {dec(t)}$."),
             ("Лаа бүрийн өндрийг цагаар илэрхийлсэн тэгшитгэл бичээрэй.", "Write an equation for the height of each candle in terms of the time."), [f"Eq({h}-{S(b)}*{S(t)}, {k}*({h}-{S(a)}*{S(t)}))", f"{h}-{S(a)}*{S(t)} > 0"], fig=fig)


def ring(labels):
    import math
    k = len(labels)
    z = math.pi / 4 if k == 4 else 0
    p = {f"v{i}": (5 * math.cos(z + 2 * math.pi * i / k), 5 * math.sin(z + 2 * math.pi * i / k)) for i in range(k)}
    return geo_fig(p, [seg(f"v{i}", f"v{(i+1) % k}", str(l)) for i, l in enumerate(labels)] + [{"kind": "circle", "at": f"v{i}", "r": 0.55} for i in range(k)], height=200)


@X.kind("figure", 4, [((7, 10, 2, 18),), ((9, -4, 11, 3),), ((5, 8, 1, 6, 12, 3),)])
def _(v):
    k = len(v)
    s = [v[i] + v[(i + 1) % k] for i in range(k)]
    r = s[-1]
    name = {4: ("Квадратын", "square"), 6: ("Зургаан өнцөгтийн", "hexagon")}[k]
    tot = sum(s[:-1])
    chain = " ".join((("" if i == 0 else "+ ") if i % 2 == 0 else "- ") + par(x) for i, x in enumerate(s[:-1]))
    return P(f"{name[0]} орой бүрд нэг тоо байсан ч арилжээ. Тал бүр дээр хоёр үзүүрийнх нь тооны нийлбэр бий. Асуултын тэмдгийн оронд ямар тоо байх вэ?", f"There was a number at each vertex of the {name[1]}, but the numbers were erased. On each side is the sum of the numbers at its two ends. What number belongs in place of the question mark?",
             n(r), [(n(s[0] + s[-2]), "arith", ("Асуултын тэмдэгтэй талын хоёр хөрш талыг нэмжээ. Тэнд илүү оройн тоо орсон.", "The two sides next to the question mark were added. That brings in numbers of other vertices.")), (n(Q(tot, k - 1)), "arith", ("Энэ нь мэдэгдэх нийлбэрүүдийн дундаж.", "That is the mean of the known sums.")), (n(-r), "sign"), (n(s[-2]), "arith", ("Хөрш талын нийлбэр өөр хосынх.", "The sum on a neighbouring side belongs to another pair.")), (n(r + 1), "arith")],
             (f"Талуудыг дараалуулан нэмж хасахад дундах оройн тоонууд устана: ${chain} = {r}$.", f"Adding and subtracting the sides in turn removes the numbers at the vertices in between: ${chain} = {r}$."),
             ("Оройн тоог нэг бүрчлэн олох боломжгүй. Нийлбэрүүдийг ээлжлэн нэмж хасаарай.", "The numbers at the vertices cannot be found one by one. Add and subtract the sums in turn."), [f"Eq({' '.join(('+' if i % 2 == 0 else '-') + f'({x})' for i, x in enumerate(s[:-1]))}, {r})"], fig=ring([*s[:-1], "?"]))


@X.kind("modelling", 5, [(3, 20, 5, 10, 9), (4, 30, 7, 12, 12), (5, 24, 8, 12, 11)])
def _(p, t, q, u, m):
    r = Q(p * t - q * u, t - u)
    V = p * t - r * t
    a = V / (m - r)
    assert r > 0 and a.q == 1 and r.q == 1
    mi = lambda v: (f"${rat(v)}$ минут", f"${rat(v)}$ minutes")
    assert Q(p * t, m) != a
    return P(f"Усан санд булгийн ус жигд орно. Дүүрэн санг ижил ${p}$ насос ${t}$ минутад, ${q}$ насос ${u}$ минутад хоослоно. Ийм ${m}$ насос дүүрэн санг хэдэн минутад хоослох вэ?", f"Spring water flows into a tank at a steady rate. When the tank is full, ${p}$ equal pumps empty it in ${t}$ minutes and ${q}$ pumps empty it in ${u}$ minutes. In how many minutes do ${m}$ such pumps empty the full tank?",
             mi(a), [(mi(Q(p * t, m)), "wrong-story", ("Булгаас нэмж орох усыг тооцоогүй байна.", "The water that keeps flowing in was left out.")), (mi(Q(q * u, m)), "wrong-story", ("Булгаас нэмж орох усыг тооцоогүй байна.", "The water that keeps flowing in was left out.")), (mi(V / m), "wrong-story", ("Энд зөвхөн анхны усыг тооцжээ. Хоослох зуур ус нэмэгдсээр байна.", "Only the water at the start was counted. More flows in while the pumps work.")), (mi(a + 1), "arith")],
             (f"Нэг насос минутад $1$ хэсэг ус шавхдаг гэе. Дүүрэн санд $x$ хэсэг ус байж, минутад $y$ хэсэг орно. $x + {t}y = {p*t}$, $x + {u}y = {q*u}$. Хасвал ${t-u}y = {p*t-q*u}$, $y = {rat(r)}$, $x = {rat(V)}$. ${m}$ насос минутад ${m} - {rat(r)} = {rat(m-r)}$ хэсгийг багасгана: ${rat(V)} \\div {rat(m-r)} = {rat(a)}$.", f"Let one pump take out $1$ part of water in a minute. The full tank holds $x$ parts and $y$ parts flow in each minute. $x + {t}y = {p*t}$, $x + {u}y = {q*u}$. Subtracting gives ${t-u}y = {p*t-q*u}$, so $y = {rat(r)}$, $x = {rat(V)}$. With ${m}$ pumps the water drops by ${m} - {rat(r)} = {rat(m-r)}$ parts a minute: ${rat(V)} \\div {rat(m-r)} = {rat(a)}$."),
             ("Насосууд сангийн усыг, мөн тэр хугацаанд орсон усыг шавхана.", "The pumps take out the water of the tank and also the water that came in during that time."), [f"Eq({V}+{t}*{r}, {p*t})", f"Eq({V}+{u}*{r}, {q*u})", f"Eq({V}+{a}*{r}, {m}*{a})"])


@X.kind("multi-step", 5, [((3, 4, 1), (5, 7, 1), 2, -1, 1, (2500, 700, 14000)), ((3, 5, 1), (4, 7, 1), 3, -2, 1, (1800, 600, 12500)), ((4, 2, 1), (10, 4, 1), 3, -1, 2, (1500, 900, 16000))])
def _(e, f, i, j, k, pr):
    c, d = (sum(a * b for a, b in zip(t, pr)) for t in (e, f))
    r = sum(pr)
    tg = lambda v: (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks")
    wr = lambda v, w, w1: f"${v}$ {w1 if v == 1 else w}"
    en = lambda t: f"{wr(t[0], 'notebooks', 'notebook')}, {wr(t[1], 'pencils', 'pencil')} and ${t[2]}$ book"
    mn = lambda t: f"${t[0]}$ дэвтэр, ${t[1]}$ харандаа, ${t[2]}$ ном"
    J = f"{i} \\cdot {big(c)} - {big(d)}" if j == -1 else f"{i} \\cdot {big(c)} - {-j} \\cdot {big(d)}"
    kk = lambda t: ex(*zip(t, "xyz"))
    comb = f"{i}({kk(e)}) - {'' if j == -1 else -j}({kk(f)})"
    return P(f"{mn(e)} нийлээд ${big(c)}$ төгрөг. {mn(f)} нийлээд ${big(d)}$ төгрөг. {mn((1, 1, 1))} нийлээд хэдэн төгрөг вэ?", f"{en(e)} cost ${big(c)}$ tugriks. {en(f)} cost ${big(d)}$ tugriks. How many tugriks do {en((1, 1, 1))} cost?",
             tg(r), [(tg(d - c), "stopped", ("Энэ нь хоёр худалдан авалтын зөрүү. Дотор нь ном ороогүй.", "That is the difference of the two purchases. It has no book in it.")), (tg(r - pr[2]), "stopped", ("Номын үнэ ороогүй байна.", "The price of the book is missing.")), (("олох боломжгүй", "it cannot be found"), "arith", ("Тус бүрийн үнэ олдохгүй ч гурвын нийлбэр олдоно.", "The single prices cannot be found, but the sum of the three can.")), (tg(r + 500), "arith")],
             (f"${comb} = {ex((k, 'x'), (k, 'y'), (k, 'z'))}$. Иймд {'нийлбэр' if k == 1 else f'нийлбэрийг {k} дахин авбал'.replace(str(k), f'${k}$')}{' нь' if k == 1 else ''} ${J} = {big(k*r)}$" + (f", {W(k, 'dat')} хуваахад ${big(r)}$ төгрөг." if k > 1 else " төгрөг."), f"${comb} = {ex((k, 'x'), (k, 'y'), (k, 'z'))}$. So {'the sum' if k == 1 else f'${k}$ times the sum'} is ${J} = {big(k*r)}$" + (f", and dividing by ${k}$ gives ${big(r)}$ tugriks." if k > 1 else " tugriks.")),
             ("Хоёр тэгшитгэлийг ямар тоогоор үржүүлж хасвал бүх коэффициент тэнцэх вэ?", "By what numbers can you multiply the equations so that, after subtracting, all the coefficients are equal?"), [f"Eq({i}*{a}+({j})*{b}, {k})" for a, b in zip(e, f)] + [f"Eq({i}*{c}+({j})*{d}, {k}*{r})"])


@X.kind("multi-step", 5, [("x + y = 1", "|x| + y = 7", (-3, 4), "x", 1, 1, 7), ("x + y = 2", "x + |y| = 10", (6, -4), "y", 1, 2, 10), ("2x + y = -3", "|x| + y = 9", (-4, 5), "x", 2, -3, 9)])
def _(e, f, s, v, m, c, d):
    J = lambda z: "Eq(" + z.replace("2x", "2*x").replace("|x|", "Abs(x)").replace("|y|", "Abs(y)").replace(" = ", ", ") + f").subs({{x: {s[0]}, y: {s[1]}}})"
    pos = {("x", 1): ("$x \\ge 0$ бол хоёр тэгшитгэлийн зүүн тал ижил, баруун тал өөр тул шийдгүй.", "If $x \\ge 0$, the left sides are the same and the right sides differ, so there is no solution."),
           ("y", 1): ("$y \\ge 0$ бол хоёр тэгшитгэлийн зүүн тал ижил, баруун тал өөр тул шийдгүй.", "If $y \\ge 0$, the left sides are the same and the right sides differ, so there is no solution."),
           ("x", 2): ("$x \\ge 0$ бол $x + y = 9$. Хасвал $x = -12$ гарч, нөхцөлд харшилна.", "If $x \\ge 0$, then $x + y = 9$. Subtracting gives $x = -12$, a contradiction.")}[v, m]
    neg = f.replace("|x| + y", "-x + y").replace("x + |y|", "x - y")
    other = (-s[0], s[1]) if v == "x" else (s[0], -s[1])
    return P(f"Системийг бодоорой: ${two(e, f)}$", f"Solve the system: ${two(e, f)}$",
             pp(s), [(pp(other), "one-equation", ("Энэ хос зөвхөн модультай тэгшитгэлийг хангана.", "This pair satisfies only the equation with the absolute value.")), (("шийдгүй", "no solution"), "arith", (f"${v} < 0$ тохиолдлыг авч үзээгүй байна.", f"The case ${v} < 0$ was not considered.")), *pw(s)],
             (f"{pos[0]} ${v} < 0$ бол ${neg}$. Үүнийг ${e}$ тэгшитгэлтэй хамт бодвол {pp(s)}.", f"{pos[1]} If ${v} < 0$, then ${neg}$. Solving this with ${e}$ gives {pp(s)}."),
             (f"${v} \\ge 0$ ба ${v} < 0$ тохиолдлыг тусад нь бодоорой.", f"Treat the cases ${v} \\ge 0$ and ${v} < 0$ separately."), [J(e), J(f), f"{s[0] if v == 'x' else s[1]} < 0"])


PARTS = [A, B, C, D_, E, G_, G, H, X]
