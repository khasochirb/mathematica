# -*- coding: utf-8 -*-
"""Grade 8 · Square roots and cube roots.

Skill: undo a square or a cube: evaluate the root, solve x^2 = p and x^3 = p,
and go from an area to a side and from a volume to an edge.
What goes wrong: halves instead of rooting, forgets the negative solution of
x^2 = p, gives a cube root two signs, roots the units but not the number.
Can do it: finds the length of an edge or a side in a real problem and keeps
only the solution that makes sense.
"""
from bank_kit import WHY, F, P, Part, R, W, big, rat, table
from sympy import Rational as Q

UNIT, PREFIX = "roots", "g8-rt"
TITLE = ("Квадрат ба куб язгуур", "Square Roots and Cube Roots")
BLURB = ("Гүйцэд квадрат ба кубын язгуур, $x^2 = p$ ба $x^3 = p$ тэгшитгэл, талбайгаас тал, эзэлхүүнээс ирмэг олох.",
         "Roots of perfect squares and cubes, equations $x^2 = p$ and $x^3 = p$, and finding a side from an area or an edge from a volume.")
MASTERY = {
    "skill": ("Квадрат ба куб зэргийг буцааж язгуур олж, $x^2 = p$, $x^3 = p$ тэгшитгэл бодож, талбай ба эзэлхүүнээс уртыг гаргана.",
              "Undo squares and cubes, solve $x^2 = p$ and $x^3 = p$, and get a length from an area or a volume."),
    "mistakes": [
        ("Язгуур авахын оронд хоёр эсвэл гуравт хуваах.", "Dividing by two or three instead of taking the root."),
        ("$x^2 = p$ тэгшитгэлийн сөрөг шийдийг мартах.", "Forgetting the negative solution of $x^2 = p$."),
        ("Куб язгуурт хоёр тэмдэгтэй хариу өгөх.", "Giving a cube root two signs."),
        ("$\\sqrt{a + b}$ илэрхийллийг $\\sqrt{a} + \\sqrt{b}$ гэж задлах.", "Splitting $\\sqrt{a + b}$ into $\\sqrt{a} + \\sqrt{b}$."),
        ("Аравтын бутархайн язгуурт таслалыг буруу тавих.", "Misplacing the point in the root of a decimal."),
    ],
    "canDo": ("Бодит бодлогод тал эсвэл ирмэгийн уртыг олж, утга учиртай шийдийг нь сонгоно.",
              "Find a side or an edge in a real problem and keep only the solution that makes sense."),
}
WHY.update({
    "halved": ("Язгуур авахын оронд хоёрт хуваажээ.", "Halved instead of taking the root."),
    "thirded": ("Куб язгуур авахын оронд гуравт хуваажээ.", "Divided by three instead of taking the cube root."),
    "one-root": ("Сөрөг тооны квадрат бас эерэг: хоёр дахь шийдийг мартжээ.", "A negative number squared is positive too: the second solution is missing."),
    "two-cube-roots": ("Сөрөг тооны куб сөрөг байдаг тул ганц шийдтэй.", "The cube of a negative is negative, so there is only one solution."),
    "sign": ("Тэмдгээ шалгаарай.", "Check the sign."),
    "square-for-cube": ("Квадрат ба куб язгуурыг андуурчээ.", "The square root and the cube root are mixed up."),
    "place": ("Таслалын байр буруу. Хариугаа зэрэг дэвшүүлж шалгаарай.", "The point is in the wrong place. Check by raising the answer to the power."),
    "split-sum": ("Нийлбэрийн язгуурыг нэмэгдэхүүн тус бүрээс авч болохгүй.", "The root of a sum is not the sum of the roots."),
    "not-rooted": ("Язгуур авах үлджээ.", "The root still has to be taken."),
    "half-done": ("Зөвхөн хүртвэр эсвэл хуваарийн язгуурыг авчээ.", "Only the top or only the bottom was rooted."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-reason": ("Энэ шалтгаан буруу.", "This reason is not right."),
    "no-real": ("Аль ч бодит тооны квадрат сөрөг биш.", "No real number has a negative square."),
})
C3 = lambda x: R(x, 3)


def square_fig(label):
    return {"mode": "geo", "geo": {"width": 150, "height": 140, "points": [{"id": "a", "x": 30, "y": 120, "hidden": True}, {"id": "b", "x": 125, "y": 120, "hidden": True}, {"id": "c", "x": 125, "y": 25, "hidden": True}, {"id": "d", "x": 30, "y": 25, "hidden": True}],
            "segments": [{"from": "a", "to": "b", "label": "x"}, {"from": "b", "to": "c"}, {"from": "c", "to": "d"}, {"from": "d", "to": "a"}]}}


def cube_fig():
    p = lambda i, x, y: {"id": i, "x": x, "y": y, "hidden": True}
    s = lambda a, b, **k: {"from": a, "to": b, **k}
    return {"mode": "geo", "geo": {"width": 180, "height": 150, "points": [p("a", 30, 130), p("b", 110, 130), p("c", 110, 50), p("d", 30, 50), p("e", 145, 100), p("f", 145, 20), p("g", 65, 20)],
            "segments": [s("a", "b", label="x"), s("b", "c"), s("c", "d"), s("d", "a"), s("b", "e"), s("e", "f"), s("f", "c"), s("f", "g"), s("g", "d")]}}


def pm(a):
    return f"$x = {a},\\ x = -{a}$"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Квадрат язгуур", "Square roots"),
         ("Язгуур тэмдэг сөрөг биш тоог илэрхийлнэ.", "The root sign stands for the root that is not negative."),
         ("Бүхэл тоо, бутархай, аравтын бутархайн квадрат язгуурыг олох.", "Find square roots of integers, fractions and decimals."),
         ("Хариугаа квадрат зэрэгт дэвшүүлж шалгана.", "Check by squaring the answer."))


@A.kind("direct", 1, [(8,), (12,), (15,)])
def _(a):
    n = a * a
    return P(f"${R(n)}$ утгыг олоорой.", f"Find ${R(n)}$.", f"${a}$", [(f"${rat(Q(n,2))}$", "halved"), (f"${a+1}$", "arith"), (f"$-{a}$", "sign", ("Язгуур тэмдэг сөрөг утгыг илэрхийлдэггүй.", "The root sign never stands for the negative value.")), (f"${a-1}$", "arith")],
             (f"${a}^2 = {n}$, иймд ${R(n)} = {a}$.", f"${a}^2 = {n}$, so ${R(n)} = {a}$."), ("Ямар тоог өөрөөр нь үржүүлэх вэ?", "Which number times itself?"), [f"Eq(sqrt({n}), {a})"])


@A.kind("direct", 2, [(4, 9), (5, 7), (10, 11)])
def _(a, b):
    return P(f"${R(F(a*a, b*b))}$ утгыг бутархайгаар бичээрэй.", f"Write ${R(F(a*a, b*b))}$ as a fraction.", f"${F(a, b)}$",
             [(f"${F(a, b*b)}$", "half-done"), (f"${F(a*a, b)}$", "half-done"), (f"${rat(Q(a*a, 2*b*b))}$", "halved"), (f"${F(b, a)}$", "arith", ("Хүртвэр, хуваарийг сольжээ.", "Top and bottom are swapped."))],
             (f"$\\left({F(a, b)}\\right)^2 = {F(a*a, b*b)}$.",) * 2, ("Хүртвэр, хуваариас тус тусад нь язгуур авна.", "Take the root of the top and of the bottom."), [f"Eq(sqrt(Rational({a*a},{b*b})), Rational({a},{b}))"])


@A.kind("direct", 2, [("0.36", "0.6"), ("0.0049", "0.07"), ("1.21", "1.1")])
def _(n, r):
    v = Q(r)
    sh = lambda q: str(float(q)).rstrip("0").rstrip(".")
    return P(f"${R(n)}$ утгыг олоорой.", f"Find ${R(n)}$.", f"${r}$",
             [(f"${sh(v/10)}$", "place"), (f"${sh(v*10)}$", "place"), (f"${sh(Q(n)/2)}$", "halved")],
             (f"${r}^2 = {n}$. Үржвэрийн таслалын хойших цифрийн тоо хоёр дахин олон байна.", f"${r}^2 = {n}$. The product has twice as many decimal places."), ("Хариугаа өөрөөр нь үржүүлж шалгаарай.", "Multiply your answer by itself to check."), [f"Eq(Rational('{r}')**2, Rational('{n}'))"])


