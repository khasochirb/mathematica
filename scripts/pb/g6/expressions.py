# -*- coding: utf-8 -*-
"""Grade 6 · Expressions and equations.

Skill: use powers and the order of operations, write and evaluate expressions
with letters, rewrite them in equal forms and solve one-step equations.
What goes wrong: 2^4 is read as 2 times 4, everything is worked left to right,
"5 less than n" is written 5 - n, only the first term in a bracket is
multiplied, 5x + 3 becomes 8x, and an equation is undone with the same
operation instead of the opposite one.
Can do it: turns a story, a table or a drawing into an expression or a one-step
equation, works it out in the right order and checks the result by substituting.
"""
from bank_kit import big, cube_fig, F, geo_fig, P, Part, polygon, seg, table, W, WHY

UNIT, PREFIX = "expressions-and-equations", "g6-ex"
TITLE = ("Илэрхийлэл ба тэгшитгэл", "Expressions and Equations")
BLURB = ("Зэрэг, үйлдлийн дараалал, үсэгт илэрхийлэл бичих ба утгыг нь олох, тэнцүү илэрхийлэл, нэг алхамт тэгшитгэл.",
         "Powers, the order of operations, writing and evaluating expressions, equal expressions and one-step equations.")
MASTERY = {
    "skill": ("Үсэгт илэрхийлэл зохиож, утгыг нь зөв дарааллаар олж, нэг алхамт тэгшитгэлийг бодож шалгана.",
              "Write expressions with letters, evaluate them in the right order, and solve and check one-step equations."),
    "mistakes": [
        ("Зэргийн суурийг илтгэгчээр үржүүлэх.", "Multiplying the base by the exponent."),
        ("Үйлдлийн дарааллыг харгалзахгүй зүүнээс баруун тийш бодох.", "Working from left to right whatever the operations are."),
        ("«$n$-ээс $5$-аар бага» гэснийг $5 - n$ гэж бичих.", "Writing “$5$ less than $n$” as $5 - n$."),
        ("Хаалт нээхдээ зөвхөн эхний гишүүнийг үржүүлэх.", "Multiplying only the first term when opening a bracket."),
        ("Төсөөтэй биш гишүүдийг нэгтгэх.", "Combining terms that are not alike."),
        ("Тэгшитгэлийг урвуу биш, ижил үйлдлээр бодох.", "Undoing an equation with the same operation instead of the opposite one."),
    ],
    "canDo": ("Өгүүлбэр, хүснэгт, зургаас илэрхийлэл эсвэл тэгшитгэл зохиож, бодоод, орлуулж шалгана.",
              "Turn a story, table or drawing into an expression or equation, work it out and check it by substituting."),
}
WHY.update({
    "base-times-exponent": ("Суурийг илтгэгчээр үржүүлжээ. Илтгэгч нь хэдэн удаа үржүүлэхийг заана.", "The base was multiplied by the exponent. The exponent says how many times to multiply."),
    "base-exponent-swapped": ("Суурь ба илтгэгчийн байрыг сольжээ.", "The base and the exponent are swapped."),
    "one-factor-off": ("Үржигдэхүүний тоог нэгээр андуурчээ.", "The number of factors is one off."),
    "left-to-right": ("Үйлдлийн дарааллыг харгалзаагүй байна.", "The order of operations was not followed."),
    "wrong-operation": ("Энд өөр үйлдэл хэрэгтэй.", "A different operation is needed here."),
    "same-operation": ("Урвуу үйлдлийг хийх ёстой.", "The opposite operation is needed."),
    "order-reversed": ("Хасах, хуваах үед тоонуудын байр чухал.", "In subtraction and division the order of the numbers matters."),
    "first-term-only": ("Хаалтан доторх гишүүн бүрийг үржүүлнэ.", "Every term in the bracket is multiplied."),
    "unlike-combined": ("Төсөөтэй биш гишүүдийг нэгтгэж болохгүй.", "Terms that are not alike cannot be combined."),
    "bracket-missing": ("Эхлээд хийх үйлдлийг хаалтад бичих ёстой.", "The operation done first has to be in a bracket."),
    "digits-joined": ("$3n$ гэдэг нь $3$ ба $n$-ийн үржвэр, цифр залгасан тоо биш.", "$3n$ means $3$ times $n$, not digits written side by side."),
    "square-everything": ("Зэрэг нь зөвхөн дэргэдээ байгаа суурьт хамаарна.", "The exponent belongs only to the base next to it."),
    "term-missed": ("Нэг хэсгийг орхижээ.", "One part is left out."),
    "term-doubled": ("Нэг хэсгийг илүү тоолжээ.", "One part is counted too often."),
    "sign-changed": ("Нэмэх, хасах тэмдгийг сольжээ.", "Plus and minus are swapped."),
    "one-step-only": ("Энэ бол завсрын үр дүн. Бас нэг алхам үлджээ.", "That is a middle result. One more step is left."),
    "wrong-part": ("Асуусан зүйл энэ биш.", "This is not what was asked."),
    "arith": ("Тооцоогоо дахин шалгаарай.", "Check the calculation again."),
    "off-by-one": ("Нэгээр зөрүүтэй байна.", "It is one out."),
    "constant-for-coefficient": ("Энэ тоо $x$-ийн өмнөх тоо биш.", "This is not the number in front of the letter."),
})


def m(s):
    return f"${s}$"


def same(s):
    return (s, s)


def joined(a, x):
    """Why ax with x = 5 is not the digits a and 5 side by side."""
    return (f"${a}{x}$ гэдэг нь ${a}$ ба ${x}$-{'гийн' if x == 'a' else 'ийн'} үржвэр, цифр залгасан тоо биш.", f"${a}{x}$ means ${a}$ times ${x}$, not digits written side by side.")


def lin1(a, x, b=0):
    """ax + b with a > 0."""
    t = (x if a == 1 else f"{a}{x}")
    return t if b == 0 else f"{t} {'+' if b > 0 else '-'} {abs(b)}"


# ------------------------------------------------------------- figures
def row(parts, total=None, h=1.3):
    """A bar made of boxes [(width, label)], the total marked above it."""
    pts, objs, x = {}, [], 0
    for i, (w, lab) in enumerate(parts):
        pts.update({f"a{i}": (x, 0), f"b{i}": (x + w, 0), f"c{i}": (x + w, h), f"d{i}": (x, h), f"s{i}": (x + w / 2 - .06, h), f"t{i}": (x + w / 2 + .06, h)})
        objs += [polygon(f"a{i}", f"b{i}", f"c{i}", f"d{i}"), seg(f"s{i}", f"t{i}", lab)]
        x += w
    top = h + .8
    pts.update({"p": (0, top), "q": (x, top), "p1": (0, top - .25), "p2": (0, top + .25), "q1": (x, top - .25), "q2": (x, top + .25)})
    pts.update({f"w{j}": (x / 2, top) for j in range(8 * len(parts))})  # keeps the labels inside the boxes
    if total:
        objs += [seg("p", "q", total), seg("p1", "p2"), seg("q1", "q2")]
    return geo_fig(pts, objs, height=110)


def balance(left, right):
    """A level balance: labelled boxes on each side of the beam."""
    b, pts, objs = 1.3, {"L": (-6.3, 0), "R": (6.3, 0), "o": (0, 0), "f": (-.8, -1.4), "g": (.8, -1.4)}, []
    for s, boxes in ((-1, left), (1, right)):
        x = s * 3.3 - len(boxes) * (b + .15) / 2
        for i, lab in enumerate(boxes):
            k = f"{'l' if s < 0 else 'r'}{i}"
            pts.update({k + "a": (x, 0), k + "b": (x + b, 0), k + "c": (x + b, b), k + "d": (x, b), k + "s": (x + b / 2 - .05, 0), k + "t": (x + b / 2 + .05, 0)})
            objs += [polygon(k + "a", k + "b", k + "c", k + "d"), seg(k + "s", k + "t", lab)]
            x += b + .15
    pts.update({f"w{j}": (0, -1.4) for j in range(3 * (len(left) + len(right)))})
    return geo_fig(pts, [seg("L", "R"), polygon("o", "f", "g", fill=True), *objs], height=120)


def rect(w, h, bottom=None, side=None, cut=None, height=130):
    """A rectangle; cut=(x, label): a split into two rectangles with its own labels below."""
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h)}
    objs = [seg("b", "c"), seg("c", "d"), seg("d", "a", side)]
    if cut:
        pts.update({"e": (cut[0], 0), "f": (cut[0], h)})
        objs += [seg("a", "e", bottom), seg("e", "b", cut[1]), seg("e", "f")]
    else:
        objs.append(seg("a", "b", bottom))
    return geo_fig(pts, objs, height=height)


def cells(cs, shaded=(), height=150):
    """Unit squares at the given corners; the shaded ones are filled."""
    pts, objs = {}, []
    for i, (x, y) in enumerate(cs):
        pts.update({f"{i}a": (x, y), f"{i}b": (x + 1, y), f"{i}c": (x + 1, y + 1), f"{i}d": (x, y + 1)})
        objs.append(polygon(f"{i}a", f"{i}b", f"{i}c", f"{i}d", **({"fill": True} if (x, y) in shaded else {})))
    return geo_fig(pts, objs, height=height)


def sticks(shape, up=3):
    """Stages 1..up of a row of joined squares (4) or triangles (3) made of sticks, numbered underneath."""
    pts, objs, x = {}, [], 0
    H = 1.6 if shape == 4 else 1.4

    def line(a, b, lab=None):
        i = len(objs)
        pts[f"{i}p"], pts[f"{i}q"] = a, b
        objs.append(seg(f"{i}p", f"{i}q", lab))
    for n in range(1, up + 1):
        x0 = x
        if shape == 4:
            line((x, 0), (x, H))
            for _ in range(n):
                line((x, 0), (x + H, 0)), line((x + H, 0), (x + H, H)), line((x, H), (x + H, H))
                x += H
        else:
            top = [(x + H * .575 * j, 0 if j % 2 == 0 else H) for j in range(n + 2)]
            line(top[0], top[1])
            for j in range(2, n + 2):
                line(top[j - 2], top[j]), line(top[j - 1], top[j])
            x = top[-1][0]
        c = (x0 + x) / 2
        line((c - .04, 0), (c + .04, 0), str(n))
        x += 1.5
    return geo_fig(pts, objs, height=110)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Зэрэг", "Powers"),
         ("Илтгэгч нь суурийг хэдэн удаа үржүүлэхийг заана.", "The exponent says how many times the base is used as a factor."),
         ("Зэргийн утгыг олох, үржвэрийг зэргээр бичих, зэргүүдийг жиших.", "Find the value of a power, write a product as a power and compare powers."),
         ("$2^4 = 2 \\cdot 2 \\cdot 2 \\cdot 2$. Суурийг илтгэгчээр үржүүлэхгүй.", "$2^4 = 2 \\cdot 2 \\cdot 2 \\cdot 2$. The base is not multiplied by the exponent."))


@A.kind("direct", 1, [(2, 5), (3, 4), (10, 3)])
def _(a, n):
    v = a ** n
    return P(f"${a}^{n}$ зэргийн утгыг олоорой.", f"Find the value of ${a}^{n}$.", m(v),
             [(m(a * n), "base-times-exponent"), (m(n ** a), "base-exponent-swapped") if n ** a < 9999 else (m(a ** (n + 1)), "one-factor-off"), (m(a ** (n - 1)), "one-factor-off"), (m(a ** (n + 1)), "one-factor-off")],
             same(f"${a}^{n} = {' \\cdot '.join([str(a)] * n)} = {v}$."), (f"{W(a, 'acc')} хэдэн удаа үржүүлэх вэ?", f"How many times is ${a}$ used as a factor?"), [f"Eq({a}**{n}, {v})"])


@A.kind("direct", 1, [((4, 5), None), ((2, 3), (5, 2)), ((7, 2), (10, 4))])
def _(p, q):
    ps = [p] + ([q] if q else [])
    e = " \\cdot ".join(str(a) for a, n in ps for _ in range(n))
    w = lambda f: m(" \\cdot ".join(f(a, n) for a, n in ps))
    v = 1
    for a, n in ps:
        v *= a ** n
    return P(f"${e}$ үржвэрийг зэрэг ашиглан бичээрэй. Утгыг нь олох хэрэггүй.", f"Write ${e}$ using exponents. Do not work it out.", w(lambda a, n: f"{a}^{n}"),
             [(w(lambda a, n: f"{n}^{a}" if a < 10 else f"{n}^{{{a}}}"), "base-exponent-swapped"), (w(lambda a, n: f"{a}^{n+1}"), "one-factor-off"), (m(" + ".join(f"{a}^{n}" for a, n in ps)) if q else m(f"{p[0]} \\cdot {p[1]}"), "wrong-operation" if q else "base-times-exponent")],
             ("; ".join(f"${a}$ нь ${n}$ удаа" for a, n in ps) + f" үржигдсэн: {w(lambda a, n: f'{a}^{n}')}.", "; ".join(f"${a}$ is used ${n}$ times" for a, n in ps) + f": {w(lambda a, n: f'{a}^{n}')}."),
             ("Ижил үржигдэхүүн бүрийг тоолоорой.", "Count how many times each factor appears."), [f"Eq({e.replace(' \\cdot ', '*')}, {'*'.join(f'{a}**{n}' for a, n in ps)})", f"Eq({v}, {'*'.join(f'{a}**{n}' for a, n in ps)})"])