@A.kind("multi-step", 2, [(9, 16), (36, 64), (25, 144)])
def _(a, b):
    from math import isqrt
    s, t = isqrt(a + b), isqrt(a) + isqrt(b)
    return P(f"${R(f'{a} + {b}')}$ ба ${R(a)} + {R(b)}$ хоёрын утгыг олоорой. Тэнцүү юу?", f"Find ${R(f'{a} + {b}')}$ and ${R(a)} + {R(b)}$. Are they equal?", (f"үгүй, ${s}$ ба ${t}$", f"no, ${s}$ and ${t}$"),
             [((f"тийм, хоёулаа ${t}$", f"yes, both are ${t}$"), "split-sum"), ((f"тийм, хоёулаа ${s}$", f"yes, both are ${s}$"), "split-sum"), ((f"үгүй, ${a+b}$ ба ${t}$", f"no, ${a+b}$ and ${t}$"), "not-rooted")],
             (f"${R(a+b)} = {s}$, харин ${isqrt(a)} + {isqrt(b)} = {t}$.", f"${R(a+b)} = {s}$, but ${isqrt(a)} + {isqrt(b)} = {t}$."), ("Эхнийхэд язгуур дотор эхэлж нэмнэ.", "In the first one, add under the root first."), [f"Eq(sqrt({a+b}), {s})", f"Eq(sqrt({a})+sqrt({b}), {t})"])


@A.kind("multi-step", 2, [(5, 49, 3, 16), (4, 81, 2, 25), (6, 9, 5, 4)])
def _(p, a, q, b):
    from math import isqrt
    x, y = isqrt(a), isqrt(b)
    v = p * x - q * y
    return P(f"Бодоорой: ${p}{R(a)} - {q}{R(b)}$", f"Work out: ${p}{R(a)} - {q}{R(b)}$", f"${v}$",
             [(f"${p*x+q*y}$", "sign"), (f"${p*a-q*b}$", "not-rooted"), (f"${(p-q)*(x-y)}$", "arith", ("Коэффициентуудыг тусад нь хасаж болохгүй.", "The coefficients cannot be subtracted on their own.")), (f"${v+1}$", "arith")],
             (f"${p} \\cdot {x} - {q} \\cdot {y} = {p*x} - {q*y} = {v}$.",) * 2, ("Эхлээд хоёр язгуурыг ол.", "Find the two roots first."), [f"Eq({p}*sqrt({a})-{q}*sqrt({b}), {v})"])


@A.kind("reverse", 1, [(7, 0), (11, 0), (20, 0)])
def _(a, _z):
    return P(f"${R('n')} = {a}$ бол $n$-ийг олоорой.", f"If ${R('n')} = {a}$, find $n$.", f"${a*a}$", [(f"${2*a}$", "halved", ("Квадрат зэрэгт дэвшүүлнэ, хоёроор үржүүлэхгүй.", "Square it, do not double it.")), (f"${a}$", "not-rooted", ("Квадрат зэрэгт дэвшүүлэх үлджээ.", "It still has to be squared.")), (f"${a**3}$", "square-for-cube"), (f"${a*a+a}$", "arith")],
             (f"$n = {a}^2 = {a*a}$.",) * 2, ("Хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Square both sides."), [f"Eq(sqrt({a*a}), {a})"])