@A.kind("reverse", 2, [("\\square^3 = 64", 4, "4**3", 64, 3), ("2^{\\square} = 32", 5, "2**5", 32, 2), ("\\square^2 = 121", 11, "11**2", 121, 2)])
def _(t, v, ck, r, k):
    return P(f"${t}$. Хоосон нүдэнд ямар натурал тоо байх вэ?", f"${t}$. What natural number goes in the box?", m(v),
             [(m(r // k if r % k == 0 else (r - 1) // k), "base-times-exponent"), (m(v + 1), "one-factor-off"), (m(v - 1), "one-factor-off"), (m(r - k), "wrong-operation")],
             same(f"${t.replace('\\square', '{%d}' % v if '^{' in t else str(v))}$."), ("Жижиг тоонуудаас эхэлж туршиж үзээрэй.", "Try small numbers first."), [f"Eq({ck}, {r})"])


@A.kind("figure", 2, [(4,), (5,), (3,)])
def _(a):
    v = a ** 3
    return P(f"Зурагт кубийн ирмэгийг тэмдэглэжээ. Кубийг дүүргэхэд $1$ см ирмэгтэй хэдэн шоо орох вэ?", f"The edge of the cube is marked. How many small cubes with edge $1$ cm fill it?", m(v),
             [(m(a * 3), "base-times-exponent"), (m(a * a), "one-step-only", ("Энэ бол зөвхөн нэг үеийн шооны тоо.", "That is only one layer of cubes.")), (m(6 * a * a), "wrong-part", ("Энэ нь гадаргуугийн талбай. Дотор нь орох шоог тоолно.", "That is the surface area. Count the cubes inside.")), (m(a ** 3 + a), "arith")],
             (f"Нэг үед ${a} \\cdot {a} = {a*a}$ шоо, нийт ${a}$ үе: ${a}^3 = {v}$.", f"One layer has ${a} \\cdot {a} = {a*a}$ cubes and there are ${a}$ layers: ${a}^3 = {v}$."),
             ("Эхлээд нэг үед хэдэн шоо багтахыг олоорой.", "First find how many cubes make one layer."), [f"Eq({a}*{a}*{a}, {v})"], fig=(cube_fig(f"{a} см"), cube_fig(f"{a} cm")))


@A.kind("compare", 2, [(2, 5, 5, 2), (4, 3, 3, 4), (2, 4, 4, 2)])
def _(a, n, b, k):
    u, v = a ** n, b ** k
    s = "<" if u < v else ">" if u > v else "="
    w = {"<": "base-exponent-swapped", ">": "base-exponent-swapped", "=": "base-times-exponent"}
    why = {"=": ("Суурь ба илтгэгчийг солиход утга ихэвчлэн өөрчлөгдөнө. Хоёуланг нь бодоорой.", "Swapping base and exponent usually changes the value. Work out both.")}
    return P(f"$<$, $>$, $=$ тэмдгийн аль нь тохирох вэ? ${a}^{n}\\ \\square\\ {b}^{k}$", f"Which of $<$, $>$, $=$ goes in the box? ${a}^{n}\\ \\square\\ {b}^{k}$", m(s),
             [(m(t), w[t], why.get(t, ("Хоёр зэргийн утгыг олж жишээрэй.", "Find the value of both powers and compare."))) for t in "<>=" if t != s] + [(("жишиж болохгүй", "they cannot be compared"), "arith", ("Утгыг нь олбол жишиж болно.", "Once worked out, they can be compared."))],
             (f"${a}^{n} = {u}$, ${b}^{k} = {v}$ тул " + ("хоёр зэрэг тэнцүү." if u == v else f"${u} {s} {v}$."), f"${a}^{n} = {u}$ and ${b}^{k} = {v}$, so " + ("the two powers are equal." if u == v else f"${u} {s} {v}$.")), ("Зэрэг бүрийг үржвэр болгож бичээрэй.", "Write each power as a product."), [f"{'Eq(' + str(a) + '**' + str(n) + ', ' + str(b) + '**' + str(k) + ')' if s == '=' else f'{a}**{n} {s} {b}**{k}'}"])


STO = [("Цаасыг хагаслан нугална. Нугалах бүрд давхарга нь $2$ дахин олширно.", "A sheet of paper is folded in half again and again. Each fold makes $2$ times as many layers.", ("Нугалсан удаа", "Folds"), ("Давхарга", "Layers"), ("Хэд нугалсны дараа", "After how many folds are there"), "давхарга болох вэ?", "layers?", 2, 6),
       ("Туузыг $3$ тэнцүү хэсэгт хайчилна. Дараа нь хэсэг бүрийг дахин $3$ тэнцүү хэсэгт хайчилна. Ингэж үргэлжлүүлнэ.", "A ribbon is cut into $3$ equal pieces. Then every piece is cut into $3$ equal pieces again, and so on.", ("Алхам", "Step"), ("Хэсэг", "Pieces"), ("Хэд дэх алхмын дараа", "After which step are there"), "хэсэг болох вэ?", "pieces?", 3, 5),
       ("Нэг хүн мэдээг $4$ хүнд дамжуулна. Хүлээн авсан хүн бүр дараагийн цагт өөр $4$ хүнд дамжуулна.", "One person passes a message to $4$ people. In the next hour each of them passes it to $4$ new people, and so on.", ("Цаг", "Hour"), ("Шинээр мэдсэн хүн", "New people told"), ("Хэд дэх цагт шинээр мэдсэн хүн", "In which hour is the number of new people told"), "болох вэ?", "?", 4, 5)]


@A.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    mn, en, h, r, q, qm, qe, a, n = STO[i]
    v = a ** n
    t = [table([h[k], "$1$", "$2$", "$3$"], [[r[k], *[m(a ** j) for j in (1, 2, 3)]]]) for k in (0, 1)]
    return P(f"{mn}{t[0]}{q[0]} ${v}$ {qm}", f"{en}{t[1]}{q[1]} ${v}$ {qe}".replace("$ ?", "$?"), m(n),
             [(m(v // a), "wrong-operation", (f"Хуваах биш, {W(a, 'acc')} хэдэн удаа үржүүлснийг олно.", f"Do not divide. Find how many times ${a}$ is multiplied.")), (m(n - 1), "off-by-one"), (m(n + 1), "off-by-one")],
             (f"Тоо бүр ${a}$-ийн зэрэг: ${a}^{n} = {v}$, иймд ${n}$.".replace(f"${a}$-ийн", W(a, "gen")), f"Every number is a power of ${a}$: ${a}^{n} = {v}$, so the answer is ${n}$."),
             ("Хүснэгтийг цааш үргэлжлүүлээрэй.", "Continue the table."), [f"Eq({a}**{n}, {v})"])


@A.kind("open", 3, [(64, (2, 4, 8), (6, 3, 2)), (81, (3, 9, 81), (4, 2, 1)), (256, (2, 4, 16), (8, 4, 2))])
def _(v, bs, es):
    t = ", ".join(f"${v} = {b}^{{\\square}}$" for b in bs)
    o = lambda xs: m(",\\ ".join(map(str, xs)))
    return P(f"Нэг тоог гурван янзаар зэрэг болгож бичжээ: {t}. Илтгэгчүүдийг дарааллаар нь бичээрэй.", f"One number is written as a power in three ways: {t}. Write the exponents in order.", o(es),
             [(o([v // b for b in bs]), "base-times-exponent"), (o([es[0], es[1] + 1, es[2]]), "one-factor-off"), (o([es[0] - 1, es[1], es[2] + 1]), "one-factor-off")],
             (", ".join(f"${b}^{e} = {v}$" for b, e in zip(bs, es)) + ".", ", ".join(f"${b}^{e} = {v}$" for b, e in zip(bs, es)) + "."), (f"{W(bs[0], 'acc')} хэдэн удаа үржүүлбэл ${v}$ гарах вэ?", f"How many times must ${bs[0]}$ be multiplied to give ${v}$?"), [f"Eq({b}**{e}, {v})" for b, e in zip(bs, es)])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Үйлдлийн дараалал", "The order of operations"),
         ("Хаалт, зэрэг, үржүүлэх ба хуваах, эцэст нь нэмэх ба хасах.", "Brackets, powers, multiply and divide, then add and subtract."),
         ("Олон үйлдэлтэй илэрхийллийн утгыг зөв дарааллаар олох.", "Work out expressions with several operations in the right order."),
         ("Үржүүлэх, хуваахыг зүүнээс баруун тийш хийнэ. Нэмэх, хасахыг ч мөн адил.", "Multiply and divide from left to right. Do the same for adding and subtracting."))


@B.kind("direct", 1, [("20 - 3 \\cdot 4", 8, 68, 13), ("7 + 18 \\div 3", 13, "\\frac{25}{3}", 10), ("5 \\cdot 6 - 4 \\cdot 2", 22, 52, 20)])
def _(e, v, w1, w2):
    ck = e.replace("\\cdot", "*").replace("\\div", "/")
    st = {8: "20 - 3 \\cdot 4 = 20 - 12 = 8", 13: "7 + 18 \\div 3 = 7 + 6 = 13", 22: "5 \\cdot 6 - 4 \\cdot 2 = 30 - 8 = 22"}[v]
    return P(f"${e}$ илэрхийллийн утгыг олоорой.", f"Work out ${e}$.", m(v), [(m(w1), "left-to-right"), (m(w2), "arith"), (m(v + 2), "arith"), (m(v + 10), "arith")],
             same(f"${st}$."), ("Үржүүлэх, хуваахыг эхэлж хийнэ.", "Multiply and divide first."), [f"Eq({ck}, {v})"])


@B.kind("direct", 1, [("24 \\div 4 \\cdot 3", 18, 2, "6 \\cdot 3"), ("40 - 12 + 5", 33, 23, "28 + 5"), ("60 \\div 6 \\div 2", 5, 20, "10 \\div 2")])
def _(e, v, w, mid):
    ck = e.replace("\\cdot", "*").replace("\\div", "/")
    return P(f"${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$.", m(v), [(m(w), "left-to-right", ("Ижил зэрэглэлийн үйлдлийг зүүнээс баруун тийш дарааллаар нь хийнэ.", "Operations of equal rank are done in order from left to right.")), (m(v + 1), "arith"), (m(v * 2), "arith"), (m(v - 1), "arith")],
             (f"Зүүнээс эхэлнэ: ${e} = {mid} = {v}$.", f"Start from the left: ${e} = {mid} = {v}$."), ("Энд хоёр үйлдэл ижил зэрэглэлтэй. Аль нь түрүүнд бичигдсэн бэ?", "The two operations have the same rank. Which one comes first?"), [f"Eq({ck}, {v})"])


@B.kind("multi-step", 2, [((7, 3), 2, 5, 26, "+", 2), ((9, 4), 3, 6, 7, "-", 2), ((6, 4), 5, 4, 28, "+", 3)])
def _(d, a, b, v, s, n):
    p, q = d
    k = p - q
    e = f"({p} - {q})^{n} {s} {a} \\cdot {b}"
    sg = 1 if s == "+" else -1
    return P(f"${e}$ илэрхийллийн утгыг олоорой.", f"Work out ${e}$.", m(v),
             [(m(k * n + sg * a * b) if k * n + sg * a * b > 0 else m(k ** n + sg * (a + b)), "base-times-exponent" if k * n + sg * a * b > 0 else "wrong-operation"), (m((k ** n + sg * a) * b), "left-to-right"), (m(abs(p ** n - q ** n + sg * a * b)), "square-everything", ("Эхлээд хаалтыг бодож, гарсан тоог зэрэгт дэвшүүлнэ.", "Work out the bracket first, then raise the result to the power.")), (m(k ** n), "term-missed")],
             same(f"${e} = {k}^{n} {s} {a*b} = {k**n} {s} {a*b} = {v}$."), ("Хаалт, дараа нь зэрэг, дараа нь үржүүлэх.", "Bracket, then power, then multiply."), [f"Eq(({p}-{q})**{n} {s} {a}*{b}, {v})"])


@B.kind("open", 2, [("3 + 5 \\cdot 2", 16, "(3 + 5) \\cdot 2", ["3 + (5 \\cdot 2)", "(3 + 5 \\cdot 2)", "3 + 5 \\cdot (2)"]), ("30 - 12 \\div 6", 3, "(30 - 12) \\div 6", ["30 - (12 \\div 6)", "(30 - 12 \\div 6)", "(30) - 12 \\div 6"]), ("4 \\cdot 9 - 2 + 1", 29, "4 \\cdot (9 - 2) + 1", ["(4 \\cdot 9) - 2 + 1", "4 \\cdot (9 - 2 + 1)", "4 \\cdot 9 - (2 + 1)"])])
def _(e, v, good, bad):
    c = lambda s: s.replace("\\cdot", "*").replace("\\div", "/")
    return P(f"${e} = {v}$ тэнцэтгэл үнэн болохоор нэг хос хаалт тавьж, зүүн талыг дахин бичээрэй.", f"Put in one pair of brackets to make ${e} = {v}$ true. Write the left side again.", m(good),
             [(m(b), "bracket-missing", (f"Ингэвэл утга нь ${eval(c(b)):g}$ болно.", f"This gives ${eval(c(b)):g}$.")) for b in bad],
             same(f"${good} = {v}$."), ("Аль үйлдлийг эхэлж хийвэл энэ тоо гарах вэ?", "Which operation has to be done first to get this number?"), [f"Eq({c(good)}, {v})", f"Ne({c(e)}, {v})"])


@B.kind("reverse", 2, [("18", "3", "+ 4", 10, "\\div"), ("15 -", "6 \\square 2", "", 3, "\\cdot"), ("4 \\cdot 5", "8", "", 12, "-")])
def _(a, b, c, v, s):
    e = f"{a} {b} {c}".strip() if "square" in b else f"{a}\\ \\square\\ {b} {c}".strip()
    e = e.replace(" \\square ", "\\ \\square\\ ")
    f = lambda o: e.replace("\\ \\square\\ ", f" {o} ")
    pick = [o for o in ("+", "-", "\\cdot", "\\div") if o != s]
    val = lambda o: eval(f(o).replace("\\cdot", "*").replace("\\div", "/"))
    return P(f"${e} = {v}$. Хоосон нүдэнд тохирох үйлдлийн тэмдгийг тавьж, зүүн талыг бүтнээр нь бичээрэй.", f"${e} = {v}$. Put the right operation sign in the box and write the whole left side.", m(f(s)),
             [(m(f(o)), "wrong-operation", (f"Ингэвэл ${val(o):g}$ гарна.", f"This gives ${val(o):g}$.")) for o in pick],
             same(f"${f(s)} = {v}$."), ("Дөрвөн үйлдлийг ээлжлэн туршиж үзээрэй.", "Try the four operations in turn."), [f"Eq({f(s).replace('\\cdot', '*').replace('\\div', '/')}, {v})"])


SHOP = [("Дэвтэр", "Notebook"), ("Харандаа", "Pencil"), ("Баллуур", "Eraser")]


@B.kind("figure", 2, [((1500, 600, 800), 2, 5, 10000), ((1800, 500, 700), 4, 3, 10000), ((1200, 700, 900), 6, 4, 20000)])
def _(pr, a, b, paid):
    c = a * pr[0] + b * pr[1]
    v = paid - c
    t = [table([("Бараа", "Item")[k], ("Үнэ (төгрөг)", "Price (tugriks)")[k]], [[SHOP[i][k], m(pr[i])] for i in range(3)]) for k in (0, 1)]
    T = lambda x: (f"${big(x)}$ төгрөг", f"${big(x)}$ tugriks")
    return P(f"Дэлгүүрийн үнийг хүснэгтэд өгөв.{t[0]}Анударь ${a}$ дэвтэр, ${b}$ харандаа авч, ${big(paid)}$ төгрөг өгөв. Хариулт хэдэн төгрөг вэ?", f"The table shows the prices in a shop.{t[1]}Anudari buys ${a}$ notebooks and ${b}$ pencils and pays with ${big(paid)}$ tugriks. How much change does she get?", T(v),
             [(T(c), "wrong-part", ("Энэ нь нийт үнэ. Хариулт мөнгийг олно.", "That is the total price. Find the change.")), (T(paid - a * pr[0]), "term-missed"), (T(paid - pr[0] - pr[1]), "term-missed", ("Тоо ширхгээр нь үржүүлээгүй байна.", "The prices were not multiplied by the numbers bought.")), (T(paid - b * pr[1]), "term-missed")],
             same(f"${big(paid)} - ({a} \\cdot {pr[0]} + {b} \\cdot {pr[1]}) = {big(paid)} - {big(c)} = {big(v)}$."), ("Худалдан авалтын нийт үнийг хаалтад бичээрэй.", "Put the total price in a bracket."), [f"Eq({paid} - ({a}*{pr[0]} + {b}*{pr[1]}), {v})"])


@B.kind("compare", 3, [("(2 + 3)^2", "2^2 + 3^2", 25, 13), ("(10 - 6)^2", "10 - 6 \\div 2", 16, 7), ("3 \\cdot 4^2", "(3 + 4)^2 - 9", 48, 40)])
def _(e, f, u, v):
    d = u - v
    py = lambda s: s.replace("^", "**").replace("\\cdot", "*").replace("\\div", "/")
    return P(f"${e}$ нь ${f}$ илэрхийллээс хэдээр их вэ?", f"How much larger is ${e}$ than ${f}$?", m(d),
             [(m(0), "square-everything", ("Хоёр илэрхийллийн утга өөр.", "The two expressions do not have the same value.")), (m(u), "one-step-only"), (m(v), "one-step-only"), (m(d + 2), "arith")],
             (f"${e} = {u}$, ${f} = {v}$. Ялгавар нь ${u} - {v} = {d}$.", f"${e} = {u}$ and ${f} = {v}$. The difference is ${u} - {v} = {d}$."), ("Хоёуланг нь тусад нь бодоорой.", "Work out each one separately."), [f"Eq(({py(e)}) - ({py(f)}), {d})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: илэрхийллийг унших", "Drill: reading an expression"),
         ("Зөвхөн асуусан зүйлийг бичнэ. Бүтэн бодох хэрэггүй.", "Write only what is asked. Do not work everything out."),
         ("Эхний үйлдэл, гишүүн, коэффициент, урвуу үйлдлийг таних.", "Spot the first operation, the terms, the coefficient and the opposite operation."),
         ("Коэффициент нь үсгийн өмнөх тоо. Гишүүдийг нэмэх, хасах тэмдэг тусгаарлана.", "A coefficient is the number in front of a letter. Plus and minus signs separate the terms."))


@C.kind("stripped-drill", 1, [("30 - 12 \\div 3 \\cdot 2", "12 \\div 3", ["30 - 12", "3 \\cdot 2", "30 \\div 3"]), ("8 + 2 \\cdot (9 - 4)", "9 - 4", ["8 + 2", "2 \\cdot 9", "2 \\cdot 4"]), ("5 + 6 \\cdot 2^3", "2^3", ["5 + 6", "6 \\cdot 2", "6 \\cdot 3"])])
def _(e, g, bad):
    f = lambda s: s.replace("^", "**").replace("\\cdot", "*").replace("\\div", "/")
    v = {"12 \\div 3": 22, "9 - 4": 18, "2^3": 53}[g]
    return P(f"${e}$ илэрхийллийг бодоход хамгийн түрүүнд хийх үйлдлийг тоотой нь бичээрэй. Жишээ нь $2 + 5$.", f"Write the operation that is done first in ${e}$, with its numbers. For example, $2 + 5$.", m(g), [(m(b), "left-to-right") for b in bad],
             (f"Дараалал: хаалт, зэрэг, үржүүлэх ба хуваах, нэмэх ба хасах. Эхлээд ${g}$.", f"The order is brackets, powers, multiply and divide, add and subtract. So ${g}$ comes first."), ("Хаалт, зэрэг байна уу?", "Is there a bracket or a power?"), [f"Eq({f(e)}, {v})", f"Eq({f(e.replace(g, str(int(eval(f(g))))))}, {v})"])


@C.kind("stripped-drill", 1, [(("$7m + 4 + n$ илэрхийлэлд хэдэн гишүүн байна вэ?", "How many terms does $7m + 4 + n$ have?"), 3, [(2, "term-missed"), (7, "wrong-part"), (4, "wrong-part")], ("Гишүүд нь $7m$, $4$, $n$.", "The terms are $7m$, $4$ and $n$."), "Eq(len(Add.make_args(7*m + 4 + n)), 3)"),
                              (("$9 + y$ илэрхийлэлд $y$-ийн коэффициент хэд вэ?", "What is the coefficient of $y$ in $9 + y$?"), 1, [(0, "arith", ("$y$ нь $1 \\cdot y$ гэсэн үг.", "$y$ means $1 \\cdot y$.")), (9, "constant-for-coefficient", ("$9$ нь тусдаа гишүүн.", "$9$ is a separate term.")), (10, "unlike-combined")], ("$y = 1 \\cdot y$ тул коэффициент нь $1$.", "$y = 1 \\cdot y$, so the coefficient is $1$."), "Eq((9 + 6) - (9 + 5), 1)"),
                              (("$3a + 8 + 5b$ илэрхийлэлд $b$-гийн коэффициент хэд вэ?", "What is the coefficient of $b$ in $3a + 8 + 5b$?"), 5, [(3, "constant-for-coefficient", ("$3$ нь $a$-гийн коэффициент.", "$3$ is the coefficient of $a$.")), (8, "constant-for-coefficient", ("$8$ нь үсэггүй гишүүн.", "$8$ is the term without a letter.")), (13, "unlike-combined")], ("$b$-гийн өмнө $5$ байна.", "The number in front of $b$ is $5$."), "Eq((3*2 + 8 + 5*4) - (3*2 + 8 + 5*3), 5)")])
def _(q, v, bad, why, ck):
    return P(*q, m(v), [(m(b[0]), *b[1:]) for b in bad], why, ("Илэрхийллийг $+$ тэмдгээр нь хэсэгчилж хараарай.", "Split the expression at the $+$ signs."), [ck])


@C.kind("stripped-drill", 1, [(5, "a", 2, 3), (4, "k", 7, 6), (9, "t", 1, 2)])
def _(a, x, b, v):
    g = f"{a} \\cdot {v} + {b}"
    s = {"a": "a = 3$ утгыг", "k": "k = 6$ утгыг", "t": "t = 2$ утгыг"}[x]
    return P(f"${a}{x} + {b}$ илэрхийлэлд ${s} орлуулсан мөрийг үржүүлэх тэмдэгтэй нь бичээрэй. Утгыг нь олох хэрэггүй.", f"Substitute ${x} = {v}$ into ${a}{x} + {b}$ and write the line you get, with the multiplication sign. Do not work it out.", m(g),
             [(m(f"{a}{v} + {b}"), "digits-joined", (f"${a}{x}$ нь ${a} \\cdot {x}$ гэсэн үг.", f"${a}{x}$ means ${a} \\cdot {x}$.")), (m(f"{a} + {v} + {b}"), "wrong-operation"), (m(f"{a} \\cdot ({v} + {b})"), "bracket-missing", ("Анхны илэрхийлэлд хаалт байхгүй.", "There is no bracket in the expression."))],
             same(f"${a}{x} + {b} = {g}$."), ("Тоо ба үсгийн хооронд ямар үйлдэл нуугдсан бэ?", "What operation is hidden between the number and the letter?"), [f"Eq({a}*{v} + {b}, {a*v+b})", f"Ne({a}{v} + {b}, {a*v+b})"])


@C.kind("stripped-drill", 2, [("x - 8 = 15", ("$8$-ыг нэмнэ", "add $8$"), [(("$8$-ыг хасна", "subtract $8$"), "same-operation"), (("$15$-ыг хасна", "subtract $15$"), "wrong-part"), (("$8$-аар үржүүлнэ", "multiply by $8$"), "wrong-operation")], "Eq(15 + 8 - 8, 15)"),
                              ("7x = 63", ("$7$-д хуваана", "divide by $7$"), [(("$7$-г хасна", "subtract $7$"), "wrong-operation"), (("$7$-гоор үржүүлнэ", "multiply by $7$"), "same-operation"), (("$63$-т хуваана", "divide by $63$"), "wrong-part")], "Eq(7*(63/7), 63)"),
                              ("\\frac{x}{4} = 9", ("$4$-өөр үржүүлнэ", "multiply by $4$"), [(("$4$-т хуваана", "divide by $4$"), "same-operation"), (("$4$-ийг нэмнэ", "add $4$"), "wrong-operation"), (("$9$-д хуваана", "divide by $9$"), "wrong-part")], "Eq(9*4/4, 9)")])
def _(e, g, bad, ck):
    return P(f"${e}$ тэгшитгэлээс $x$-ийг олохын тулд хоёр талд ямар үйлдэл хийх вэ? «$5$-ыг хасна» гэдэг шиг хариулаарай. Бодох хэрэггүй.", f"What do you do to both sides of ${e}$ to find $x$? Answer in the form “subtract $5$”. Do not solve it.", g, bad,
             (f"$x$ дээр хийсэн үйлдлийг урвуугаар нь буцаана: {g[0]}.", f"Undo what was done to $x$: {g[1]}."), ("$x$ дээр ямар үйлдэл хийсэн байна вэ?", "What was done to $x$?"), [ck])


@C.kind("stripped-drill", 2, [(("$5(a + 2)$", "үржвэр", "product"), "a", "5*(4+2)", 30), (("$5a + 2$", "нийлбэр", "sum"), "a", "5*4+2", 22), (("$\\frac{a - 3}{4}$", "ногдвор", "quotient"), "a", "(11-3)/4", 2)])
def _(t, x, ck, v):
    e, mn, en = t
    o = [("нийлбэр", "sum"), ("ялгавар", "difference"), ("үржвэр", "product"), ("ногдвор", "quotient")]
    return P(f"{e} илэрхийлэлд хамгийн сүүлд хийх үйлдлийн үр дүнг юу гэж нэрлэх вэ? Нийлбэр, ялгавар, үржвэр, ногдвор гэсэн үгсийн нэгээр хариулаарай.", f"What is the result of the last operation in {e} called? Answer with one of the words sum, difference, product, quotient.", (mn, en),
             [(w, "left-to-right", ("Хамгийн сүүлд хийх үйлдлийг дахин хараарай.", "Look again at which operation comes last.")) for w in o if w != (mn, en)],
             (f"Илэрхийллийг бодоход сүүлчийн үйлдэл нь {'үржүүлэх' if en == 'product' else 'нэмэх' if en == 'sum' else 'хуваах'}, үр дүн нь {mn}.", f"The last operation is {'multiplying' if en == 'product' else 'adding' if en == 'sum' else 'dividing'}, so the result is a {en}."),
             ("$a$-гийн оронд тоо тавьж, үйлдлийн дарааллыг хараарай.", "Put a number in place of $a$ and follow the order."), [f"Eq({ck}, {v})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Илэрхийлэл зохиох", "Writing expressions"),
         ("Мэдэгдэхгүй тоог үсгээр тэмдэглэж, үйлдлээ дарааллаар нь бичнэ.", "Let a letter stand for the unknown number and write the operations in order."),
         ("Үг, зураг, хүснэгтээс үсэгт илэрхийлэл зохиох.", "Write an expression from words, a drawing or a table."),
         ("Эргэлзвэл үсгийн оронд тоо тавьж шалгаарай.", "If in doubt, try a number in place of the letter."))


@D.kind("direct", 1, [(0,), (1,), (2,)])
def _(i):
    q, g, bad, why, ck = [
        (("$n$ тооноос $8$-аар бага тоог илэрхийллээр бичээрэй.", "Write an expression for the number that is $8$ less than $n$."), "n - 8", [("8 - n", "order-reversed"), ("n + 8", "sign-changed"), ("8n", "wrong-operation")], "Жишээ нь $n = 20$ бол $20 - 8 = 12$.|For example, if $n = 20$ the number is $20 - 8 = 12$.", "Eq(20 - 8, 12)"),
        (("$30$ чихрийг $k$ хүүхдэд тэнцүү хуваав. Нэг хүүхдэд ноогдох чихрийн тоог бутархайгаар бичээрэй.", "$30$ sweets are shared equally among $k$ children. Write the number each child gets as a fraction."), "\\frac{30}{k}", [("\\frac{k}{30}", "order-reversed"), ("30 - k", "wrong-operation"), ("30k", "wrong-operation")], "Жишээ нь $k = 5$ бол $\\frac{30}{5} = 6$.|For example, if $k = 5$ each gets $\\frac{30}{5} = 6$.", "Eq(30/5, 6)"),
        (("$50$ хуудастай номын $p$ хуудсыг уншжээ. Үлдсэн хуудасны тоог илэрхийллээр бичээрэй.", "A book has $50$ pages and $p$ of them have been read. Write an expression for the number of pages left."), "50 - p", [("p - 50", "order-reversed"), ("50 + p", "sign-changed"), ("50p", "wrong-operation")], "Жишээ нь $p = 20$ бол $50 - 20 = 30$ хуудас үлдэнэ.|For example, if $p = 20$ then $50 - 20 = 30$ pages are left.", "Eq(50 - 20, 30)")][i]
    a, b = why.split("|")
    return P(*q, m(g), [(m(x), t) for x, t in bad], (f"${g}$. {a}", f"${g}$. {b}"), ("Үсгийн оронд танил тоо тавьж үзээрэй.", "Try a familiar number in place of the letter."), [ck])


@D.kind("direct", 1, [(0,), (1,), (2,)])
def _(i):
    q, g, bad, ck = [
        (("$n$ тоог $4$-өөр үржүүлээд, гарсан тооноос $7$-г хасав. Үр дүнг илэрхийллээр бичээрэй.", "A number $n$ is multiplied by $4$, then $7$ is subtracted. Write an expression for the result."), "4n - 7", [("7 - 4n", "order-reversed"), ("4(n - 7)", "bracket-missing", ("Хаалт тавибал хасах үйлдэл түрүүлнэ.", "With the bracket, the subtraction would come first.")), ("4n + 7", "sign-changed")], "Eq(4*5 - 7, 13)"),
        (("$n$ тоон дээр $5$-ыг нэмээд, гарсан тоог $3$-аар үржүүлэв. Үр дүнг илэрхийллээр бичээрэй.", "$5$ is added to a number $n$, then the result is multiplied by $3$. Write an expression for the result."), "3(n + 5)", [("3n + 5", "bracket-missing"), ("n + 15", "first-term-only"), ("5(n + 3)", "wrong-part", ("$5$ ба $3$-ын үүргийг сольжээ.", "The roles of $5$ and $3$ are swapped."))], "Eq(3*(2 + 5), 21)"),
        (("$n$ тоог квадрат зэрэгт дэвшүүлээд, гарсан тоон дээр $6$-г нэмэв. Үр дүнг илэрхийллээр бичээрэй.", "A number $n$ is squared, then $6$ is added. Write an expression for the result."), "n^2 + 6", [("(n + 6)^2", "bracket-missing", ("Хаалт тавибал нэмэх үйлдэл түрүүлнэ.", "With the bracket, the addition would come first.")), ("2n + 6", "base-times-exponent"), ("6n^2", "wrong-operation")], "Eq(3**2 + 6, 15)")][i]
    return P(*q, m(g), [(m(b[0]), *b[1:]) for b in bad], ("Түрүүлж хийсэн үйлдлээс эхэлж бичнэ: " + m(g) + ".", "Start with the operation done first: " + m(g) + "."), ("Аль үйлдлийг түрүүлж хийсэн бэ?", "Which operation was done first?"), [ck])


@D.kind("figure", 2, [(20, "a", 2), (35, "b", 3), (18, "x", 2)])
def _(L, x, k):
    g = f"{L} - {k}{x}"
    return P(f"Зурагт туузны нийт урт ба хэсгүүдийн уртыг см-ээр тэмдэглэжээ. «?» хэсгийн уртыг ${x}$ ашиглан бичээрэй.", f"The drawing shows the length of a ribbon and of its parts in cm. Write the length of the part marked “?” using ${x}$.", m(g),
             [(m(f"{L} - {x}"), "term-missed"), (m(f"{k}{x} - {L}"), "order-reversed"), (m(f"{L} + {k}{x}"), "sign-changed"), (m(f"{L-k}{x}"), "unlike-combined")],
             (f"Мэдэгдэж буй хэсгүүд нийлээд ${k}{x}$ см. Үлдэх нь ${g}$.", f"The known parts are ${k}{x}$ cm together. What is left is ${g}$."), ("Нийт уртаас юуг хасах вэ?", "What has to be taken from the whole length?"), [f"Eq({L} - {k}*5 + {k}*5, {L})"],
             fig=row([(2.4, x)] * k + [(4, "?")], str(L)))


@D.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    q, g, bad, why, ck = [
        (("Нэг үзэг $800$ төгрөг, нэг цүнх $45\\,000$ төгрөг. $p$ үзэг, нэг цүнх авахад нийт хэдэн төгрөг болох вэ?", "A pen costs $800$ tugriks and a school bag costs $45\\,000$ tugriks. What do $p$ pens and one bag cost altogether, in tugriks?"), "800p + 45\\,000", [("45\\,800p", "unlike-combined"), ("800 + p + 45\\,000", "wrong-operation"), ("800p", "term-missed")], ("Үзэгнүүд $800p$ төгрөг, дээр нь цүнх нэмнэ: $800p + 45\\,000$.", "The pens cost $800p$ tugriks, and the bag is added: $800p + 45\\,000$."), "Eq(800*2 + 45000, 46600)"),
        (("Хүүхдийн тасалбар $c$ төгрөг, том хүнийх $9000$ төгрөг. $3$ хүүхэд, $2$ том хүний тасалбар нийт хэдэн төгрөг вэ?", "A child's ticket costs $c$ tugriks and an adult's costs $9000$ tugriks. What do tickets for $3$ children and $2$ adults cost altogether, in tugriks?"), "3c + 18\\,000", [("3c + 9000", "term-missed", ("Том хүн хоёр байгаа.", "There are two adults.")), ("5c + 9000", "unlike-combined"), ("2c + 27\\,000", "wrong-part", ("Хүүхэд, том хүний тоог сольжээ.", "The numbers of children and adults are swapped."))], ("Хүүхдүүд $3c$, том хүмүүс $2 \\cdot 9000 = 18\\,000$ төгрөг. Нийт $3c + 18\\,000$.", "The children pay $3c$ and the adults $2 \\cdot 9000 = 18\\,000$ tugriks. Together $3c + 18\\,000$."), "Eq(3*5000 + 2*9000, 33000)"),
        (("Талх $2500$ төгрөг. Уянга $20\\,000$ төгрөгтэй дэлгүүр ороод $b$ талх авав. Түүнд хэдэн төгрөг үлдэх вэ?", "A loaf of bread costs $2500$ tugriks. Uyanga goes to the shop with $20\\,000$ tugriks and buys $b$ loaves. How many tugriks does she have left?"), "20\\,000 - 2500b", [("2500b - 20\\,000", "order-reversed"), ("17\\,500b", "unlike-combined"), ("20\\,000 - 2500 - b", "wrong-operation")], ("Талханд $2500b$ төгрөг зарцуулна. Үлдэх нь $20\\,000 - 2500b$.", "The bread costs $2500b$ tugriks. What is left is $20\\,000 - 2500b$."), "Eq(20000 - 2500*4, 10000)")][i]
    return P(f"{q[0]} Илэрхийллээр бичээрэй.", f"{q[1]} Write an expression.", m(g), [(m(b[0]), *b[1:]) for b in bad], why, ("Эхлээд олон ширхэг авсан зүйлийн үнийг бичээрэй.", "First write the cost of the things bought several times."), [ck])


@D.kind("reverse", 2, [("k", 1500, 2000, 0), ("h", 6000, 10000, 1), ("d", 4000, 15000, 2)])
def _(x, a, b, i):
    q = [(f"Таксины үнэ төгрөгөөр ${a}k + {b}$, энд $k$ нь явсан километрийн тоо. Километр тутамд хэдэн төгрөг нэмэгдэх вэ?", f"A taxi ride costs ${a}k + {b}$ tugriks, where $k$ is the number of kilometres. How many tugriks does each kilometre add?"),
         (f"Дугуй түрээслэх үнэ төгрөгөөр ${a}h + {big(b)}$, энд $h$ нь цагийн тоо. Хэдэн цаг унахаас үл хамаарах суурь төлбөр хэдэн төгрөг вэ?", f"Renting a bicycle costs ${a}h + {big(b)}$ tugriks, where $h$ is the number of hours. How many tugriks is the fixed part, whatever the number of hours?"),
         (f"Дулмаагийн хуримтлал $d$ хоногийн дараа ${a}d + {big(b)}$ төгрөг болно. Тэр анх хэдэн төгрөгтэй байсан бэ?", f"After $d$ days Dulmaa has ${a}d + {big(b)}$ tugriks saved. How many tugriks did she start with?")][i]
    v, o = (a, b) if i == 0 else (b, a)
    return P(*q, m(big(v)), [(m(big(o)), "constant-for-coefficient", ("Нөгөө тоо нь асуултад тохирно.", "The other number answers the question.")), (m(big(a + b)), "unlike-combined"), (m(big(abs(b - a))), "wrong-operation")],
             ((f"${x}$ нэгээр өсөхөд үнэ ${big(a)}$ төгрөгөөр нэмэгдэнэ." if i == 0 else f"${x} = 0$ үед ${big(b)}$ гарна."), (f"When ${x}$ grows by one, the price grows by ${big(a)}$ tugriks." if i == 0 else f"When ${x} = 0$ the expression gives ${big(b)}$.")),
             ("Аль тоо нь үсгээр үржигдэж байна вэ?", "Which number is multiplied by the letter?"), [f"Eq(({a}*4 + {b}) - ({a}*3 + {b}), {a})" if i == 0 else f"Eq({a}*0 + {b}, {b})"])


@D.kind("figure", 3, [(4,), (3,), (5,)])
def _(s):
    if s == 5:  # squares in an L: 3, 5, 7
        cs = [(0, 0), (1, 0), (0, 1)] + [(4, 0), (5, 0), (6, 0), (4, 1), (4, 2)] + [(9, 0), (10, 0), (11, 0), (12, 0), (9, 1), (9, 2), (9, 3)]
        k, c, fig = 2, 1, cells(cs, height=110)
        mn, en = "Зурагт нэг, хоёр, гурав дахь дүрсийг ижил квадратаар эвлүүлжээ. $n$ дэх дүрс хэдэн квадраттай вэ?", "The first, second and third figures are made of equal squares. How many squares are in figure $n$?"
    else:
        k, c, fig = s - 1, 1, sticks(s)
        sh = ("квадрат", "squares") if s == 4 else ("гурвалжин", "triangles")
        mn, en = f"Ижил урттай савхаар {sh[0]} залгаж эвлүүлжээ. Зураг бүрийн доор {sh[0]}ын тоог бичив. $n$ {sh[0]} эвлүүлэхэд хэдэн савх хэрэгтэй вэ?".replace("гурвалжинын", "гурвалжны"), f"Joined {sh[1]} are made from sticks of equal length. The number under each picture is the number of {sh[1]}. How many sticks are needed for $n$ {sh[1]}?"
    v = [k * j + c for j in (1, 2, 3)]
    return P(mn + " Илэрхийллээр бичээрэй.", en + " Write an expression.", m(f"{k}n + {c}"), [(m(f"{k+1}n"), "term-doubled", ("Хоёр дахь дүрс дээр шалгаад үзээрэй.", "Check it on the second figure.")), (m(f"n + {k}"), "wrong-operation"), (m(f"{k}n"), "term-missed"), (m(f"{k}n + {k}"), "term-doubled")],
             (f"Тоо нь ${v[0]}$, ${v[1]}$, ${v[2]}$ гэж ${k}$-оор нэмэгдэнэ: ${k}n + {c}$.".replace(f"${k}$-оор", W(k, "ins")), f"The numbers ${v[0]}$, ${v[1]}$, ${v[2]}$ grow by ${k}$ each time: ${k}n + {c}$."), ("Дараагийн дүрс рүү шилжихэд хэд нэмэгдэж байна вэ?", "How many are added from one figure to the next?"), [f"Eq({k}*{j} + {c}, {x})" for j, x in zip((1, 2, 3), v)], fig=fig)


@D.kind("modelling", 3, [(3, 4), (2, 6), (5, 3)])
def _(d, k):
    g = f"{k}(a - {d})"
    return P(f"Болд $a$ настай. Дүү нь түүнээс ${d}$ насаар бага. Аавынх нь нас дүүгийнх нь наснаас ${k}$ дахин их. Аавынх нь насыг $a$ ашиглан бичээрэй.", f"Bold is $a$ years old. His sister is ${d}$ years younger than he is. Their father is ${k}$ times as old as the sister. Write the father's age using $a$.", m(g),
             [(m(f"{k}a - {d}"), "bracket-missing"), (m(f"{k}(a + {d})"), "sign-changed"), (m(f"{k}a"), "term-missed"), (m(f"a - {d} + {k}"), "wrong-operation")],
             (f"Дүү нь $a - {d}$ настай, аав нь түүнээс ${k}$ дахин их: ${g}$.", f"The sister is $a - {d}$ years old and the father is ${k}$ times that: ${g}$."), ("Эхлээд дүүгийнх нь насыг бичээрэй.", "Write the sister's age first."), [f"Eq({k}*(12 - {d}), {k*(12-d)})", f"Ne({k}*12 - {d}, {k*(12-d)})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Илэрхийллийн утгыг олох", "Evaluating expressions"),
         ("Үсгийн оронд тоог нь тавиад үйлдлийн дарааллаар бодно.", "Put the number in place of the letter, then follow the order of operations."),
         ("Үсгийн утгыг орлуулж, томьёо ба хүснэгт ашиглах.", "Substitute values, and use formulas and tables."),
         ("$3n$ гэдэг нь $3 \\cdot n$. Орлуулахдаа үржүүлэх тэмдгийг бичээрэй.", "$3n$ means $3 \\cdot n$. Write the multiplication sign when you substitute."))


@E.kind("direct", 1, [(4, 7, "x", 5), (6, -8, "m", 3), (3, 12, "y", 9)])
def _(a, b, x, v):
    e, r = lin1(a, x, b), a * v + b
    s = "+" if b > 0 else "-"
    return P(f"${x} = {v}$ үед ${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$ when ${x} = {v}$.", m(r),
             [(m(int(f"{a}{v}") + b), "digits-joined", joined(a, x)), (m(a + v + b if a + v + b > 0 else a * v), "wrong-operation" if a + v + b > 0 else "term-missed"), (m(abs(a * (v + b))), "left-to-right"), (m(a * v), "term-missed")],
             same(f"${a} \\cdot {v} {s} {abs(b)} = {a*v} {s} {abs(b)} = {r}$."), (f"Эхлээд ${a} \\cdot {v}$ үржвэрийг олоорой.", f"Find ${a} \\cdot {v}$ first."), [f"Eq({a}*{v} + ({b}), {r})"])


@E.kind("direct", 2, [("2a^2", "a", 3, 18, 36, "2 \\cdot 3^2 = 2 \\cdot 9", "2*3**2"), ("n^2 + 3n", "n", 4, 28, 20, "4^2 + 3 \\cdot 4 = 16 + 12", "4**2 + 3*4"), ("5b^2 - 1", "b", 2, 19, 99, "5 \\cdot 2^2 - 1 = 5 \\cdot 4 - 1", "5*2**2 - 1")])
def _(e, x, v, r, w, st, ck):
    dbl = {"a": 12, "n": 20, "b": 19}[x]
    return P(f"${x} = {v}$ үед ${e}$ илэрхийллийн утгыг олоорой.", f"Evaluate ${e}$ for ${x} = {v}$.", m(r),
             [(m(w), "square-everything" if x != "n" else "base-times-exponent"), (m(dbl if dbl != w else 19), "base-times-exponent" if dbl != w else "arith"), (m(r + v), "arith"), (m(r - v), "arith")],
             same(f"${st} = {r}$."), ("Зэргийг үржүүлэхээс өмнө бодно.", "Work out the power before multiplying."), [f"Eq({ck}, {r})"])


@E.kind("multi-step", 2, [("3m - 2n", "m", "n", 8, 5, 14, "3 \\cdot 8 - 2 \\cdot 5 = 24 - 10", [1, 24, 17]), ("4(p - q)", "p", "q", 9, 6, 12, "4 \\cdot (9 - 6) = 4 \\cdot 3", [30, 36, 60]), ("\\frac{a + b}{2}", "a", "b", 14, 6, 10, "\\frac{14 + 6}{2} = \\frac{20}{2}", [17, 13, 20])])
def _(e, x, y, u, v, r, st, w):
    half = ("Зөвхөн $a$-г биш, $a + b$ нийлбэрийг бүхэлд нь $2$-т хуваана.", "The whole sum $a + b$ is divided by $2$, not only $a$.")
    ck = {"m": f"3*{u} - 2*{v}", "p": f"4*({u} - {v})", "a": f"({u} + {v})/2"}[x]
    return P(f"${x} = {u}$, ${y} = {v}$ үед ${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$ when ${x} = {u}$ and ${y} = {v}$.", m(r), [(m(w[0]), "arith" if x == "m" else "left-to-right"), (m(w[1]), "term-missed", half) if x == "a" else (m(w[1]), "term-missed"), (m(w[2]), "arith")],
             same(f"${st} = {r}$."), ("Үсэг бүрийг өөрийнх нь тоогоор орлуулаарай.", "Replace each letter with its own number."), [f"Eq({ck}, {r})"])


@E.kind("find-the-mistake", 3, [(3, -4, (2, 5, 7, 9), 2), (2, 5, (1, 4, 6, 10), 1), (5, -2, (1, 3, 4, 8), 3)])
def _(a, b, xs, i):
    e = lin1(a, "x", b)
    good = [a * x + b for x in xs]
    off = [0] * 4
    off[i] = {2: a, 1: -b, 3: -2 * b}[i]
    ys = [g + o for g, o in zip(good, off)]
    t = table(["$x$", *[m(x) for x in xs]], [[m(e), *[m(y) for y in ys]]])
    return P(f"Хүснэгтийн доод мөрийн нэг тоо буруу. Түүний оронд байх зөв тоог бичээрэй.{t}", f"One number in the bottom row is wrong. Write the number that should stand there.{t}", m(good[i]),
             [(m(ys[i]), "wrong-part", ("Энэ бол хүснэгт дэх буруу тоо.", "That is the wrong number itself.")), (m(good[i] - a), "arith"), (m(good[i] + 1), "off-by-one"), (m(good[i] + a), "arith")],
             (f"$x = {xs[i]}$ үед ${a} \\cdot {xs[i]} {'+' if b > 0 else '-'} {abs(b)} = {good[i]}$, харин хүснэгтэд ${ys[i]}$ гэжээ.", f"For $x = {xs[i]}$: ${a} \\cdot {xs[i]} {'+' if b > 0 else '-'} {abs(b)} = {good[i]}$, but the table says ${ys[i]}$."),
             ("Багана бүрийг орлуулж шалгаарай.", "Check each column by substituting."), [f"Eq({a}*{xs[i]} + ({b}), {good[i]})"] + [f"Eq({a}*{x} + ({b}), {y})" for j, (x, y) in enumerate(zip(xs, ys)) if j != i])


@E.kind("figure", 3, [(8, 5, 2), (10, 6, 3), (9, 7, 4)])
def _(a, b, c):
    r = a * b - c * c
    pts = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "E": (a / 2 - c / 2, b / 2 - c / 2), "F": (a / 2 + c / 2, b / 2 - c / 2), "G": (a / 2 + c / 2, b / 2 + c / 2), "H": (a / 2 - c / 2, b / 2 + c / 2)}
    fig = geo_fig(pts, [polygon("A", "B", "C", "D", fill=True), polygon("E", "F", "G", "H", fill="paper"), seg("A", "B", "a"), seg("B", "C", "b"), seg("E", "F"), seg("F", "G", "c")], height=150)
    return P(f"Тэгш өнцөгт цааснаас квадрат нүх хайчилж авчээ. Үлдсэн хэсгийн талбай $ab - c^2$. $a = {a}$, $b = {b}$, $c = {c}$ үед талбайг олоорой.", f"A square hole is cut out of a rectangular sheet of paper. The area left is $ab - c^2$. Find it when $a = {a}$, $b = {b}$ and $c = {c}$.", m(r),
             [(m(a * b), "term-missed", ("Нүхний талбайг хасаагүй байна.", "The hole was not taken away.")), (m(a * b - 2 * c if c != 2 else a + b - c * c), "base-times-exponent" if c != 2 else "wrong-operation"), (m(a * b + c * c), "sign-changed"), (m((a - c) * (b - c)), "wrong-operation", ("Квадратын талыг биш, талбайг хасна.", "Take away the area of the square, not its side."))],
             same(f"${a} \\cdot {b} - {c}^2 = {a*b} - {c*c} = {r}$."), ("$ab$ гэдэг нь $a \\cdot b$.", "$ab$ means $a \\cdot b$."), [f"Eq({a}*{b} - {c}**2, {r})"], fig=fig)


@E.kind("compare", 3, [("x^2", "4x", 5, "x**2", "4*x"), ("2^x", "20", 5, "2**x", "20"), ("3x", "x + 10", 6, "3*x", "x + 10")])
def _(e, f, v, a, b):
    ev = lambda s, x: eval(s, {"x": x})
    vals = lambda k: (f"хоёулаа ${ev(a, k)}$", f"both are ${ev(a, k)}$") if ev(a, k) == ev(b, k) else same(f"${ev(a, k)} {'>' if ev(a, k) > ev(b, k) else '<'} {ev(b, k)}$")
    return P(f"$x$-ийн оронд $1, 2, 3, \\ldots$ тоог дарааллаар нь тавив. ${e}$ илэрхийллийн утга " + ("$20$-иос" if f == "20" else f"${f}$ илэрхийллийн утгаас") + " анх удаа их болох $x$-ийг олоорой.", f"Put $1, 2, 3, \\ldots$ in place of $x$, one after another. What is the first $x$ for which ${e}$ is greater than ${f}$?", m(v),
             [(m(v - 1), "off-by-one", ("Энэ утганд хараахан их болоогүй.", "For this value it is not greater yet.")), (m(v + 1), "off-by-one", ("Үүнээс өмнөх утга бас тохирно.", "The value before it already works.")), (m(1), "arith")],
             (f"$x = {v-1}$ үед {vals(v-1)[0]}, $x = {v}$ үед {vals(v)[0]}.", f"For $x = {v-1}$: {vals(v-1)[1]}. For $x = {v}$: {vals(v)[1]}."), ("Хоёр баганатай хүснэгт хийж тооцоорой.", "Make a small table of both sides."),
             [f"{a.replace('x', str(v))} > {b.replace('x', str(v))}"] + [f"{a.replace('x', str(j))} <= {b.replace('x', str(j))}" for j in range(1, v)])


@E.kind("compare", 3, [(5000, 2000, 3500, 3), (6000, 1500, 3000, 5), (8000, 2500, 4000, 4)])
def _(f, a, b, h):
    u, v = f + a * h, b * h
    d = abs(u - v)
    lo, hi = ("A", "B") if u < v else ("B", "A")
    o = lambda s, x: (f"{s}, ${x}$ төгрөгөөр", f"{s}, by ${x}$ tugriks")
    return P(f"Тэшүүрийг $h$ цаг түрээслэхэд $A$ газарт ${a}h + {f}$, $B$ газарт ${b}h$ төгрөг төлнө. ${h}$ цаг тэшвэл аль газар нь хэдэн төгрөгөөр хямд вэ?", f"Renting skates for $h$ hours costs ${a}h + {f}$ tugriks at place $A$ and ${b}h$ tugriks at place $B$. Which is cheaper for ${h}$ hours, and by how much?", o(f"${lo}$", d),
             [(o(f"${hi}$", d), "order-reversed", ("Төлбөр багатайг нь олно.", "Look for the smaller price.")), (o(f"${lo}$", abs(b - a)), "one-step-only", ("Нэг цагийн үнийг биш, нийт төлбөрийг жишнэ.", "Compare the total cost, not the price of one hour.")), (o(f"${lo}$", d + 500), "arith"), (o(f"${lo}$", d + 1000), "arith")],
             (f"$A$: ${a} \\cdot {h} + {f} = {big(u)}$. $B$: ${b} \\cdot {h} = {big(v)}$. Ялгавар ${d}$.", f"$A$: ${a} \\cdot {h} + {f} = {big(u)}$. $B$: ${b} \\cdot {h} = {big(v)}$. The difference is ${d}$."),
             (f"Хоёр илэрхийлэлд $h = {h}$-г орлуулаарай.".replace(f"$h = {h}$-г", f"$h = {h}$ утгыг"), f"Substitute $h = {h}$ into both expressions."), [f"Eq(Abs({a}*{h} + {f} - {b}*{h}), {d})", f"{min(u, v)} < {max(u, v)}"])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, ("Тэнцүү илэрхийлэл", "Equal expressions"),
          ("Үсгийн ямар ч утганд ижил тоо гаргадаг илэрхийллүүдийг тэнцүү гэнэ.", "Two expressions are equal when they give the same number for every value of the letter."),
          ("Төсөөтэй гишүүдийг нэгтгэх, хаалт нээх, ерөнхий үржигдэхүүнийг хаалтын өмнө гаргах.", "Combine like terms, open brackets and take a common factor out."),
          ("Хаалтын өмнөх тоогоор хаалтан доторх гишүүн бүрийг үржүүлнэ.", "The number in front of a bracket multiplies every term inside."))


@Fp.kind("direct", 1, [((5, 2), 3, "x"), ((7, -4), 6, "a"), ((9, 1), 5, "n")])
def _(k, c, x):
    a, b = k
    s = "+" if b > 0 else "-"
    e = f"{a}{x} + {c} {s} {'' if abs(b) == 1 else abs(b)}{x}"
    g = f"{a+b}{x} + {c}"
    return P(f"${e}$ илэрхийллийг хялбарчлаарай.", f"Simplify ${e}$.", m(g), [(m(f"{a+b+c}{x}"), "unlike-combined"), (m(f"{a-b}{x} + {c}"), "sign-changed"), (m(f"{a+c}{x} {s} {abs(b)}"), "unlike-combined"), (m(f"{a+b}{x}"), "term-missed")],
             same(f"${e} = ({a} {s} {abs(b)}){x} + {c} = {g}$."), (f"Зөвхөн ${x}$-тэй гишүүдийг нэгтгэнэ.".replace("$a$-тэй", "$a$-тай"), f"Combine only the terms with ${x}$."), [f"Eq({a}*7 + {c} + ({b})*7, {a+b}*7 + {c})", f"Eq({a}*3 + {c} + ({b})*3, {a+b}*3 + {c})"])


@Fp.kind("direct", 1, [(5, 1, "x", 4), (3, 2, "a", -5), (6, 3, "b", 2)])
def _(k, a, x, b):
    s = "+" if b > 0 else "-"
    t = lin1(a, x, b)
    g = f"{k*a}{x} {s} {k*abs(b)}"
    return P(f"${k}({t})$ илэрхийллийн хаалтыг нээгээрэй.", f"Open the bracket in ${k}({t})$.", m(g), [(m(f"{k*a}{x} {s} {abs(b)}"), "first-term-only"), (m(f"{lin1(a, x)} {s} {k*abs(b)}"), "first-term-only", ("Эхний гишүүнийг үржүүлээгүй байна.", "The first term was not multiplied.")), (m(f"{k+a}{x} {s} {k+abs(b)}"), "wrong-operation")],
             same(f"${k}({t}) = {k} \\cdot {lin1(a, x)} {s} {k} \\cdot {abs(b)} = {g}$."), ("Хаалтан доторх хоёр гишүүнийг хоёуланг нь үржүүлээрэй.", "Multiply both terms in the bracket."), [f"Eq({k}*({a}*5 + ({b})), {k*a}*5 + ({k*b}))", f"Eq({k}*({a}*9 + ({b})), {k*a}*9 + ({k*b}))"])


@Fp.kind("reverse", 2, [("4(x + 6) = 4x + \\square", 24, [6, 10, 28], "Eq(4*(1+6), 4*1 + 24)"), ("\\square(x + 5) = 3x + 15", 3, [10, 15, 5], "Eq(3*(2+5), 3*2 + 15)"), ("6(x + \\square) = 6x + 42", 7, [36, 42, 48], "Eq(6*(1+7), 6*1 + 42)")])
def _(e, v, w, ck):
    f = e.replace("\\square", str(v))
    return P(f"${e}$ тэнцэтгэл $x$-ийн бүх утганд үнэн. Хоосон нүдний тоог олоорой.", f"${e}$ is true for every $x$. Find the number in the box.", m(v), [(m(w[0]), "first-term-only"), (m(w[1]), "wrong-operation"), (m(w[2]), "wrong-operation")],
             same(f"${f}$."), ("Хаалтыг нээвэл ямар гишүүн гарахыг бодоорой.", "Think which terms appear when the bracket is opened."), [ck])


@Fp.kind("figure", 2, [(3, "x", 5), (4, "a", 2), (6, "y", 3)])
def _(h, x, b):
    g = f"{h}{x} + {h*b}"
    return P("Зурагт том тэгш өнцөгтийг хоёр хэсэгт хуваажээ. Том тэгш өнцөгтийн талбайг хаалтгүй илэрхийллээр бичээрэй.", "A large rectangle is split into two parts. Write the area of the large rectangle without brackets.", m(g),
             [(m(f"{h}{x} + {b}"), "first-term-only"), (m(f"{h*b}{x}"), "unlike-combined"), (m(f"2{x} + {2*b+2*h}"), "wrong-part", ("Энэ нь периметр.", "That is the perimeter.")), (m(f"{h}{x}"), "term-missed")],
             (f"Хэсгүүдийн талбай ${h}{x}$ ба ${h} \\cdot {b} = {h*b}$. Нийт ${h}({x} + {b}) = {g}$.", f"The parts have areas ${h}{x}$ and ${h} \\cdot {b} = {h*b}$. Together ${h}({x} + {b}) = {g}$."), ("Хоёр хэсгийн талбайг тус тусад нь бичээрэй.", "Write the area of each part."), [f"Eq({h}*(7 + {b}), {h}*7 + {h*b})"],
             fig=rect(8, 3, x, str(h), cut=(5, str(b))))


@Fp.kind("reverse", 2, [(6, 1, 3, "x"), (4, 3, 5, "a"), (5, 2, 7, "n")])
def _(k, a, b, x):
    e, g = f"{k*a}{x} + {k*b}", f"{k}({lin1(a, x, b)})"
    return P(f"${e}$ илэрхийллийг ${k}(\\square + \\square)$ хэлбэрээр бичээрэй.", f"Write ${e}$ in the form ${k}(\\square + \\square)$.", m(g), [(m(f"{k}({lin1(a, x)} + {k*b})"), "first-term-only", ("Хоёр дахь гишүүнийг хуваагаагүй байна.", "The second term was not divided.")), (m(f"{k}({k*a}{x} + {b})"), "first-term-only", ("Эхний гишүүнийг хуваагаагүй байна.", "The first term was not divided.")), (m(f"{k}({a+b}{x})"), "unlike-combined")],
             (f"${k*a}{x} \\div {k} = {lin1(a, x)}$, ${k*b} \\div {k} = {b}$. Иймд ${g}$.", f"${k*a}{x} \\div {k} = {lin1(a, x)}$ and ${k*b} \\div {k} = {b}$, so ${g}$."), (f"Гишүүн бүрийг {W(k, 'dat')} хуваагаарай.", f"Divide each term by ${k}$."), [f"Eq({k}*({a}*3 + {b}), {k*a}*3 + {k*b})", f"Eq({k}*({a}*8 + {b}), {k*a}*8 + {k*b})"])


@Fp.kind("explain", 2, [("3(x + 2)", "3x + 2", "3*(2+2)", "3*2+2", 12, 8), ("x + x + x", "3x", "2+2+2", "3*2", 6, 6), ("x + 5", "5x", "2+5", "5*2", 7, 10)])
def _(e, f, a, b, u, v):
    y = u == v
    o = lambda t, p, q: ((("тэнцүү" if t else "тэнцүү биш") + f", ${p}$ ба ${q}$"), ("equal" if t else "not equal") + f", ${p}$ and ${q}$")
    return P(f"$x = 2$ үед ${e}$ ба ${f}$ илэрхийллийн утгыг олоорой. Энэ хоёр илэрхийлэл $x$-ийн бүх утганд тэнцүү юу?", f"Find the values of ${e}$ and ${f}$ when $x = 2$. Are the two expressions equal for every $x$?", o(y, u, v),
             [(o(not y, u, v), "wrong-part", ("Гарсан хоёр тоогоо жишээрэй.", "Compare the two numbers you found.")), (o(True, max(u, v) + 1, max(u, v) + 1), "arith"), (o(False, u + 1, v + 2), "arith")],
             ((f"Хоёулангийнх нь утга ${u}$. ${e}$ нь ${f}$-ийн өөр бичлэг тул үргэлж тэнцүү." if y else f"${u} \\neq {v}$. Нэг утганд ялгаатай бол тэнцүү илэрхийлэл биш."), (f"Both are ${u}$. ${e}$ is another way to write ${f}$, so they are always equal." if y else f"${u} \\neq {v}$. One value that differs is enough to show they are not equal.")),
             ("Хоёуланд нь $x = 2$ утгыг орлуулаарай.", "Substitute $x = 2$ into both."), [f"Eq({a}, {u})", f"Eq({b}, {v})"] + ([f"Eq(9+9+9, 3*9)"] if y else [f"Ne({u}, {v})"]))


@Fp.kind("multi-step", 3, [(7, 98, 100, 2), (6, 49, 50, 1), (8, 103, 100, -3)])
def _(k, n, r, d):
    s = "-" if d > 0 else "+"
    v = k * abs(d)
    return P(f"${k} \\cdot {n} = {k} \\cdot {r} {s} \\square$. Хоосон нүдний тоог олоорой.", f"${k} \\cdot {n} = {k} \\cdot {r} {s} \\square$. Find the number in the box.", m(v),
             [(m(abs(d)), "first-term-only", (f"{W(abs(d), 'acc')} бас {W(k, 'ins')} үржүүлнэ.", f"${abs(d)}$ has to be multiplied by ${k}$ too.")), (m(k), "term-missed" if abs(d) != 1 else "arith"), (m(k + abs(d)), "wrong-operation"), (m(v * 2), "arith"), (m(v + 10), "arith")],
             same(f"${k} \\cdot {n} = {k} \\cdot ({r} {s} {abs(d)}) = {k} \\cdot {r} {s} {v} = {k*n}$."), (f"${n}$ ба ${r}$ тооны ялгаврыг олоод, {W(k, 'ins')} үржүүлээрэй.", f"Find the difference between ${n}$ and ${r}$ and multiply it by ${k}$."), [f"Eq({k}*{n}, {k}*{r} {s} {v})"])


@Fp.kind("figure", 3, [("tri",), ("rect",), ("pent",)])
def _(s):
    if s == "tri":
        fig = geo_fig({"a": (0, 0), "b": (5, 0), "c": (2.5, 5)}, [seg("a", "b", "6"), seg("b", "c", "2x"), seg("c", "a", "2x")], height=150)
        q, g, w = ("гурвалжны", "triangle"), "4x + 6", ["10x", "2x + 6", "4x^2 + 6"]
        st = "2x + 2x + 6"
    elif s == "rect":
        fig = rect(7, 3.5, "3a", "4")
        q, g, w = ("тэгш өнцөгтийн", "rectangle"), "6a + 8", ["3a + 4", "14a", "12a"]
        st = "3a + 4 + 3a + 4"
    else:
        fig = geo_fig({"a": (0, 0), "b": (5, 0), "c": (5, 3), "d": (2.5, 5.2), "e": (0, 3)}, [seg("a", "b", "7"), seg("b", "c", "y"), seg("c", "d", "2y"), seg("d", "e", "2y"), seg("e", "a", "y")], height=160)
        q, g, w = ("таван өнцөгтийн", "pentagon"), "6y + 7", ["13y", "3y + 7", "4y + 7"]
        st = "7 + y + 2y + 2y + y"
    x = g[1]
    py = lambda t, v: str(eval(__import__("re").sub(rf"(\d*){x}", lambda k: f"({k.group(1) or 1}*{v})", t.split("^")[0])))
    return P(f"Зураг дээрх {q[0]} периметрийг хамгийн хялбар хэлбэрээр бичээрэй.", f"Write the perimeter of the {q[1]} in its simplest form.", m(g),
             [(m(w[0]), "unlike-combined" if s != "rect" else "term-missed"), (m(w[1]), "term-missed" if s != "rect" else "unlike-combined"), (m(w[2]), "wrong-operation" if s != "pent" else "term-missed")],
             same(f"${st} = {g}$."), ("Бүх талын уртыг нэмээд, төсөөтэй гишүүдийг нэгтгээрэй.", "Add all the sides, then combine like terms."), [f"Eq({py(st, 3)}, {py(g, 3)})", f"Eq({py(st, 8)}, {py(g, 8)})"], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Нэг алхамт тэгшитгэл", "One-step equations"),
         ("Тэгшитгэлийн хоёр талд ижил үйлдэл хийнэ.", "Do the same thing to both sides of the equation."),
         ("Урвуу үйлдлээр үл мэдэгдэгчийг олж, өгүүлбэрээс тэгшитгэл зохиох.", "Find the unknown with the opposite operation, and write an equation from a story."),
         ("Нэмэхийн урвуу нь хасах, үржүүлэхийн урвуу нь хуваах. Хариугаа орлуулж шалгаарай.", "Subtracting undoes adding, dividing undoes multiplying. Check by substituting."))


def sol(x, v):
    return m(f"{x} = {v}")


@G.kind("direct", 1, [("x + 17 = 42", "x", 25, 59, "42 - 17", "25 + 17", 42), ("n - 8 = 15", "n", 23, 7, "15 + 8", "23 - 8", 15), ("31 = y + 9", "y", 22, 40, "31 - 9", "22 + 9", 31)])
def _(e, x, v, w, st, ck, r):
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", sol(x, v), [(sol(x, w), "same-operation"), (sol(x, v + 10), "arith"), (sol(x, v - 1), "off-by-one"), (sol(x, v + 1), "off-by-one")],
             (f"${x} = {st} = {v}$. Шалгавал ${ck} = {r}$.", f"${x} = {st} = {v}$. Check: ${ck} = {r}$."), ("Нэмсэн бол хасаж, хассан бол нэмж буцаана.", "Undo adding by subtracting, and subtracting by adding."), [f"Eq({ck}, {r})"])


@G.kind("direct", 1, [("6x = 54", "x", 9, 48, "54 \\div 6", "6*9", 54), ("\\frac{a}{4} = 7", "a", 28, 3, "7 \\cdot 4", "28/4", 7), ("72 = 8k", "k", 9, 64, "72 \\div 8", "8*9", 72)])
def _(e, x, v, w, st, ck, r):
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", sol(x, v), [(sol(x, w), "wrong-operation", ("Хасах биш. Үржүүлэхийг хуваах, хуваахыг үржүүлэх үйлдлээр буцаана.", "Do not subtract. Undo multiplying by dividing, and dividing by multiplying.")), (sol(x, v + 1), "off-by-one"), (sol(x, v - 1), "off-by-one"), (sol(x, v + 2), "arith")],
             same(f"${x} = {st} = {v}$."), ("Үсэг дээр ямар үйлдэл хийсэн байна вэ?", "What was done to the letter?"), [f"Eq({ck}, {r})"])


@G.kind("figure", 2, [(1, 3, (8,), 5), (3, 0, (12,), 4), (2, 0, (9, 5), 7)])
def _(k, c, r, v):
    R = sum(r)
    e = f"x + {c} = {R}" if c else f"{k}x = {R}"
    L = ["x"] * k + ([str(c)] if c else [])
    return P("Жинлүүр тэнцүү байна. Хайрцаг бүр дээр жинг кг-аар бичжээ. $x$-ийг олоорой.", "The scale is balanced. The weight in kg is written on each box. Find $x$.", sol("x", v),
             [(sol("x", R), "term-missed", ("Зүүн талд өөр хайрцаг бас байна.", "There are other boxes on the left side.")), (sol("x", R + c if c else R - k), "same-operation" if c else "wrong-operation"), (sol("x", v + 1), "off-by-one"), (sol("x", v - 1), "off-by-one")],
             (f"${e}$ тэгшитгэлээс $x = {v}$.", f"The equation is ${e}$, so $x = {v}$."), ("Зураг дээрх хоёр талыг тэгшитгэлээр бичээрэй.", "Write the two sides of the picture as an equation."), [f"Eq({k}*{v} + {c}, {'+'.join(map(str, r))})"], fig=balance(L, list(map(str, r))))


@G.kind("direct", 2, [("x + 2.5 = 6", "x", "3.5", ["8.5", "4.5", "3.05"], "6 - 2.5", "Rational('3.5') + Rational('2.5')", "6"), ("0.5n = 4", "n", "8", ["2", "3.5", "4.5"], "4 \\div 0.5", "Rational('0.5')*8", "4"), ("y - \\frac{1}{4} = \\frac{1}{2}", "y", "\\frac{3}{4}", ["\\frac{1}{4}", "\\frac{2}{6}", "1"], "\\frac{1}{2} + \\frac{1}{4}", "Rational(3,4) - Rational(1,4)", "Rational(1,2)")])
def _(e, x, v, w, st, ck, r):
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", sol(x, v), [(sol(x, w[0]), "same-operation"), (sol(x, w[1]), "arith"), (sol(x, w[2]), "arith")],
             same(f"${x} = {st} = {v}$."), ("Бүхэл тоотой адил урвуу үйлдэл хийнэ.", "Use the opposite operation, just as with whole numbers."), [f"Eq({ck}, {r})"])


@G.kind("explain", 2, [("3x = 20", 6, "3 \\cdot 6", 18, 20), ("x + 14 = 23", 9, "9 + 14", 23, 23), ("\\frac{x}{5} = 4", 25, "\\frac{25}{5}", 5, 4)])
def _(e, v, l, g, r):
    y = g == r
    o = lambda t, k: ((("Тийм" if t else "Үгүй") + f", зүүн тал ${k}$"), ("yes" if t else "no") + f", the left side is ${k}$")
    return P(f"$x = {v}$ нь ${e}$ тэгшитгэлийн шийд мөн үү? Орлуулаад, зүүн талын утгыг хамт бичээрэй.", f"Is $x = {v}$ a solution of ${e}$? Substitute, and give the value of the left side too.", o(y, g),
             [(o(not y, g), "wrong-part", ("Зүүн талын утгыг баруун талынхтай жишээрэй.", "Compare the value of the left side with the right side.")), (o(not y, r if not y else g + 1), "arith"), (o(y, g + 2), "arith")],
             (f"${l} = {g}$, баруун тал ${r}$. {'Тэнцүү тул шийд мөн.' if y else 'Тэнцүү биш тул шийд биш.'}", f"${l} = {g}$ and the right side is ${r}$. {'They are equal, so it is a solution.' if y else 'They are not equal, so it is not a solution.'}"),
             ("Шийд нь хоёр талыг тэнцүү болгодог тоо.", "A solution makes the two sides equal."), [f"Eq({l.replace('\\cdot', '*').replace('\\frac{25}{5}', '25/5')}, {g})", f"{'Eq' if y else 'Ne'}({g}, {r})"])


@G.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    q, g, bad, why, ck = [
        (("Сагсанд ногоон, улаан алим нийлээд $45$ байна. $18$ нь улаан. Ногоон алимын тоог $g$ гээд тэгшитгэл зохиож, $g$-г олоорой.", "A basket holds $45$ green and red apples. $18$ are red. Let $g$ be the number of green apples. Write an equation and find $g$."), ("g + 18 = 45", "g = 27"), [("g + 18 = 45", "g = 63", "same-operation"), ("g - 18 = 45", "g = 63", "wrong-operation"), ("18g = 45", "g = 2.5", "wrong-operation")], ("$g = 45 - 18 = 27$.", "$g = 45 - 18 = 27$."), "Eq(27 + 18, 45)"),
        (("$6$ найз хоолны тооцоог тэнцүү хувааж, тус бүр $7500$ төгрөг төлөв. Нийт тооцоог $t$ гээд тэгшитгэл зохиож, $t$-г олоорой.", "$6$ friends shared a restaurant bill equally and each paid $7500$ tugriks. Let $t$ be the whole bill. Write an equation and find $t$."), ("\\frac{t}{6} = 7500", "t = 45\\,000"), [("\\frac{t}{6} = 7500", "t = 1250", "same-operation"), ("6t = 7500", "t = 1250", "wrong-operation"), ("t - 6 = 7500", "t = 7506", "wrong-operation")], ("$t = 7500 \\cdot 6 = 45\\,000$.", "$t = 7500 \\cdot 6 = 45\\,000$."), "Eq(45000/6, 7500)"),
        (("Энхээ гүйлтийн замыг хэд хэдэн удаа тойрч, нийт $2400$ м гүйв. Нэг тойрог $400$ м. Тойргийн тоог $n$ гээд тэгшитгэл зохиож, $n$-ийг олоорой.", "Enkhee ran $2400$ m around a track. One lap is $400$ m. Let $n$ be the number of laps. Write an equation and find $n$."), ("400n = 2400", "n = 6"), [("n + 400 = 2400", "n = 2000", "wrong-operation"), ("400n = 2400", "n = 2000", "wrong-operation"), ("\\frac{n}{400} = 2400", "n = 960\\,000", "wrong-operation")], ("$n = 2400 \\div 400 = 6$.", "$n = 2400 \\div 400 = 6$."), "Eq(400*6, 2400)")][i]
    o = lambda a, b: m(a + ",\\ " + b)
    return P(*q, o(*g), [(o(a, b), t) for a, b, t in bad], (f"${g[0]}$, {why[0]}", f"${g[0]}$, so {why[1]}"), ("Өгүүлбэрт ямар үйлдэл нуугдаж байна вэ?", "Which operation is hidden in the story?"), [ck])


DAYS = [("Даваа", "Mon"), ("Мягмар", "Tue"), ("Лхагва", "Wed"), ("Пүрэв", "Thu")]


@G.kind("figure", 3, [((12, 15, None, 8), 50), ((None, 9, 14, 16), 60), ((20, None, 11, 14), 63)])
def _(vs, T):
    s = sum(v for v in vs if v)
    v = T - s
    t = [table([d[k] for d in DAYS], [["$x$" if z is None else m(z) for z in vs]]) for k in (0, 1)]
    return P(f"Мөнхөө дөрвөн өдөрт нийт ${T}$ хуудас уншжээ.{t[0]}$x$-ийг олоорой.", f"Munkhuu read ${T}$ pages in four days.{t[1]}Find $x$.", sol("x", v),
             [(sol("x", s), "one-step-only"), (sol("x", T + s), "same-operation"), (sol("x", v + 10), "arith"), (sol("x", T - max(z for z in vs if z)), "term-missed")],
             (f"$x + {s} = {T}$, $x = {T} - {s} = {v}$.",) * 2, ("Мэдэгдэж байгаа гурван тоог нэмээрэй.", "Add the three known numbers."), [f"Eq({' + '.join(str(z or v) for z in vs)}, {T})"])


@G.kind("reverse", 3, [("\\square x = 35", 5, 7, [30, 40, 6], "Eq(7*5, 35)", "35 \\div 5 = 7"), ("x - \\square = 11", 20, 9, [31, 11, 10], "Eq(20 - 9, 11)", "20 - 11 = 9"), ("\\frac{x}{\\square} = 6", 18, 3, [12, 108, 24], "Eq(18/3, 6)", "18 \\div 6 = 3")])
def _(e, x, v, w, ck, st):
    return P(f"${e}$ тэгшитгэлийн шийд $x = {x}$. Хоосон нүдний тоог олоорой.", f"The solution of ${e}$ is $x = {x}$. Find the number in the box.", m(v), [(m(w[0]), "same-operation" if x == 20 else "wrong-operation"), (m(w[1]), "wrong-operation"), (m(w[2]), "wrong-operation" if x == 18 else "arith")],
             same(f"${st}$."), (f"$x$-ийн оронд {W(x, 'acc')} тавиарай.", f"Put ${x}$ in place of $x$."), [ck])


# ---------------------------------------------------------------- H
H = Part("H", 2, ("Алдаа олж засах", "Find and correct the mistake"),
         ("Алдаатай алхмыг олж, асуусан зөв хариуг бичнэ.", "Find the step that went wrong and write the correct answer that is asked for."),
         ("Илэрхийлэл, тэгшитгэл дэх түгээмэл алдааг таньж засах.", "Recognise and correct common mistakes with expressions and equations."),
         ("Алхам бүрийг өмнөхтэй нь жишиж шалгаарай.", "Compare each step with the one before it."))


@H.kind("find-the-mistake", 1, [("Ану", "Anu", 5, 3), ("Тулга", "Tulga", 2, 6), ("Мишээл", "Misheel", 4, 4)])
def _(nm, ne, a, n):
    v = a ** n
    return P(f"{nm} ${a}^{n} = {a*n}$ гэж бичив. Зөв утгыг олоорой.", f"{ne} wrote ${a}^{n} = {a*n}$. Find the correct value.", m(v), [(m(a * n), "base-times-exponent"), (m(a ** (n - 1)), "one-factor-off"), (m(a ** (n + 1)), "one-factor-off"), (m(a + n), "wrong-operation")],
             (f"{nm} суурийг илтгэгчээр үржүүлжээ. ${a}^{n} = {' \\cdot '.join([str(a)] * n)} = {v}$.", f"{ne} multiplied the base by the exponent. ${a}^{n} = {' \\cdot '.join([str(a)] * n)} = {v}$."), ("Илтгэгч юуг заадаг вэ?", "What does the exponent tell you?"), [f"Eq({a}**{n}, {v})", f"Ne({a}*{n}, {v})"])


LN = [("Мөр", "Line"), ("Бодолт", "Working")]


@H.kind("find-the-mistake", 2, [(["100 - 2 \\cdot (3 + 4)^2", "100 - 2 \\cdot 7^2", "100 - 2 \\cdot 14", "100 - 28", "72"], 2, 2, "Eq(100 - 2*(3+4)**2, 2)", 0),
                               (["6 + 4 \\cdot 5 - 3", "10 \\cdot 5 - 3", "50 - 3", "47"], 1, 23, "Eq(6 + 4*5 - 3, 23)", 1),
                               (["36 \\div 6 \\cdot 2 + 1", "36 \\div 12 + 1", "3 + 1", "4"], 1, 13, "Eq(36/6*2 + 1, 13)", 2)])
def _(ls, bad, v, ck, i):
    w = eval(ls[-1])
    fix = ["100 - 2 \\cdot 7^2 = 100 - 2 \\cdot 49 = 100 - 98 = 2", "6 + 4 \\cdot 5 - 3 = 6 + 20 - 3 = 23", "36 \\div 6 \\cdot 2 + 1 = 6 \\cdot 2 + 1 = 13"][i]
    rs = [["$%d$" % (j + 1), m(("= " if j else "") + l)] for j, l in enumerate(ls)]
    t = [table([LN[0][k], LN[1][k]], rs) for k in (0, 1)]
    o = lambda j, r: (f"${j}$-р мөр, ${r}$", f"line ${j}$, ${r}$")
    return P(f"Анхны алдаа хэд дэх мөрөнд гарсан бэ? Мөрийн дугаар ба илэрхийллийн зөв утгыг бичээрэй.{t[0]}", f"Find the first mistake. Give the number of its line and the correct value of the expression.{t[1]}", o(bad + 1, v),
             [(o(bad + 2, v), "wrong-part", ("Алдаа үүнээс өмнө гарсан.", "The mistake was made before this.")), (o(bad + 1, w), "base-times-exponent", ("$72$ бол алдаатай бодолтын хариу. $7^2 = 7 \\cdot 7 = 49$ гэж тооцоод дахин бодоорой.", "$72$ is the answer of the wrong working. Use $7^2 = 7 \\cdot 7 = 49$ and work it out again.")) if i == 0 else (o(bad + 1, w), "left-to-right"), (o(bad, v), "wrong-part", ("Энэ мөр зөв.", "This line is correct.")) if bad > 1 else (o(len(ls), v), "wrong-part", ("Алдаа үүнээс өмнө гарсан.", "The mistake was made before this.")), (o(bad + 1, v + 1), "arith")],
             same(f"${fix}$."), ("Мөр бүрд аль үйлдлийг хийснийг хараарай.", "See which operation was done in each line."), [ck])


@H.kind("find-the-mistake", 2, [("Номин", "Nomin", "5(x + 3)", "5x + 3", "5x + 15", ["5x + 8", "15x"], 5, 3), ("Баяр", "Bayar", "4(2a - 7)", "8a - 7", "8a - 28", ["6a - 28", "8a + 28"], 8, -28), ("Сараа", "Saraa", "3(6 + y)", "18 + y", "18 + 3y", ["9 + 3y", "21y"], 3, 18)])
def _(nm, ne, e, w, g, bad, a, b):
    ck = {"N": "Eq(5*(4 + 3), 5*4 + 15)", "B": "Eq(4*(2*9 - 7), 8*9 - 28)", "S": "Eq(3*(6 + 4), 18 + 3*4)"}[ne[0]]
    return P(f"{nm} ${e} = {w}$ гэж бичив. Баруун талыг засаж бичээрэй.", f"{ne} wrote ${e} = {w}$. Correct the right side.", m(g), [(m(w), "first-term-only"), (m(bad[0]), "wrong-operation"), (m(bad[1]), "unlike-combined" if ne != "Bayar" else "sign-changed")],
             (f"Хаалтан доторх хоёр гишүүнийг хоёуланг нь үржүүлнэ: ${e} = {g}$.", f"Both terms in the bracket are multiplied: ${e} = {g}$."), ("Аль гишүүн үржигдэлгүй үлдсэн бэ?", "Which term was left without multiplying?"), [ck])


@H.kind("find-the-mistake", 2, [("Тэмүүлэн", "Temuulen", "x + 7 = 15", 22, 8, "8 + 7", 15), ("Марал", "Maral", "\\frac{x}{3} = 12", 4, 36, "36/3", 12), ("Билгүүн", "Bilguun", "9x = 18", 9, 2, "9*2", 18)])
def _(nm, ne, e, w, v, ck, r):
    return P(f"{nm} ${e}$ тэгшитгэлийг бодоод $x = {w}$ гэв. Зөв шийдийг олоорой.", f"{ne} solved ${e}$ and got $x = {w}$. Find the correct solution.", sol("x", v), [(sol("x", w), "same-operation" if ne != "Bilguun" else "wrong-operation"), (sol("x", v + 1), "off-by-one"), (sol("x", v + 3), "arith"), (sol("x", abs(v - 1)), "off-by-one")],
             (f"$x = {w}$ утгыг орлуулбал тэнцэхгүй. Урвуу үйлдлээр $x = {v}$ гарна.", f"Substituting $x = {w}$ does not balance the equation. The opposite operation gives $x = {v}$."), ("Түүний хариуг орлуулж шалгаарай.", "Check the answer by substituting it."), [f"Eq({ck}, {r})", f"Ne({ck.replace(str(v), str(w), 1) if ne != 'Bilguun' else '9*9'}, {r})"])


@H.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    q, g, bad, why, ck = [
        (("«$n$ тооноос $5$-аар бага» гэснийг Цэцэг $5 - n$ гэж бичив. Зөв илэрхийллийг бичээрэй.", "Tsetseg wrote “$5$ less than $n$” as $5 - n$. Write the correct expression."), "n - 5", [("5 - n", "order-reversed"), ("n + 5", "sign-changed"), ("5n", "wrong-operation")], ("$n = 20$ бол $15$ гарах ёстой: $20 - 5$.", "If $n = 20$ the answer should be $15$, which is $20 - 5$."), "Eq(20 - 5, 15)"),
        (("«$m$ ба $4$-ийн нийлбэрийг $2$ дахин авсан» гэснийг Ганаа $2m + 4$ гэж бичив. Зөв илэрхийллийг хаалттай бичээрэй.", "Ganaa wrote “$2$ times the sum of $m$ and $4$” as $2m + 4$. Write the correct expression with a bracket."), "2(m + 4)", [("2m + 4", "bracket-missing"), ("(2m + 4)", "bracket-missing"), ("4(m + 2)", "wrong-part")], ("Нийлбэрийг түрүүлж олоод, дараа нь $2$-оор үржүүлнэ.", "The sum comes first, then it is multiplied by $2$."), "Eq(2*(3 + 4), 14)"),
        (("«$b$-г $3$-т хуваасан» гэснийг Оюу $\\frac{3}{b}$ гэж бичив. Зөв илэрхийллийг бичээрэй.", "Oyu wrote “$b$ divided by $3$” as $\\frac{3}{b}$. Write the correct expression."), "\\frac{b}{3}", [("\\frac{3}{b}", "order-reversed"), ("3b", "wrong-operation"), ("b - 3", "wrong-operation")], ("Хуваагдаж буй тоо $b$ хүртвэрт байна.", "The number being divided, $b$, goes on top."), "Eq(12/3, 4)")][i]
    return P(*q, m(g), [(m(a), t) for a, t in bad], (f"${g}$. {why[0]}", f"${g}$. {why[1]}"), ("Үсгийн оронд тоо тавьж үзээрэй.", "Try a number in place of the letter."), [ck])


@H.kind("explain", 3, [(5, 3, "x"), (4, 6, "a"), (7, 2, "n")])
def _(a, b, x):
    s = a + b
    o = lambda p, q: m(f"{p},\\ {q}")
    return P(f"Дөлгөөн ${a}{x} + {b}$ илэрхийллийг хялбарчлаад ${s}{x}$ гэж бичив. ${x} = 2$ үед хоёр илэрхийллийн утгыг олж, энэ нь буруу болохыг харуулаарай. Утгуудыг энэ дарааллаар нь бичээрэй.", f"Dulguun simplified ${a}{x} + {b}$ and wrote ${s}{x}$. Show that this is wrong: find the values of the two expressions when ${x} = 2$. Write them in that order.", o(2 * a + b, 2 * s),
             [(o(2 * s, 2 * s), "unlike-combined"), (o(a * 10 + 2 + b, s * 10 + 2), "digits-joined", joined(a, x)), (o(2 + a + b, 2 + s), "wrong-operation"), (o(2 * a + b, 2 * s + 1), "arith")],
             (f"${a} \\cdot 2 + {b} = {2*a+b}$, харин ${s} \\cdot 2 = {2*s}$. ${a}{x}$ ба ${b}$ төсөөтэй биш.", f"${a} \\cdot 2 + {b} = {2*a+b}$, but ${s} \\cdot 2 = {2*s}$. ${a}{x}$ and ${b}$ are not like terms."), (f"Хоёуланд нь ${x} = 2$ утгыг орлуулаарай.", f"Substitute ${x} = 2$ into both."), [f"Eq({a}*2 + {b}, {2*a+b})", f"Eq({s}*2, {2*s})", f"Ne({2*a+b}, {2*s})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Зүй тогтол хайж, алхам алхмаар бодоорой.", "Look for a pattern and go step by step."),
         ("Зэрэг, илэрхийлэл, тэгшитгэлийг хослуулан хэрэглэх.", "Use powers, expressions and equations together."),
         ("Жижиг тоогоор туршаад дүрмээ олоорой.", "Try small numbers and find the rule."))


@Z.kind("multi-step", 4, [(2, 10), (3, 9), (7, 6)])
def _(a, n):
    v = a ** n % 10
    seq = [a ** j % 10 for j in range(1, 6)]
    pool = [x for x in dict.fromkeys([a * n % 10, *seq, 5]) if x != v]
    return P(f"${a}^{{{n}}}$ тооны сүүлийн цифрийг олоорой.", f"Find the last digit of ${a}^{{{n}}}$.", m(v), [(m(x), "base-times-exponent" if j == 0 else "one-factor-off") for j, x in enumerate(pool)],
             (f"Сүүлийн цифрүүд ${',\\ '.join(map(str, seq))}$ гэж дөрөв тутам давтагдана. ${n}$ дэх нь ${v}$.", f"The last digits go ${',\\ '.join(map(str, seq))}$ and repeat every four steps. Number ${n}$ is ${v}$."), (f"${a}^1$, ${a}^2$, ${a}^3$, ${a}^4$, ${a}^5$ тоонуудын сүүлийн цифрийг бичээрэй.", f"Write the last digits of ${a}^1$, ${a}^2$, ${a}^3$, ${a}^4$ and ${a}^5$."), [f"Eq(Mod({a}**{n}, 10), {v})"])


@Z.kind("multi-step", 4, [(8, 5, 7), (6, 9, 4), (9, 3, 12)])
def _(a, b, c):
    s = f"a + a + a = {3*a}", f"a + b = {a+b}", f"b \\cdot c = {b*c}"
    return P(f"${s[0]}$, ${s[1]}$, ${s[2]}$. $c$-г олоорой.", f"${s[0]}$, ${s[1]}$, ${s[2]}$. Find $c$.", f"$c = {c}$", [(f"$c = {a}$", "one-step-only", ("Энэ нь $a$.", "That is $a$.")), (f"$c = {b}$", "one-step-only", ("Энэ нь $b$.", "That is $b$.")), (f"$c = {b*c-b}$", "wrong-operation"), (f"$c = {c+1}$", "off-by-one")],
             (f"$3a = {3*a}$ тул $a = {a}$. $b = {a+b} - {a} = {b}$. $c = {b*c} \\div {b} = {c}$.", f"$3a = {3*a}$ gives $a = {a}$. Then $b = {a+b} - {a} = {b}$ and $c = {b*c} \\div {b} = {c}$."), ("Нэг үсэгтэй тэгшитгэлээс эхлээрэй.", "Start with the equation that has only one letter."), [f"Eq({a}*3, {3*a})", f"Eq({a} + {b}, {a+b})", f"Eq({b}*{c}, {b*c})"])


@Z.kind("figure", 4, [(10,), (8,), (15,)])
def _(n):
    k = {10: 3, 8: 2, 15: 4}[n]
    v = 4 * n + 4
    cs = [(x, y) for x in range(k + 2) for y in range(k + 2)]
    ins = [(x, y) for x in range(1, k + 1) for y in range(1, k + 1)]
    return P(f"Талдаа ${k}$ нүдтэй будсан квадратыг цагаан нүдээр нэг эгнээ тойруулжээ. Талдаа ${n}$ нүдтэй будсан квадратыг ингэж тойруулахад хэдэн цагаан нүд хэрэгтэй вэ?", f"A shaded square with ${k}$ cells along its side has one ring of white cells around it. How many white cells are needed to go around a shaded square with ${n}$ cells along its side?", m(v),
             [(m(4 * n), "term-missed", ("Дөрвөн булангийн нүдийг орхижээ.", "The four corner cells are missing.")), (m((n + 2) ** 2), "wrong-part", ("Будсан нүднүүдийг хасаагүй байна.", "The shaded cells were not taken away.")), (m(4 * (n + 2)), "term-doubled", ("Булангийн нүдийг хоёр удаа тоолжээ.", "The corner cells were counted twice.")), (m(n * n), "wrong-part")],
             (f"Дөрвөн талын дагуу тус бүр ${n}$, дөрвөн буланд тус бүр $1$ нүд: $4 \\cdot {n} + 4 = {v}$.", f"There are ${n}$ cells along each of four sides and $1$ at each of four corners: $4 \\cdot {n} + 4 = {v}$."), ("Талын дагуух ба булангийн нүдийг тусад нь тоолоорой.", "Count the cells along the sides and at the corners separately."), [f"Eq(({n}+2)**2 - {n}**2, {v})"], fig=cells(cs, set(ins)))


@Z.kind("explain", 4, [(3,), (5,), (7,)])
def _(k):
    e = " + ".join(["n"] + [f"(n + {j})" for j in range(1, k)]) if k < 5 else f"n + (n + 1) + \\ldots + (n + {k-1})"
    c = k * (k - 1) // 2
    g = f"{k}(n + {c//k})"
    return P(f"Хамгийн бага нь $n$ байх дараалсан ${k}$ натурал тоог нэмэв. Нийлбэрийг хялбарчлаад ${k}(\\square + \\square)$ хэлбэрээр бичээрэй.", f"${k}$ consecutive whole numbers are added, and $n$ is the smallest of them. Simplify the sum and write it as ${k}(\\square + \\square)$.", m(g),
             [(m(f"{k}(n + {c})"), "first-term-only", ("Хоёр дахь гишүүнийг хуваагаагүй байна.", "The second term was not divided.")), (m(f"{k}(n + {k})"), "arith"), (m(f"{k}(n + {k-1})"), "arith"), (m(f"{k}(n + {c//k + 3})"), "arith")],
             same(f"${e} = {k}n + {c} = {g}$."), (f"Тоонууд нь $n$, $n + 1$, $n + 2$ гэх мэт, нийт ${k}$ тоо.", f"The numbers are $n$, $n + 1$, $n + 2$ and so on, ${k}$ of them."), [f"Eq({' + '.join(str(10 + j) for j in range(k))}, {k}*(10 + {c//k}))", f"Eq({' + '.join(str(4 + j) for j in range(k))}, {k}*(4 + {c//k}))"])


PARTS = [A, B, C, D, E, Fp, G, H, Z]