@A.kind("open", 2, [(100, 150), (200, 260), (300, 400)])
def _(lo, hi):
    from math import isqrt
    s = [k * k for k in range(1, 40) if lo < k * k < hi]
    j = lambda o: "$" + ",\\ ".join(map(str, o)) + "$"
    r = [isqrt(x) for x in s]
    return P(f"${lo}$-аас их, ${hi}$-аас бага бүх гүйцэд квадратыг бичээрэй.".replace(f"${lo}$-аас", W(lo, "abl")).replace(f"${hi}$-аас", W(hi, "abl")), f"List every perfect square greater than ${lo}$ and less than ${hi}$.", j(s),
             [(j(s[1:]), "arith", ("Нэг нь дутуу.", "One is missing.")), (j([(r[0]-1)**2] + s), "arith", ("Эхний тоо нь доод хязгаараас их биш.", "The first number is not above the lower bound.")), (j(s + [(r[-1]+1)**2]), "arith", ("Сүүлийн тоо дээд хязгаараас хэтэрчээ.", "The last number is above the upper bound."))],
             (", ".join(f"${k}^2 = {k*k}$" for k in r) + ".",) * 2, (f"${r[0]}^2$ хэд вэ?", f"What is ${r[0]}^2$?"), [f"{lo} < {s[0]}", f"{s[-1]} < {hi}", f"{(r[0]-1)**2} <= {lo}", f"{(r[-1]+1)**2} >= {hi}"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Куб язгуур", "Cube roots"),
         ("Куб язгуур сөрөг тооноос ч гарна.", "A negative number has a cube root too."),
         ("Бүхэл тоо, бутархай, сөрөг тооны куб язгуурыг олох.", "Find cube roots of integers, fractions and negatives."),
         ("Хариугаа гурван удаа үржүүлж шалгана.", "Check by using the answer as a factor three times."))


@B.kind("direct", 1, [(4,), (5,), (7,)])
def _(a):
    n = a**3
    return P(f"${C3(n)}$ утгыг олоорой.", f"Find ${C3(n)}$.", f"${a}$", [(f"${rat(Q(n,3))}$", "thirded"), (f"${a+2}$", "arith"), (f"${a*a}$", "square-for-cube"), (f"${a+1}$", "arith")],
             (f"${a}^3 = {n}$.",) * 2, ("Ямар тоог гурван удаа үржүүлэх вэ?", "Which number used three times?"), [f"Eq({a}**3, {n})"])


@B.kind("direct", 2, [(2,), (6,), (10,)])
def _(a):
    n = a**3
    return P(f"${C3(-n)}$ утгыг олоорой. Яагаад сөрөг тооноос куб язгуур авч болох вэ?", f"Find ${C3(-n)}$. Why can a negative number have a cube root?", (f"$-{a}$, сөрөг тооны куб сөрөг", f"$-{a}$, a negative cubed is negative"),
             [((f"${a}$, тэмдэг алга болно", f"${a}$, the sign disappears"), "sign"), (("байхгүй, сөрөг тоо язгуургүй", "none, negatives have no roots"), "no-real", ("Энэ нь квадрат язгуурт үнэн, куб язгуурт биш.", "That is true for square roots, not for cube roots.")), ((f"$-{rat(Q(n,3))}$, гуравт хуваана", f"$-{rat(Q(n,3))}$, divide by three"), "thirded")],
             (f"$(-{a})^3 = -{n}$.",) * 2, ("Сөрөг тоог гурван удаа үржүүлбэл тэмдэг нь ямар болох вэ?", "What sign does a negative used three times give?"), [f"Eq((-{a})**3, {-n})"])


@B.kind("direct", 2, [(2, 3), (3, 5), (4, 7)])
def _(a, b):
    return P(f"${C3(F(a**3, b**3))}$ утгыг бутархайгаар бичээрэй.", f"Write ${C3(F(a**3, b**3))}$ as a fraction.", f"${F(a, b)}$",
             [(f"${F(a, b**3)}$", "half-done"), (f"${F(a**3, b)}$", "half-done"), (f"${rat(Q(a**3, 3*b**3))}$", "thirded"), (f"${F(a*a, b*b)}$", "square-for-cube")],
             (f"${a}^3 = {a**3}$, ${b}^3 = {b**3}$.",) * 2, ("Хүртвэр, хуваарийг тусад нь авч үзээрэй.", "Look at the top and the bottom separately."), [f"Eq(Rational({a},{b})**3, Rational({a**3},{b**3}))"])


@B.kind("compare", 2, [(64, 8, 4), (729, 27, 9), (1, 1, 1)])
def _(n, s, c):
    ans = (f"${R(n)} = {s}$, ${C3(n)} = {c}$",) * 2 if n > 1 else ("хоёулаа $1$", "both are $1$")
    w = [((f"${R(n)} = {c}$, ${C3(n)} = {s}$",) * 2, "square-for-cube"), ((f"${R(n)} = {rat(Q(n,2))}$, ${C3(n)} = {rat(Q(n,3))}$",) * 2, "halved"), ((f"${R(n)} = {s}$, ${C3(n)} = {s}$",) * 2, "square-for-cube")] if n > 1 else \
        [((f"${R(1)} = {F(1,2)}$, ${C3(1)} = {F(1,3)}$",) * 2, "halved"), (("хоёулаа $0$", "both are $0$"), "arith"), ((f"${R(1)} = 1$, ${C3(1)} = -1$",) * 2, "sign")]
    return P(f"${n}$ тооны квадрат язгуур ба куб язгуурыг хоёуланг нь олоорой.", f"Find both the square root and the cube root of ${n}$.", ans, w,
             (f"${s}^2 = {n}$, ${c}^3 = {n}$.",) * 2, ("Нэг тоо гүйцэд квадрат ба куб хоёулаа байж болно.", "A number can be a perfect square and a perfect cube."), [f"Eq({s}**2, {n})", f"Eq({c}**3, {n})"])


@B.kind("multi-step", 2, [(125, 36, 1), (27, 100, -1), (8, 81, 1)])
def _(n, m, s):
    from math import isqrt
    a, b = round(n ** (1/3)), isqrt(m)
    v = a + s * b
    o = "+" if s > 0 else "-"
    return P(f"Бодоорой: ${C3(n)} {o} {R(m)}$", f"Work out: ${C3(n)} {o} {R(m)}$", f"${v}$", [(f"${a - s*b}$", "sign"), (f"${isqrt(n) + s*b}$", "square-for-cube"), (f"${n + s*m}$", "not-rooted"), (f"${v+2}$", "arith")],
             (f"${a} {o} {b} = {v}$.",) * 2, ("Язгуур бүрийн зэргийг анхаараарай.", "Notice which kind of root each one is."), [f"Eq({a}**3, {n})", f"Eq({b}**2, {m})", f"Eq({a} + ({s*b}), {v})"])


@B.kind("reverse", 1, [(3,), (-4,), (9,)])
def _(a):
    return P(f"${C3('n')} = {a}$ бол $n$-ийг олоорой.", f"If ${C3('n')} = {a}$, find $n$.", f"${a**3}$", [(f"${3*a}$", "thirded", ("Куб зэрэгт дэвшүүлнэ, гурваар үржүүлэхгүй.", "Cube it, do not multiply by three.")), (f"${a*a}$", "square-for-cube"), (f"${-a**3}$", "sign"), (f"${a**3 + a}$", "arith")],
             (f"$n = ({a})^3 = {a**3}$." if a < 0 else f"$n = {a}^3 = {a**3}$.",) * 2, ("Хоёр талыг куб зэрэгт дэвшүүлээрэй.", "Cube both sides."), [f"Eq(({a})**3, {a**3})"])


@B.kind("explain", 3, [(20, 2, 3), (50, 3, 4), (100, 4, 5)])
def _(n, a, b):
    return P(f"${C3(n)}$ дараалсан аль хоёр бүхэл тооны хооронд орших вэ? Кубуудаар үндэслээрэй.", f"Between which two consecutive integers is ${C3(n)}$? Use cubes to justify.", f"${a} < {C3(n)} < {b}$",
             [(f"${a+1} < {C3(n)} < {b+1}$", "arith"), (f"${n//3} < {C3(n)} < {n//3+1}$", "thirded"), (f"${int(n**.5)} < {C3(n)} < {int(n**.5)+1}$", "square-for-cube"), (f"${a-1} < {C3(n)} < {a}$", "arith")],
             (f"${a}^3 = {a**3} < {n} < {b**3} = {b}^3$.",) * 2, ("Эхний таван тооны кубыг бичээрэй.", "Write the cubes of the first five numbers."), [f"{a**3} < {n}", f"{n} < {b**3}"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: хэдэн шийдтэй вэ?", "Drill: how many solutions?"),
         ("Тэгшитгэлийг бодох шаардлагагүй. Зөвхөн бодит шийдийн тоог хэлж, учрыг бичнэ.", "Do not solve. Say only how many real solutions there are, and why."),
         ("Бодохоосоо өмнө шийдийн тоог таних.", "Recognise the number of solutions before solving."),
         ("Квадратад тэмдэг чухал. Кубд үргэлж нэг шийд.", "For squares the sign matters. A cube always has one."))
NSOL = {2: ("хоёр, эерэг ба сөрөг", "two, one positive and one negative"), 1: ("нэг, тэг", "one, zero"), 0: ("шийдгүй, квадрат сөрөг байж болохгүй", "none, a square cannot be negative"), 3: ("нэг, куб тэмдгээ хадгална", "one, a cube keeps its sign")}


def nsol(eq, k, why, hint, check):
    return P(f"${eq}$ тэгшитгэл хэдэн бодит шийдтэй вэ? Яагаад?", f"How many real solutions does ${eq}$ have? Why?", NSOL[k], [(NSOL[j], {2: "one-root", 1: "arith", 0: "no-real", 3: "two-cube-roots"}[k], w) for j, w in [(2, ("Хоёр шийд гарахын тулд квадрат эерэг тоотой тэнцэх ёстой.", "Two solutions need a square equal to a positive number.")), (1, ("Тэг энэ тэгшитгэлийг хангахгүй.", "Zero does not satisfy it.")), (0, ("Энд шийд байгаа.", "There is a solution here.")), (3, ("Энэ нь куб тэгшитгэл биш.", "This is not a cube."))] if j != k], why, hint, check)


@C.kind("stripped-drill", 1, [(25,), (3,), (0.04,)])
def _(p):
    return nsol(f"x^2 = {p}", 2, (f"${p} > 0$. Эерэг тоо ба түүний эсрэг тоо ижил квадраттай.", f"${p} > 0$. A number and its opposite have the same square."), ("Баруун тал эерэг үү?", "Is the right side positive?"), [f"{p} > 0"])


@C.kind("stripped-drill", 1, [(16,), (7,), (100,)])
def _(p):
    return nsol(f"x^2 = -{p}", 0, (f"Ямар ч бодит тооны квадрат $0$-ээс багагүй, харин $-{p} < 0$.", f"The square of any real number is at least $0$, but $-{p} < 0$."), ("Сөрөг тооны квадрат ямар тэмдэгтэй вэ?", "What sign does the square of a negative have?"), [f"-{p} < 0"])


@C.kind("stripped-drill", 1, [(27,), (10,), (64,)])
def _(p):
    return nsol(f"x^3 = -{p}", 3, (f"$x^3$ нь $x$-тэй ижил тэмдэгтэй. Баруун тал $-{p}$, иймд $x$ нэг, сөрөг.", f"$x^3$ has the same sign as $x$. The right side is $-{p}$, so there is one negative $x$."), ("Эерэг $x$ сөрөг куб өгөх үү?", "Can a positive $x$ give a negative cube?"), [f"(-1)**3*{p} < 0"])


@C.kind("stripped-drill", 2, [(9, 9), (15, 15), (4, 4)])
def _(a, b):
    return nsol(f"x^2 + {a} = {b}", 1, (f"$x^2 = {b} - {a} = 0$, зөвхөн $x = 0$.", f"$x^2 = {b} - {a} = 0$, only $x = 0$."), ("Эхлээд $x^2$-ыг ганцааранг нь үлдээнэ.", "Get $x^2$ alone first."), [f"Eq({b}-{a}, 0)"])


@C.kind("stripped-drill", 2, [(20, 11), (8, 5), (30, 6)])
def _(a, b):
    return nsol(f"x^2 + {a} = {b}", 0, (f"$x^2 = {b} - {a} = {b-a}$, сөрөг.", f"$x^2 = {b} - {a} = {b-a}$, which is negative."), ("$x^2$ юутай тэнцэх вэ?", "What does $x^2$ equal?"), [f"{b}-{a} < 0"])


@C.kind("stripped-drill", 2, [(6, 42), (13, 14), (1, 50)])
def _(a, b):
    return nsol(f"x^2 + {a} = {b}", 2, (f"$x^2 = {b} - {a} = {b-a}$, эерэг.", f"$x^2 = {b} - {a} = {b-a}$, which is positive."), ("$x^2$ юутай тэнцэх вэ?", "What does $x^2$ equal?"), [f"{b}-{a} > 0"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Квадратын тэгшитгэл", "Equations with a square"),
         ("$x^2$-ыг ганцааранг нь үлдээгээд хоёр шийдийг бичнэ.", "Get $x^2$ alone, then write both solutions."),
         ("$x^2 = p$ хэлбэрт шилжүүлж бодох.", "Reduce to $x^2 = p$ and solve."),
         ("Язгуур авахад $\\pm$ тэмдгийг мартаж болохгүй.", "When you take the root, remember $\\pm$."))


def sqw(a, n):
    return [(f"$x = {a}$", "one-root"), (f"$x = {rat(Q(n,2))}$", "halved"), (f"$x = -{a}$", "one-root"), (f"$x = {a+1},\\ x = -{a+1}$", "arith")]


@D.kind("direct", 1, [(6,), (9,), (13,)])
def _(a):
    n = a * a
    return P(f"$x^2 = {n}$ тэгшитгэлийг бодоорой.", f"Solve $x^2 = {n}$.", pm(a), sqw(a, n), (f"${a}^2 = {n}$, $(-{a})^2 = {n}$.",) * 2, ("Хоёр шийд бий.", "There are two solutions."), [f"Eq({a}**2, {n})", f"Eq((-{a})**2, {n})"])


@D.kind("direct", 2, [(17,), (30,), (6,)])
def _(n):
    return P(f"$x^2 = {n}$ тэгшитгэлийн шийдийг язгууртай, яг утгаар бичээрэй.", f"Solve $x^2 = {n}$. Leave the answer exact, with a root.", f"$x = {R(n)},\\ x = -{R(n)}$", [(f"$x = {R(n)}$", "one-root"), (f"$x = {rat(Q(n,2))},\\ x = -{rat(Q(n,2))}$", "halved"), (f"$x = {n*n}$", "not-rooted", ("Квадрат зэрэгт дэвшүүлжээ.", "Squared instead of rooted."))],
             (f"${n}$ гүйцэд квадрат биш тул язгуурыг хэвээр үлдээнэ.", f"${n}$ is not a perfect square, so leave the root as it is."), ("Ойролцоо утга шаардлагагүй.", "No rounding is needed."), [f"Eq(sqrt({n})**2, {n})"])


@D.kind("multi-step", 2, [(3, 5), (5, 2), (2, 8)])
def _(k, a):
    n = k * a * a
    return P(f"${k}x^2 = {n}$ тэгшитгэлийг бодоорой.", f"Solve ${k}x^2 = {n}$.", pm(a), [(f"$x = {a}$", "one-root"), (f"$x = {a*a},\\ x = -{a*a}$", "not-rooted"), (f"$x = {R(n)},\\ x = -{R(n)}$", "arith", (f"Эхлээд коэффициентод хуваана.", "Divide by the coefficient first."))],
             (f"$x^2 = {n} \\div {k} = {a*a}$, $x = \\pm {a}$.",) * 2, ("Эхлээд коэффициентод хуваана.", "Divide by the coefficient first."), [f"Eq({k}*{a}**2, {n})", f"Eq({k}*(-{a})**2, {n})"])


@D.kind("multi-step", 2, [(7, 4), (-5, 6), (12, 10)])
def _(c, a):
    r = a * a + c
    o = f"+ {c}" if c > 0 else f"- {-c}"
    return P(f"$x^2 {o} = {r}$ тэгшитгэлийг бодоорой.", f"Solve $x^2 {o} = {r}$.", pm(a), [(f"$x = {a}$", "one-root"), (f"$x = {R(r)},\\ x = -{R(r)}$", "arith", ("Эхлээд сул гишүүнийг нөгөө талд шилжүүлнэ.", "Move the constant first.")), (f"$x = {a*a},\\ x = -{a*a}$", "not-rooted")],
             (f"$x^2 = {a*a}$, $x = \\pm {a}$.",) * 2, ("$x^2$-ыг ганцааранг нь үлдээгээрэй.", "Get $x^2$ alone."), [f"Eq({a}**2 + ({c}), {r})"])


@D.kind("multi-step", 3, [(4, 25), (9, 16), (49, 4)])
def _(k, m):
    from math import isqrt
    a, b = isqrt(m), isqrt(k)
    v = rat(Q(a, b))
    return P(f"${k}x^2 - {m} = 0$ тэгшитгэлийг бодоорой.", f"Solve ${k}x^2 - {m} = 0$.", f"$x = {v},\\ x = -{v}$", [(f"$x = {v}$", "one-root"), (f"$x = {rat(Q(b,a))},\\ x = -{rat(Q(b,a))}$", "arith", ("Хуваалтыг урвуу хийжээ.", "The division is upside down.")), (f"$x = {rat(Q(m,k))},\\ x = -{rat(Q(m,k))}$", "not-rooted")],
             (f"$x^2 = {F(m, k)}$, $x = \\pm {v}$.",) * 2, ("$x^2$ ямар бутархайтай тэнцэх вэ?", "Which fraction does $x^2$ equal?"), [f"Eq({k}*Rational({a},{b})**2 - {m}, 0)"])


@D.kind("reverse", 2, [(7,), (12,), (5,)])
def _(a):
    return P(f"Шийд нь ${a}$ ба $-{a}$ байх $x^2 = p$ хэлбэртэй тэгшитгэл бичээрэй.", f"Write an equation of the form $x^2 = p$ with solutions ${a}$ and $-{a}$.", f"$x^2 = {a*a}$", [(f"$x^2 = {a}$", "not-rooted", ("Шийдийг орлуулж шалгаарай.", "Substitute a solution to check.")), (f"$x^2 = {2*a}$", "halved"), (f"$x^2 = -{a*a}$", "sign"), (f"$x^2 = {a*a+1}$", "arith")],
             (f"${a}^2 = (-{a})^2 = {a*a}$, иймд $p = {a*a}$.", f"${a}^2 = (-{a})^2 = {a*a}$, so $p = {a*a}$."), ("Шийдийг $x$-ийн оронд орлуулаарай.", "Put a solution in place of $x$."), [f"Eq({a}**2, {a*a})", f"Eq((-{a})**2, {a*a})"])


@D.kind("multi-step", 3, [(3, 7), (1, 4), (6, 9)])
def _(h, a):
    u, v = h + a, h - a
    return P(f"$(x - {h})^2 = {a*a}$ тэгшитгэлийг бодоорой.", f"Solve $(x - {h})^2 = {a*a}$.", f"$x = {u},\\ x = {v}$", [(f"$x = {u}$", "one-root"), (f"$x = {a},\\ x = -{a}$", "arith", ("Энэ нь хаалтан доторх утга. $x$-ийг олох үлджээ.", "Those are the values of the bracket. $x$ is still to be found.")), (f"$x = {-v},\\ x = {-u}$", "sign")],
             (f"$x - {h} = {a}$ эсвэл $x - {h} = -{a}$. $x = {u}$, $x = {v}$.", f"$x - {h} = {a}$ or $x - {h} = -{a}$. $x = {u}$, $x = {v}$."), ("Хаалтыг нэг тоо гэж үзээрэй.", "Treat the bracket as one number."), [f"Eq(({u}-{h})**2, {a*a})", f"Eq(({v}-{h})**2, {a*a})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Кубын тэгшитгэл", "Equations with a cube"),
         ("$x^3$-ыг ганцааранг нь үлдээгээд куб язгуур авна.", "Get $x^3$ alone, then take the cube root."),
         ("$x^3 = p$ хэлбэрт шилжүүлж бодох.", "Reduce to $x^3 = p$ and solve."),
         ("Нэг л шийд гарна. Тэмдэг нь $p$-ийн тэмдэгтэй ижил.", "There is just one solution, with the sign of $p$."))


def cbw(a):
    n = a**3
    return [(f"$x = {a},\\ x = {-a}$", "two-cube-roots"), (f"$x = {rat(Q(n,3))}$", "thirded"), (f"$x = {-a}$", "sign"), (f"$x = {a*a}$", "square-for-cube"), (f"$x = {a+1}$", "arith")]


@E.kind("direct", 1, [(3,), (6,), (8,)])
def _(a):
    return P(f"$x^3 = {a**3}$ тэгшитгэлийг бодоорой.", f"Solve $x^3 = {a**3}$.", f"$x = {a}$", cbw(a), (f"${a}^3 = {a**3}$. Сөрөг тооны куб сөрөг тул өөр шийдгүй.", f"${a}^3 = {a**3}$. A negative cubed is negative, so there is no other solution."), ("Хэдэн шийдтэй вэ?", "How many solutions are there?"), [f"Eq({a}**3, {a**3})", f"Ne((-{a})**3, {a**3})"])


@E.kind("direct", 2, [(-5,), (-2,), (-10,)])
def _(a):
    return P(f"$x^3 = {a**3}$ тэгшитгэлийг бодоорой.", f"Solve $x^3 = {a**3}$.", f"$x = {a}$", [(f"$x = {-a}$", "sign"), (("шийдгүй", "no solution"), "no-real", ("Энэ нь квадратад үнэн, кубд биш.", "That is true for squares, not for cubes.")), (f"$x = {-a},\\ x = {a}$", "two-cube-roots")],
             (f"$({a})^3 = {a**3}$.",) * 2, ("Сөрөг тоог гурван удаа үржүүлээд үзээрэй.", "Use a negative number three times."), [f"Eq(({a})**3, {a**3})"])


@E.kind("multi-step", 2, [(2, 4), (5, 3), (4, -2)])
def _(k, a):
    n = k * a**3
    return P(f"${k}x^3 = {n}$ тэгшитгэлийг бодоорой.", f"Solve ${k}x^3 = {n}$.", f"$x = {a}$", [(f"$x = {a**3}$", "not-rooted"), (f"$x = {-a}$", "sign"), (f"$x = {abs(a)},\\ x = -{abs(a)}$", "two-cube-roots"), (f"$x = {rat(Q(n, 3*k))}$", "thirded")],
             (f"$x^3 = {n} \\div {k} = {a**3}$, $x = {a}$.",) * 2, ("Эхлээд коэффициентод хуваана.", "Divide by the coefficient first."), [f"Eq({k}*({a})**3, {n})"])


@E.kind("multi-step", 2, [(9, 5), (-20, 3), (100, -4)])
def _(c, a):
    r = a**3 + c
    o = f"+ {c}" if c > 0 else f"- {-c}"
    return P(f"$x^3 {o} = {r}$ тэгшитгэлийг бодоорой.", f"Solve $x^3 {o} = {r}$.", f"$x = {a}$", [(f"$x = {-a}$", "sign"), (f"$x = {a**3}$", "not-rooted"), (f"$x = {abs(a)},\\ x = -{abs(a)}$", "two-cube-roots"), (f"$x = {C3(r)}$", "arith", ("Эхлээд сул гишүүнийг шилжүүлнэ.", "Move the constant first."))],
             (f"$x^3 = {a**3}$, $x = {a}$.",) * 2, ("$x^3$-ыг ганцааранг нь үлдээгээрэй.", "Get $x^3$ alone."), [f"Eq(({a})**3 + ({c}), {r})"])


@E.kind("direct", 2, [(2, 5), (1, 4), (3, 10)])
def _(a, b):
    n, d = a**3, b**3
    return P(f"$x^3 = {F(n, d)}$ тэгшитгэлийг бодоорой.", f"Solve $x^3 = {F(n, d)}$.", f"$x = {F(a, b)}$", [(f"$x = {F(a, b)},\\ x = -{F(a, b)}$", "two-cube-roots"), (f"$x = {rat(Q(n, 3*d))}$", "thirded"), (f"$x = {F(a*a, b*b)}$", "square-for-cube"), (f"$x = {F(a, d)}$", "half-done")],
             (f"$\\left({F(a, b)}\\right)^3 = {F(n, d)}$.",) * 2, ("Хүртвэр ба хуваариас тусад нь куб язгуур авна.", "Take the cube root of the top and of the bottom."), [f"Eq(Rational({a},{b})**3, Rational({n},{d}))"])


@E.kind("compare", 3, [(64, 8, 4), (4096, 64, 16), (729, 27, 9)])
def _(n, s, c):
    A_ = (f"$\\pm {s}$ ба ${c}$", f"$\\pm {s}$ and ${c}$")
    return P(f"$x^2 = {n}$ ба $x^3 = {n}$ тэгшитгэлийг бодож, шийдүүдийг нь жишээрэй.", f"Solve $x^2 = {n}$ and $x^3 = {n}$ and compare the solutions.", A_,
             [((f"${s}$ ба ${c}$", f"${s}$ and ${c}$"), "one-root"), ((f"$\\pm {s}$ ба $\\pm {c}$", f"$\\pm {s}$ and $\\pm {c}$"), "two-cube-roots"), ((f"${s}$ ба $\\pm {c}$", f"${s}$ and $\\pm {c}$"), "two-cube-roots")],
             (f"$(\\pm {s})^2 = {n}$, харин ${c}^3 = {n}$, $(-{c})^3 = -{n}$.", f"$(\\pm {s})^2 = {n}$, but ${c}^3 = {n}$ and $(-{c})^3 = -{n}$."), ("Аль нь хоёр шийдтэй вэ?", "Which one has two solutions?"), [f"Eq({s}**2, {n})", f"Eq({c}**3, {n})", f"Eq((-{c})**3, -{n})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Талбай ба эзэлхүүн", "Areas and volumes"),
          ("Хариуг нэгжтэй нь бичнэ. Урт сөрөг байж болохгүй.", "Answer with units. A length cannot be negative."),
          ("Талбайгаас тал, эзэлхүүнээс ирмэг олох.", "Find a side from an area and an edge from a volume."),
          ("Тал нь квадрат язгуур, ирмэг нь куб язгуур.", "A side is a square root, an edge is a cube root."))


@G_.kind("figure", 1, [(121, 11), (196, 14), (225, 15)])
def _(n, a):
    return P(f"Квадратын талбай ${n}$ см². Талын урт $x$-ийг олоорой.", f"The area of the square is ${n}$ cm². Find the side $x$.", (f"${a}$ см", f"${a}$ cm"), [((f"${rat(Q(n,4))}$ см", f"${rat(Q(n,4))}$ cm"), "arith", ("Дөрөвт хуваах нь периметрт тохирно.", "Dividing by four suits a perimeter.")), ((f"${rat(Q(n,2))}$ см", f"${rat(Q(n,2))}$ cm"), "halved"), ((f"${a}$ см эсвэл $-{a}$ см", f"${a}$ cm or $-{a}$ cm"), "sign", ("Урт сөрөг байж болохгүй.", "A length cannot be negative."))],
             (f"$x^2 = {n}$, $x = {a}$ см. Сөрөг шийд урт болохгүй.", f"$x^2 = {n}$, $x = {a}$ cm. The negative solution is not a length."), ("Квадратын талбай $x^2$.", "The area of a square is $x^2$."), [f"Eq({a}**2, {n})"], fig=square_fig(n))


@G_.kind("figure", 1, [(343, 7), (216, 6), (512, 8)])
def _(n, a):
    return P(f"Кубын эзэлхүүн ${n}$ см³. Ирмэгийн урт $x$-ийг олоорой.", f"The volume of the cube is ${n}$ cm³. Find the edge $x$.", (f"${a}$ см", f"${a}$ cm"), [((f"${rat(Q(n,3))}$ см", f"${rat(Q(n,3))}$ cm"), "thirded"), ((f"${rat(Q(n,6))}$ см", f"${rat(Q(n,6))}$ cm"), "arith", ("Зургаад хуваах нь гадаргуутай холбоотой.", "Dividing by six is about the surface.")), ((f"${a*a}$ см", f"${a*a}$ cm"), "square-for-cube"), ((f"${a+1}$ см", f"${a+1}$ cm"), "arith")],
             (f"$x^3 = {n}$, $x = {C3(n)} = {a}$ см.", f"$x^3 = {n}$, $x = {C3(n)} = {a}$ cm."), ("Кубын эзэлхүүн $x^3$.", "The volume of a cube is $x^3$."), [f"Eq({a}**3, {n})"], fig=cube_fig())


@G_.kind("multi-step", 2, [(64, 8), (144, 12), (400, 20)])
def _(n, a):
    return P(f"Талбай нь ${n}$ м² квадрат хашааг тойруулан утас татна. Хэдэн метр утас хэрэгтэй вэ?", f"A square yard of area ${n}$ m² gets a wire all the way round. How many metres of wire are needed?", (f"${4*a}$ м", f"${4*a}$ m"), [((f"${a}$ м", f"${a}$ m"), "arith", ("Энэ нь зөвхөн нэг тал.", "That is only one side.")), ((f"${2*n}$ м", f"${2*n}$ m"), "halved"), ((f"${2*a}$ м", f"${2*a}$ m"), "arith", ("Квадрат дөрвөн талтай.", "A square has four sides.")), ((f"${4*n}$ м", f"${4*n}$ m"), "not-rooted")],
             (f"Тал ${R(n)} = {a}$ м. Периметр $4 \\cdot {a} = {4*a}$ м.", f"The side is ${R(n)} = {a}$ m. The perimeter is $4 \\cdot {a} = {4*a}$ m."), ("Эхлээд талыг ол.", "Find the side first."), [f"Eq(4*sqrt({n}), {4*a})"])


@G_.kind("multi-step", 3, [(125, 5), (64, 4), (1000, 10)])
def _(n, a):
    return P(f"Куб савны эзэлхүүн ${n}$ дм³. Бүх талыг нь гаднаас нь будахад хэдэн дм² талбай будах вэ?", f"A closed cube-shaped box has volume ${n}$ dm³. How many dm² must be painted to cover all its faces?", (f"${6*a*a}$ дм²", f"${6*a*a}$ dm²"), [((f"${a*a}$ дм²", f"${a*a}$ dm²"), "arith", ("Энэ нь зөвхөн нэг тал.", "That is only one face.")), ((f"${4*a*a}$ дм²", f"${4*a*a}$ dm²"), "arith", ("Куб зургаан талтай.", "A cube has six faces.")), ((f"${6*a}$ дм²", f"${6*a}$ dm²"), "arith", ("Ирмэгийг квадрат зэрэгт дэвшүүлээгүй байна.", "The edge was not squared.")), ((f"${6*n}$ дм²", f"${6*n}$ dm²"), "not-rooted")],
             (f"Ирмэг ${C3(n)} = {a}$ дм. $6 \\cdot {a}^2 = {6*a*a}$ дм².", f"The edge is ${C3(n)} = {a}$ dm. $6 \\cdot {a}^2 = {6*a*a}$ dm²."), ("Эхлээд ирмэгийг ол.", "Find the edge first."), [f"Eq({a}**3, {n})", f"Eq(6*{a}**2, {6*a*a})"])


@G_.kind("modelling", 2, [(48, 3, 4), (75, 3, 5), (98, 2, 7)])
def _(n, k, a):
    return P(f"Тэгш өнцөгт талбайн урт нь өргөнөөсөө ${k}$ дахин их, талбай нь ${n}$ м². Өргөнийг олоорой.", f"A rectangular plot is ${k}$ times as long as it is wide and has area ${n}$ m². Find the width.", (f"${a}$ м", f"${a}$ m"), [((f"${k*a}$ м", f"${k*a}$ m"), "arith", ("Энэ нь урт.", "That is the length.")), ((f"${rat(Q(n,k))}$ м", f"${rat(Q(n,k))}$ m"), "not-rooted"), ((f"${rat(Q(n, 2*k))}$ м", f"${rat(Q(n, 2*k))}$ m"), "halved"), ((f"${a+1}$ м", f"${a+1}$ m"), "arith")],
             (f"$x \\cdot {k}x = {n}$, $x^2 = {n//k}$, $x = {a}$ м.", f"$x \\cdot {k}x = {n}$, $x^2 = {n//k}$, $x = {a}$ m."), ("Өргөнийг $x$ гэвэл урт нь хэд вэ?", "If the width is $x$, what is the length?"), [f"Eq({k}*{a}**2, {n})"])


@G_.kind("modelling", 2, [(8, 27), (27, 64), (1, 125)])
def _(p, q):
    a, b = round(p ** (1/3)), round(q ** (1/3))
    return P(f"Хоёр шоо байв: нэгнийх нь эзэлхүүн ${p}$ см³, нөгөөгийнх нь ${q}$ см³. Дээр дээрээс нь тавибал нийт өндөр нь хэд вэ?", f"Two dice have volumes ${p}$ cm³ and ${q}$ cm³. How tall is the pile when one stands on the other?", (f"${a+b}$ см", f"${a+b}$ cm"), [((f"${p+q}$ см", f"${p+q}$ cm"), "not-rooted"), ((f"${b}$ см", f"${b}$ cm"), "arith", ("Энэ нь зөвхөн нэг шооны өндөр.", "That is the height of one die.")), ((f"${C3(p+q)}$ см", f"${C3(p+q)}$ cm"), "split-sum", ("Эзэлхүүнийг биш, ирмэгүүдийг нэмнэ.", "Add the edges, not the volumes."))],
             (f"${C3(p)} + {C3(q)} = {a} + {b} = {a+b}$ см.", f"${C3(p)} + {C3(q)} = {a} + {b} = {a+b}$ cm."), ("Шоо бүрийн ирмэгийг ол.", "Find the edge of each die."), [f"Eq({a}**3, {p})", f"Eq({b}**3, {q})"])


@G_.kind("compare", 3, [(4, 9), (9, 25), (16, 49)])
def _(a, b):
    from math import isqrt
    p, q = isqrt(a), isqrt(b)
    return P(f"Хоёр квадратын талбайн харьцаа ${a} : {b}$. Талуудын харьцаа хэд вэ?", f"The areas of two squares are in the ratio ${a} : {b}$. What is the ratio of their sides?", f"${p} : {q}$", [(f"${a} : {b}$", "not-rooted"), (f"${a*a} : {b*b}$", "not-rooted", ("Квадрат зэрэгт дэвшүүлжээ, язгуур авна.", "Squared instead of rooted.")), (f"${q} : {p}$", "arith", ("Дарааллыг сольжээ.", "The order is swapped.")), (f"${p} : {q+1}$", "arith")],
             (f"${R(a)} : {R(b)} = {p} : {q}$.",) * 2, ("Тал бүр талбайн квадрат язгуур.", "Each side is the root of its area."), [f"Eq(sqrt({a})/sqrt({b}), Rational({p},{q}))"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Хариуг буцааж орлуулж шалгана.", "Check each answer by putting it back."),
         ("Язгуурын түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with roots."),
         ("Зэрэг дэвшүүлж шалгахад алдаа илэрнэ.", "Raising to the power shows the mistake."))


@G.kind("find-the-mistake", 1, [(4,), (7,), (10,)])
def _(a):
    return P(f"Батхан $x^2 = {a*a}$ тэгшитгэлээс зөвхөн $x = {a}$ гэж бичив. Юу дутуу вэ?", f"From $x^2 = {a*a}$ Batkhan wrote only $x = {a}$. What is missing?", (f"$x = -{a}$ шийд", f"the solution $x = -{a}$"), [((f"$x = {a*a}$ шийд", f"the solution $x = {a*a}$"), "not-rooted"), (("$x = 0$ шийд", "the solution $x = 0$"), "arith"), (("юу ч дутуу биш", "nothing is missing"), "one-root")],
             (f"$(-{a})^2 = {a*a}$ бас үнэн.", f"$(-{a})^2 = {a*a}$ is true as well."), ("Сөрөг тоог шалгаж үзээрэй.", "Try a negative number."), [f"Eq((-{a})**2, {a*a})"])


@G.kind("find-the-mistake", 2, [(2,), (5,), (3,)])
def _(a):
    n = a**3
    return P(f"Солонго $x^3 = {n}$ тэгшитгэлийн шийдийг $x = \\pm {a}$ гэв. Аль шийд нь илүү вэ? Шалгаж харуулаарай.", f"Solongo says $x^3 = {n}$ has solutions $x = \\pm {a}$. Which one does not belong? Show the check.", (f"$-{a}$, учир нь $(-{a})^3 = -{n}$", f"$-{a}$, because $(-{a})^3 = -{n}$"), [((f"${a}$, учир нь ${a}^3 = {3*a}$", f"${a}$, because ${a}^3 = {3*a}$"), "thirded"), (("аль нь ч биш, хоёулаа шийд", "neither, both are solutions"), "two-cube-roots"), (("хоёулаа, тэгшитгэл шийдгүй", "both, there is no solution"), "no-real", ("Нэг шийд байгаа.", "There is one solution."))],
             (f"${a}^3 = {n}$, харин $(-{a})^3 = -{n} \\ne {n}$.", f"${a}^3 = {n}$, but $(-{a})^3 = -{n} \\ne {n}$."), ("Хоёр шийдийг хоёуланг нь орлуулаарай.", "Substitute both."), [f"Eq({a}**3, {n})", f"Eq((-{a})**3, -{n})"])


@G.kind("find-the-mistake", 2, [(16, 9), (64, 36), (144, 25)])
def _(a, b):
    from math import isqrt
    p, q, s = isqrt(a), isqrt(b), isqrt(a + b)
    return P(f"Отгон ${R(f'{a} + {b}')} = {p} + {q} = {p+q}$ гэж бодов. Зөв утгыг олоорой.", f"Otgon worked out ${R(f'{a} + {b}')} = {p} + {q} = {p+q}$. Find the right value.", f"${s}$", [(f"${p+q}$", "split-sum"), (f"${a+b}$", "not-rooted"), (f"${p-q}$", "split-sum"), (f"${p*q}$", "arith")],
             (f"Эхлээд язгуур дотор нэмнэ: ${R(a+b)} = {s}$.", f"Add under the root first: ${R(a+b)} = {s}$."), ("Язгуур тэмдэг хаалтын адил үйлчилнэ.", "The root sign works like brackets."), [f"Eq(sqrt({a}+{b}), {s})", f"Ne({p+q}, {s})"])


@G.kind("find-the-mistake", 2, [("0.9", "0.3", "0.09"), ("0.4", "0.2", "0.04"), ("1.6", "0.4", "0.16")])
def _(n, r, sq):
    m = {"0.9": (0, 1), "0.4": (0, 1), "1.6": (1, 2)}[n]
    return P(f"Гантулга ${R(n)} = {r}$ гэв. Шалгаад, хаана алдсаныг хэлээрэй.", f"Gantulga says ${R(n)} = {r}$. Check it and say what went wrong.", (f"${r}^2 = {sq}$, ${n}$ биш", f"${r}^2 = {sq}$, not ${n}$"), [((f"алдаагүй, ${r}^2 = {n}$", f"no mistake, ${r}^2 = {n}$"), "place"), ((f"${r} \\cdot 2 = {n}$ байх ёстой", f"it should be ${r} \\cdot 2 = {n}$"), "halved"), ((f"${n}$ тооны язгуур байхгүй", f"${n}$ has no root"), "wrong-reason", ("Эерэг тоо бүр язгууртай.", "Every positive number has a root."))],
             (f"${r} \\cdot {r} = {sq}$. Хариу нь ${R(sq)}$-ийн утга. ${R(n)}$ нь ${m[0]}$ ба ${m[1]}$ хоёрын хоорондох иррационал тоо.".replace(f"Хариу нь ${R(sq)}$-ийн утга. ", ""), f"${r} \\cdot {r} = {sq}$. ${R(n)}$ is an irrational number between ${m[0]}$ and ${m[1]}$."), ("Хариуг өөрөөр нь үржүүлээрэй.", "Multiply the answer by itself."), [f"Eq(Rational('{r}')**2, Rational('{sq}'))", f"Ne(Rational('{sq}'), Rational('{n}'))"])


@G.kind("find-the-mistake", 2, [(3, 4), (2, 9), (5, 6)])
def _(k, a):
    n = k * a * a
    return P(f"Нандин ${k}x^2 = {n}$ тэгшитгэлийг ингэж бодов: ${k}x = {R(n)}$. Эхний алхамд юу хийх ёстой байсан бэ? Тэгшитгэлийг бодоорой.", f"Nandin solved ${k}x^2 = {n}$ by writing ${k}x = {R(n)}$. What should the first step have been? Solve the equation.", (f"${k}$ гэсэн тоонд хуваах, $x = \\pm {a}$", f"divide by ${k}$, $x = \\pm {a}$"), [((f"${k}$ тоог хасах, $x = \\pm {R(n-k)}$", f"subtract ${k}$, $x = \\pm {R(n-k)}$"), "arith"), ((f"${k}$ гэсэн тоонд хуваах, $x = {a*a}$", f"divide by ${k}$, $x = {a*a}$"), "not-rooted"), ((f"алдаагүй, $x = {R(n)}$", f"no mistake, $x = {R(n)}$"), "wrong-reason")],
             (f"Квадрат зөвхөн $x$-д хамаарна. $x^2 = {a*a}$, $x = \\pm {a}$.", f"Only $x$ is squared. $x^2 = {a*a}$, $x = \\pm {a}$."), ("Квадрат зэрэг аль хэсэгт хамаарч байна вэ?", "Which part is squared?"), [f"Eq({k}*{a}**2, {n})"])


@G.kind("find-the-mistake", 1, [(27, 3), (64, 4), (125, 5)])
def _(n, a):
    return P(f"Уянга эзэлхүүн нь ${n}$ см³ кубын ирмэгийг ${n} \\div 3$ гэж олов. Зөв аргыг бичээд ирмэгийг олоорой.", f"Uyanga found the edge of a cube of volume ${n}$ cm³ as ${n} \\div 3$. Write the right method and find the edge.", (f"${C3(n)} = {a}$ см", f"${C3(n)} = {a}$ cm"), [((f"${R(n)}$ см", f"${R(n)}$ cm"), "square-for-cube"), ((f"${n} \\div 6 = {rat(Q(n,6))}$ см", f"${n} \\div 6 = {rat(Q(n,6))}$ cm"), "arith", ("Зургаад хуваах нь эзэлхүүнтэй холбоогүй.", "Dividing by six has nothing to do with volume.")), ((f"${n}^3$ см", f"${n}^3$ cm"), "not-rooted")],
             (f"$x \\cdot x \\cdot x = {n}$, нэмэх биш үржих: $x = {a}$ см.", f"$x \\cdot x \\cdot x = {n}$, a product and not a sum: $x = {a}$ cm."), ("Гурван ирмэг үржигдэж байна уу, нэмэгдэж байна уу?", "Are the three edges multiplied or added?"), [f"Eq({a}**3, {n})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Өгүүлбэртэй бодлого", "Word problems"),
         ("Тэгшитгэл зохиож бодоод, утга учиртай шийдийг үлдээнэ.", "Write an equation, solve it, and keep the solution that makes sense."),
         ("Язгуурыг бодит нөхцөлд хэрэглэх.", "Use roots in real situations."),
         ("Мэдэхгүй уртыг $x$ гэж тэмдэглэнэ.", "Call the unknown length $x$."))


@H.kind("modelling", 1, [(5, 20), (5, 45), (5, 125)])
def _(k, d):
    from math import isqrt
    t = isqrt(d // k)
    return P(f"Чулуу чөлөөтэй унахад $t$ секундэд ойролцоогоор $5t^2$ метр замыг туулна. ${d}$ м өндрөөс хэдэн секундэд унах вэ?", f"A falling stone drops about $5t^2$ metres in $t$ seconds. How long does it take to fall ${d}$ m?", (f"${t}$ с", f"${t}$ s"), [((f"${d//5}$ с", f"${d//5}$ s"), "not-rooted"), ((f"${t}$ с эсвэл $-{t}$ с", f"${t}$ s or $-{t}$ s"), "sign", ("Хугацаа сөрөг байж болохгүй.", "A time cannot be negative.")), ((f"${rat(Q(d,10))}$ с", f"${rat(Q(d,10))}$ s"), "halved"), ((f"${t+1}$ с", f"${t+1}$ s"), "arith")],
             (f"$5t^2 = {d}$, $t^2 = {d//5}$, $t = {t}$.",) * 2, ("Тэгшитгэл зохиогоод эхлээд $5$-д хуваана.", "Write an equation and divide by $5$ first."), [f"Eq(5*{t}**2, {d})"])


@H.kind("modelling", 2, [(144, 9), (225, 9), (900, 100)])
def _(n, m):
    from math import isqrt
    a, b = isqrt(n), isqrt(m)
    k = (a // b)**2
    return P(f"Талбай нь ${n}$ дм² квадрат ханыг талбай нь ${m}$ дм² квадрат хавтангаар бүрнэ. Нэг эгнээнд хэдэн хавтан орох вэ? Нийт хэд вэ?", f"A square wall of area ${n}$ dm² is covered with square tiles of area ${m}$ dm². How many tiles go in a row, and how many in all?", f"${rat(Q(a,b))},\\ {rat(Q(n,m))}$", [(f"${rat(Q(n,m))},\\ {int(Q(n,m)**2)}$", "not-rooted"), (f"${a},\\ {b}$", "arith", ("Энэ нь хана ба хавтангийн тал.", "Those are the sides of the wall and the tile.")), (f"${rat(Q(a,b))},\\ {rat(Q(2*a,b))}$", "arith", ("Нийт тоо нь эгнээ ба баганын үржвэр.", "The total is rows times columns."))],
             (f"Талууд ${a}$ дм ба ${b}$ дм. ${a} \\div {b} = {a//b}$, нийт ${a//b}^2 = {k}$.", f"The sides are ${a}$ dm and ${b}$ dm. ${a} \\div {b} = {a//b}$ in a row and ${a//b}^2 = {k}$ in all."), ("Хана ба хавтангийн талыг ол.", "Find the side of the wall and of a tile."), [f"Eq(sqrt({n})/sqrt({m}), {a//b})", f"Eq({n}/{m}, {k})"])


@H.kind("modelling", 2, [(8, 64), (27, 125), (1, 27)])
def _(p, q):
    a, b = round(p ** (1/3)), round(q ** (1/3))
    return P(f"${q}$ литрийн багтаамжтай куб хэлбэртэй савны ирмэг нь ${p}$ литрийн куб савны ирмэгээс хэдэн дециметрээр урт вэ? $1$ литр $= 1$ дм³.", f"By how many decimetres is the edge of a ${q}$ litre cube tank longer than that of a ${p}$ litre cube tank? $1$ litre $= 1$ dm³.", (f"${b-a}$ дм", f"${b-a}$ dm"), [((f"${q-p}$ дм", f"${q-p}$ dm"), "not-rooted"), ((f"${C3(q-p)}$ дм", f"${C3(q-p)}$ dm"), "split-sum", ("Ялгаврын язгуур нь язгууруудын ялгавар биш.", "The root of a difference is not the difference of the roots.")), ((f"${b+a}$ дм", f"${b+a}$ dm"), "sign"), ((f"${b}$ дм", f"${b}$ dm"), "arith")],
             (f"${C3(q)} - {C3(p)} = {b} - {a} = {b-a}$ дм.", f"${C3(q)} - {C3(p)} = {b} - {a} = {b-a}$ dm."), ("Сав бүрийн ирмэгийг ол.", "Find the edge of each tank."), [f"Eq({b}**3, {q})", f"Eq({a}**3, {p})"])


@H.kind("modelling", 3, [(6, 8), (9, 12), (5, 12)])
def _(a, b):
    from math import isqrt
    c = isqrt(a*a + b*b)
    return P(f"Тал нь ${a}$ м ба ${b}$ м хоёр квадрат цэцэрлэгийн нийт талбайтай тэнцүү нэг квадрат цэцэрлэг байгуулна. Тал нь хэдэн метр байх вэ?", f"One square garden will have the same area as two square gardens with sides ${a}$ m and ${b}$ m together. How long is its side?", (f"${c}$ м", f"${c}$ m"), [((f"${a+b}$ м", f"${a+b}$ m"), "split-sum", ("Талуудыг биш, талбайнуудыг нэмнэ.", "Add the areas, not the sides.")), ((f"${a*a+b*b}$ м", f"${a*a+b*b}$ m"), "not-rooted"), ((f"${rat(Q(a*a+b*b, 2))}$ м", f"${rat(Q(a*a+b*b, 2))}$ m"), "halved")],
             (f"${a}^2 + {b}^2 = {a*a+b*b}$, ${R(a*a+b*b)} = {c}$ м.", f"${a}^2 + {b}^2 = {a*a+b*b}$, ${R(a*a+b*b)} = {c}$ m."), ("Эхлээд нийт талбайг ол.", "Find the total area first."), [f"Eq(sqrt({a}**2+{b}**2), {c})"])


@H.kind("reverse", 3, [(7, 3), (10, 4), (9, 2)])
def _(a, k):
    n = a * a - k * k
    return P(f"Квадрат даавууны дундаас тал нь ${k}$ см квадратыг хайчилж авахад ${n}$ см² үлдэв. Анхны даавууны тал хэд байсан бэ?", f"A square with side ${k}$ cm is cut out of the middle of a square cloth, leaving ${n}$ cm². How long was the side of the cloth?", (f"${a}$ см", f"${a}$ cm"), [((f"${R(n)}$ см", f"${R(n)}$ cm"), "arith", ("Хайчилсан хэсгийг буцааж нэмнэ.", "Add back the piece that was cut out.")), ((f"${a*a}$ см", f"${a*a}$ cm"), "not-rooted"), ((f"${a+k}$ см", f"${a+k}$ cm"), "arith"), ((f"${a-k}$ см", f"${a-k}$ cm"), "arith")],
             (f"$x^2 - {k*k} = {n}$, $x^2 = {a*a}$, $x = {a}$ см.", f"$x^2 - {k*k} = {n}$, $x^2 = {a*a}$, $x = {a}$ cm."), ("Анхны талбай хэд байсан бэ?", "What was the area to begin with?"), [f"Eq({a}**2 - {k}**2, {n})"])


@H.kind("modelling", 2, [(6, 2), (10, 3), (4, 5)])
def _(a, h):
    v = a * a * h
    return P(f"Суурь нь квадрат, өндөр нь ${h}$ м усан сан ${v}$ м³ ус багтаана. Суурийн талыг олоорой.", f"A pool with a square base is ${h}$ m deep and holds ${v}$ m³ of water. Find the side of the base.", (f"${a}$ м", f"${a}$ m"), [((f"${a*a}$ м", f"${a*a}$ m"), "not-rooted"), ((f"${C3(v)}$ м", f"${C3(v)}$ m"), "square-for-cube", ("Энэ сан куб биш.", "The pool is not a cube.")), ((f"${rat(Q(a*a,2))}$ м", f"${rat(Q(a*a,2))}$ m"), "halved")],
             (f"Суурийн талбай ${v} \\div {h} = {a*a}$ м², тал нь ${R(a*a)} = {a}$ м.", f"The base has area ${v} \\div {h} = {a*a}$ m², so its side is ${R(a*a)} = {a}$ m."), ("Эхлээд суурийн талбайг ол.", "Find the area of the base first."), [f"Eq({a}**2*{h}, {v})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Хэд хэдэн алхам шаардана.", "Stretch problems that take several steps."),
         ("Квадрат ба куб язгуурыг хослуулан хэрэглэх.", "Combine square roots and cube roots."),
         ("Дотор талаас нь гадагш бодно.", "Work from the inside out."))


@X.kind("multi-step", 4, [(16, 64, 1), (81, 8, 1), (9, 125, -1)])
def _(a, b, s):
    from math import isqrt
    x, y = isqrt(a), round(b ** (1/3))
    # sqrt(sqrt(a)*k + cbrt(b)*...) kept exact by choosing c
    for c in range(1, 60):
        t = x * y + c
        if isqrt(t)**2 == t:
            break
    r = isqrt(t)
    return P(f"Бодоорой: ${R(f'{R(a)} \\cdot {C3(b)} + {c}')}$", f"Work out: ${R(f'{R(a)} \\cdot {C3(b)} + {c}')}$", f"${r}$", [(f"${t}$", "not-rooted"), (f"${x*y+c+1}$", "arith"), (f"${r+1}$", "arith"), (f"${x+y}$", "arith")],
             (f"${x} \\cdot {y} + {c} = {t}$, ${R(t)} = {r}$.",) * 2, ("Дотор талын хоёр язгуураас эхлээрэй.", "Start with the two inner roots."), [f"Eq(sqrt(sqrt({a})*{y} + {c}), {r})", f"Eq({y}**3, {b})"])


@X.kind("reverse", 5, [(2,), (3,), (5,)])
def _(k):
    n = k**6
    return P(f"$n$ натурал тоо гүйцэд квадрат ба гүйцэд куб аль аль нь мөн. $n > {(k-1)**6}$ байх хамгийн бага $n$-ийг олоорой.", f"A natural number $n$ is both a perfect square and a perfect cube. Find the smallest such $n$ with $n > {(k-1)**6}$.", f"${big(n)}$", [(f"${big(k**2 if k**2 > (k-1)**6 else (int(((k-1)**6)**.5)+1)**2)}$", "square-for-cube", ("Энэ нь гүйцэд квадрат боловч гүйцэд куб биш.", "That is a perfect square but not a perfect cube.")), (f"${big(((k-1)**2+1)**3)}$", "square-for-cube", ("Энэ нь гүйцэд куб боловч гүйцэд квадрат биш.", "That is a perfect cube but not a perfect square.")), (f"${big((k+1)**6)}$", "arith", ("Үүнээс бага нь бий.", "There is a smaller one."))],
             (f"Ийм тоо $a^6$ хэлбэртэй: $(a^3)^2 = (a^2)^3 = a^6$. Дараагийнх нь ${k}^6 = {big(n)}$.", f"Such a number has the form $a^6$: $(a^3)^2 = (a^2)^3 = a^6$. The next is ${k}^6 = {big(n)}$."), ("$a^6$ ямар квадрат, ямар куб вэ?", "Which square and which cube is $a^6$?"), [f"Eq(({k}**3)**2, {n})", f"Eq(({k}**2)**3, {n})"])


@X.kind("multi-step", 5, [(3, 4), (2, 5), (4, 3)])
def _(k, a):
    # cube volume scaled: surface S -> volume
    s = 6 * a * a
    return P(f"Кубын гадаргуун талбай ${s}$ см². Ирмэг нь үүнээс ${k}$ дахин урт кубын эзэлхүүнийг олоорой.", f"A cube has surface area ${s}$ cm². Find the volume of a cube whose edge is ${k}$ times as long.", (f"${big((k*a)**3)}$ см³", f"${big((k*a)**3)}$ cm³"), [((f"${big(k*a**3)}$ см³", f"${big(k*a**3)}$ cm³"), "arith", ("Гурван хэмжээс бүгд уртассан.", "All three dimensions grew.")), ((f"${big(k*k*a**3)}$ см³", f"${big(k*k*a**3)}$ cm³"), "square-for-cube"), ((f"${big(a**3)}$ см³", f"${big(a**3)}$ cm³"), "arith", ("Энэ нь анхны кубын эзэлхүүн.", "That is the volume of the first cube."))],
             (f"$x^2 = {s} \\div 6 = {a*a}$, $x = {a}$. Шинэ ирмэг ${k*a}$ см, ${k*a}^3 = {big((k*a)**3)}$ см³.", f"$x^2 = {s} \\div 6 = {a*a}$, $x = {a}$. The new edge is ${k*a}$ cm and ${k*a}^3 = {big((k*a)**3)}$ cm³."), ("Нэг талын талбайг ол.", "Find the area of one face."), [f"Eq(6*{a}**2, {s})", f"Eq(({k}*{a})**3, {(k*a)**3})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
