# -*- coding: utf-8 -*-
"""Grade 6 · Factors and multiples.

Skill: list the factors and multiples of a number, tell primes from composites,
break a number into primes and find the greatest common factor and the least
common multiple of two numbers, also inside stories.
What goes wrong: factors and multiples are swapped, a factor pair is forgotten,
1 is called prime, a factorisation stops at a composite, the product is given
as the least common multiple, the wrong one of the two is used in a story.
Can do it: decides from a story whether the greatest common factor or the least
common multiple is needed, finds it and says what it means.
"""
from math import gcd

from sympy import divisors, factorint, isprime

from bank_kit import F, Part, W, WHY, plane, table
from bank_kit import P as _P

UNIT, PREFIX = "factors-and-multiples", "g6-fm"
TITLE = ("Хуваагч ба хуваагдагч", "Factors and Multiples")
BLURB = ("Хуваагч ба хуваагдагч, анхны ба зохиомол тоо, анхны үржигдэхүүнд задлах, хамгийн их ерөнхий хуваагч, хамгийн бага ерөнхий хуваагдагч, тэдгээрийн хэрэглээ.",
         "Factors and multiples, primes and composites, prime factorisation, greatest common factor, least common multiple and their uses.")
MASTERY = {
    "skill": ("Тооны хуваагч, хуваагдагчийг олж, анхны үржигдэхүүнд задалж, хоёр тооны ХИЕХ ба ХБЕХ-ийг олно.",
              "Find factors and multiples, break a number into primes and find the GCF and LCM of two numbers."),
    "mistakes": [
        ("Хуваагч, хуваагдагч хоёрыг андуурах.", "Mixing up factors and multiples."),
        ("$1$-ийг анхны тоо гэж үзэх.", "Calling $1$ a prime."),
        ("Задаргаанд зохиомол тоо үлдээх.", "Leaving a composite in the factorisation."),
        ("Хоёр тооны үржвэрийг үргэлж ХБЕХ гэж бодох.", "Taking the product as the LCM every time."),
    ],
    "canDo": ("Өгүүлбэртэй бодлогод ХИЕХ, ХБЕХ хоёрын аль нь хэрэгтэйг таньж, олсон тоо юуг илэрхийлэхийг хэлнэ.",
              "Tell whether a story needs the GCF or the LCM, find it and say what it means."),
}
WHY.update({
    "missed-one": ("Нэг тоог орхисон байна.", "One number was missed."),
    "extra-one": ("Нэг тоо илүү орсон байна.", "One number too many."),
    "factor-multiple-swap": ("Хуваагч, хуваагдагч хоёрыг андуурчээ.", "Factors and multiples were mixed up."),
    "not-common": ("Энэ тоо хоёуланд нь тохирохгүй.", "This number does not work for both."),
    "not-greatest": ("Ерөнхий хуваагч мөн, гэхдээ хамгийн их нь биш.", "It is a common factor, but not the greatest."),
    "not-least": ("Ерөнхий хуваагдагч мөн, гэхдээ хамгийн бага нь биш.", "It is a common multiple, but not the least."),
    "gcf-lcm-swap": ("ХИЕХ, ХБЕХ хоёрыг андуурчээ.", "The GCF and the LCM were mixed up."),
    "added": ("Тоонуудыг нэмжээ.", "The numbers were added."),
    "multiplied": ("Тоонуудыг шууд үржүүлжээ.", "The numbers were simply multiplied."),
    "composite-left": ("Задаргаанд зохиомол тоо үлджээ.", "A composite number is left in the factorisation."),
    "wrong-power": ("Үржигдэхүүн хэдэн удаа орсныг дахин тоолоорой.", "Count again how many times each factor appears."),
    "not-prime": ("Энэ тоо анхны тоо биш.", "This number is not prime."),
    "one-is-prime": ("$1$ ганц хуваагчтай тул анхны тоо биш.", "$1$ has only one factor, so it is not prime."),
    "one-step-off": ("Нэгээр зөрсөн байна.", "One out."),
    "stopped-early": ("Бодолт дутуу байна. Дараагийн алхмыг хийгээрэй.", "The work stops too early. One more step is needed."),
    "remainder": ("Үлдэгдлийг тооцоогүй байна.", "The remainder was left out."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "condition-missed": ("Нөхцөлийн нэг нь биелэхгүй байна.", "One of the conditions is not met."),
})
X_ = "\\cdot"
D_ = "\\div"
GCF, LCM = ("ХИЕХ", "the GCF"), ("ХБЕХ", "the LCM")


def P(mn, en, ans, wrong, why, hint, check, fig=None):
    return _P(mn, en, ans, [w for w in wrong if w[0] is not None], why, hint, check, fig)


def n(v):
    return f"${v}$"


def L(vs):
    return "$" + ",\\ ".join(str(v) for v in vs) + "$"


def lcm(a, b):
    return a * b // gcd(a, b)


def pf(m):
    """12 -> 2^2 \\cdot 3."""
    return f" {X_} ".join(str(p) if e == 1 else f"{p}^{e}" for p, e in factorint(m).items())


MISS = {1: ("Нэг тоог орхисон байна.", "One number was missed."), 2: ("Хоёр тоог орхисон байна.", "Two numbers were missed.")}


def u(v, mn, en):
    return (f"${v}$ {mn}", f"${v}$ {en}")


# --- figures ---------------------------------------------------------------
def numbers(at, extra=(), circles=(), height=170):
    """Numbers written at places [(x, y, text)], each beside a short stroke that is not drawn; extra: segments ((x, y), (x, y))."""
    pts, objs = [], []

    def pt(i, x, y):
        pts.append({"id": i, "x": round(x, 3), "y": round(y, 3)})
        return i
    for j, (c, r) in enumerate(circles):
        objs.append({"kind": "circle", "at": pt(f"o{j}", *c), "r": r})
    for j, (p, q) in enumerate(extra):
        objs.append({"kind": "segment", "from": pt(f"e{j}", *p), "to": pt(f"f{j}", *q)})
    for j, (x, y, t) in enumerate(at):
        objs.append({"kind": "segment", "from": pt(f"a{j}", x - 0.17, y), "to": pt(f"b{j}", x + 0.17, y), "label": str(t), "bare": True})
    low = min([y for _, y, _ in at] + [c[1] - r for c, r in circles]) - 0.1
    for j in range(8 * len(pts)):  # weight at the bottom: every number then sits above its stroke
        pt(f"w{j}", at[0][0], low)
    return {"mode": "geo", "geo": {"points": pts, "hidePoints": [p["id"] for p in pts], "height": height, "objects": objs}}


def venn(left, both, right):
    col = lambda x, v: [(x, 0.75 * (len(v) - 1) - 1.5 * i - 0.35, t) for i, t in enumerate(v)]
    return numbers([(-1.7, 2.75, "A"), (5.1, 2.75, "B"), *col(-1.2, left), *col(1.7, both), *col(4.6, right)], circles=[((0, 0), 2.9), ((3.4, 0), 2.9)])


def tree(top, l, r, ll, lr, rl=None, rr=None):
    """A factor tree: top = l x r, l = ll x lr, r = rl x rr."""
    at = [(0, 4, top), (-2, 2, l), (2, 2, r), (-3, 0, ll), (-1, 0, lr)]
    ln = [((0, 3.85), (-2, 2.75)), ((0, 3.85), (2, 2.75)), ((-2, 1.85), (-3, 0.12)), ((-2, 1.85), (-1, 0.12))]
    if rl:
        at += [(1, 0, rl), (3, 0, rr)]
        ln += [((2, 1.85), (1, 0.12)), ((2, 1.85), (3, 0.12))]
    return numbers(at, extra=ln)


def paper(w, h):
    return plane(x=(0, w + 1), y=(0, h + 1), paths=[[(0, 0), (w, 0), (w, h), (0, h), (0, 0)]], bare=True)


def jumps(k, ticks, lab, at):
    """Equal steps from 0; tick `lab` is numbered, point A stands at tick `at`."""
    P_, O, hide = [], [], []
    d = 10 / ticks

    def add(i, x, y, label=""):
        P_.append({"id": i, "x": round(x, 3), "y": y, "label": label})
        if not label:
            hide.append(i)
    add("L", 0, 0), add("R", 10, 0), add("up", 0, 0.5)
    O.append({"kind": "line", "from": "L", "to": "R"})
    for j in range(ticks + 1):
        h = 0.26 if j in (0, lab) else 0.15
        add(f"a{j}", j * d, -h), add(f"b{j}", j * d, h)
        O.append({"kind": "segment", "from": f"a{j}", "to": f"b{j}"})
        if j in (0, lab):
            add(f"c{j}", j * d - 0.1, 0), add(f"d{j}", j * d + 0.1, 0)
            O.append({"kind": "segment", "from": f"c{j}", "to": f"d{j}", "label": str(j * k)})
    add("A", at * d, 0, "A")
    return {"mode": "geo", "geo": {"points": P_, "objects": O, "hidePoints": hide, "height": 120}}


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хуваагч", "Factors"),
         ("Тоог үлдэгдэлгүй хуваадаг тоог түүний хуваагч гэнэ.", "A factor divides a number with no remainder."),
         ("Тооны бүх хуваагчийг хосоор нь олох.", "Find all the factors of a number in pairs."),
         ("Хуваагчид хосоороо явдаг: хосын үржвэр нь тухайн тоо.", "Factors come in pairs that multiply to the number."))


@A.kind("direct", 1, [(18,), (20,), (45,)])
def _(m):
    d = divisors(m)
    pairs = ", ".join(f"${a} {X_} {m//a}$" for a in d if a * a <= m)
    return P(f"{W(m, 'gen')} бүх хуваагчийг бичээрэй.", f"Write all the factors of ${m}$.", L(d),
             [(L(d[1:-1]), "missed-one", (f"$1$ ба ${m}$ өөрөө ч хуваагч.", f"$1$ and ${m}$ itself are factors too.")), (L(d[:-1]), "missed-one", ("Тоо өөрөө ч хуваагчид орно.", "The number itself counts as a factor.")), (L([m, 2 * m, 3 * m]), "factor-multiple-swap"), (L([x for x in d if x != d[2]]), "missed-one")],
             (f"Хосууд: {pairs}.", f"The pairs are {pairs}."), (f"Үржвэр нь ${m}$ болох хосуудыг $1$-ээс эхэлж хайгаарай.", f"Look for pairs that multiply to ${m}$, starting from $1$."),
             [f"Eq(divisor_count({m}), {len(d)})"] + [f"Eq({m} % {x}, 0)" for x in d])


@A.kind("figure", 1, [(8, 3, 4), (9, 4, 12), (10, 4, 8)])
def _(w, h, k):
    v = w * h // k
    return P(f"Зургийн бүх нүдийг хайчилж аваад, нэг мөрөндөө ${k}$ нүдтэй тэгш өнцөгт болгон эвлүүлнэ. Хэдэн мөр гарах вэ?", f"All the squares in the picture are cut out and put together as a rectangle with ${k}$ squares in each row. How many rows will there be?", n(v),
             [(n(v + 1), "one-step-off"), (n(w * h - k), "arith", ("Хасахгүй, хуваана.", "Divide, do not subtract.")), (n(w * h), "stopped-early", ("Энэ нь бүх нүдний тоо.", "That is the number of all the squares.")), (n(v - 1), "one-step-off")],
             (f"Нийт ${w} {X_} {h} = {w*h}$ нүд. ${w*h} {D_} {k} = {v}$.", f"There are ${w} {X_} {h} = {w*h}$ squares. ${w*h} {D_} {k} = {v}$."),
             ("Эхлээд нийт хэдэн нүд байгааг олоорой.", "First find how many squares there are."), [f"Eq({v}*{k}, {w}*{h})"], fig=paper(w, h))


@A.kind("figure", 1, [((1, 2, 3, 4, None), (48, 24, 16, 12, 8)), ((1, 2, 3, 4, 5, 6), (60, 30, 20, 15, 12, None)), ((1, 2, None, 6), (42, 21, 14, 7))])
def _(a, b):
    m = a[0] * b[0]
    i = (a if None in a else b).index(None)
    o = (b if None in a else a)[i]
    v = m // o
    s = lambda r: ["$\\square$" if x is None else n(x) for x in r]
    t = table(s(a), [s(b)])
    k = [x for x in (*a, *b) if x]
    return P(f"Багана бүрд нэг тооны хуваагчийн хос байна.{t}Хоосон нүдний тоог олоорой.", f"Each column holds a pair of factors of the same number.{t}Find the missing number.", n(v),
             [(n(v + 1), "one-step-off"), (n(m), "stopped-early", ("Энэ нь хосын үржвэр.", "That is the product of a pair.")), (n(v - 1), "one-step-off"), (n(v + 2), "arith")],
             (f"Хос бүрийн үржвэр ${m}$. ${m} {D_} {o} = {v}$.", f"Every pair multiplies to ${m}$. ${m} {D_} {o} = {v}$."),
             ("Бүтэн баганын хоёр тоог үржүүлээрэй.", "Multiply the two numbers in a complete column."), [f"Eq({v}*{o}, {a[0]}*{b[0]})", f"Eq({v}*{o}, {a[1]}*{b[1]})"])


@A.kind("reverse", 2, [(28, 7), (45, 5), (66, 22)])
def _(m, x):
    d = divisors(m)
    i = d.index(x)
    s = "$" + ",\\ ".join("\\square" if y == x else str(y) for y in d) + "$"
    return P(f"Нэг тооны бүх хуваагчийг өсөх дарааллаар бичив: {s}. Дутуу тоог олоорой.", f"All the factors of a number are written in increasing order: {s}. Find the missing one.", n(x),
             [(n(x + 1), "one-step-off"), (n(d[i - 1] + 2 if d[i - 1] + 2 != x else x - 1), "arith"), (n(d[i - 1] * 2 if d[i - 1] * 2 != x else x + 4), "arith"), (n(x - 1), "one-step-off"), (n(x + 3), "arith")],
             (f"Тоо нь ${m}$. ${m//x}$ гэсэн хуваагчийн хос нь ${m} {D_} {m//x} = {x}$.", f"The number is ${m}$. The partner of the factor ${m//x}$ is ${m} {D_} {m//x} = {x}$."),
             ("Хамгийн их хуваагч нь тоо өөрөө. Хосгүй үлдсэн нь аль вэ?", "The largest factor is the number itself. Which one has no partner?"), [f"Eq({x}*{m//x}, {m})", f"Eq(divisor_count({m}), {len(d)})"])


@A.kind("modelling", 2, [(24,), (36,), (64,)])
def _(m):
    d = divisors(m)
    r = d[1:-1]
    k = len(r)
    return P(f"${m}$ сандлыг мөр бүрд тэнцүү байхаар өрнө. Мөр ч, нэг мөрийн сандал ч нэгээс олон байна. Мөрийн тоо өөр бол өөр янз гэж үзнэ. Хэдэн янзаар өрж болох вэ?", f"${m}$ chairs are set out in equal rows. There must be more than one row and more than one chair in a row. A different number of rows counts as a different way. In how many ways can this be done?", n(k),
             [(n(k + 2), "extra-one", ("$1$ мөр ба мөр бүрд $1$ сандал байхыг хасна.", "One row, and one chair in a row, are not allowed.")), (n((k + 1) // 2), "missed-one", (f"$2$ мөр ${m//2}$ сандалтай, ${m//2}$ мөр $2$ сандалтай хоёр өөр.", f"$2$ rows of ${m//2}$ and ${m//2}$ rows of $2$ are different.")), (n(k + 1), "extra-one")],
             (f"Мөрийн тоо нь {L(r)} байж болно. Нийт ${k}$.", f"The number of rows can be {L(r)}. That makes ${k}$."),
             (f"Мөрийн тоо нь {W(m, 'gen')} хуваагч байх ёстой.", f"The number of rows must be a factor of ${m}$."), [f"Eq(divisor_count({m}) - 2, {k})"])


@A.kind("explain", 3, [(10, 30, (16, 25)), (30, 50, (36, 49)), (50, 90, (64, 81))])
def _(a, b, v):
    w = [x for x in range(a + 1, b) if x not in v and x % 2]
    return P(f"Ихэнх тооны хуваагчийн тоо тэгш байдаг. ${a}$ ба ${b}$ хоёрын хооронд хуваагчийн тоо нь сондгой хоёр тоо бий. Тэднийг олоорой.", f"Most numbers have an even number of factors. Between ${a}$ and ${b}$ two numbers have an odd number of factors. Find them.", L(v),
             [(L([v[0], v[1] - 1]), "one-step-off"), (L([w[1], w[4]]), "arith", ("Сондгой тоо байх нь сондгой тооны хуваагчтай гэсэн үг биш.", "An odd number need not have an odd number of factors.")), (n(v[0]), "missed-one"), (L([v[0] + 1, v[1]]), "one-step-off")],
             (f"${v[0]} = {int(v[0]**.5)} {X_} {int(v[0]**.5)}$, ${v[1]} = {int(v[1]**.5)} {X_} {int(v[1]**.5)}$. Өөрөө өөртэйгөө хосолсон хуваагч нэг л удаа тоологдоно.", f"${v[0]} = {int(v[0]**.5)} {X_} {int(v[0]**.5)}$ and ${v[1]} = {int(v[1]**.5)} {X_} {int(v[1]**.5)}$. A factor paired with itself is counted only once."),
             ("Хосын хоёр тоо нь ижил байвал яах вэ?", "What if the two numbers in a pair are the same?"), [f"Eq(divisor_count({x}) % 2, 1)" for x in v] + [f"Eq({sum(1 for x in range(a+1, b) if len(divisors(x)) % 2)}, 2)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Хуваагдагч", "Multiples"),
         ("Тоог $1$, $2$, $3$, … тоонуудаар үржүүлэхэд хуваагдагчид нь гарна.", "Multiply a number by $1$, $2$, $3$, … to get its multiples."),
         ("Тооны хуваагдагчийг олох, таних.", "Find and recognise the multiples of a number."),
         ("Тоо хуваагдагч мөн эсэхийг хувааж шалгана: үлдэгдэл $0$ байх ёстой.", "To test a multiple, divide: the remainder must be $0$."))


@B.kind("direct", 1, [(7, 40), (6, 50), (9, 100)])
def _(k, m):
    v = (m // k + 1) * k
    return P(f"{W(m, 'abl')} их, {W(k, 'gen')} хамгийн бага хуваагдагчийг олоорой.", f"Find the smallest multiple of ${k}$ that is greater than ${m}$.", n(v),
             [(n(v - k), "one-step-off", (f"Энэ тоо {W(m, 'abl')} бага.", f"This is less than ${m}$.")), (n(v + k), "one-step-off", ("Үүнээс бага нь бий.", "There is a smaller one.")), (n(m + k), "added")],
             (f"${k} {X_} {v//k-1} = {v-k}$, ${k} {X_} {v//k} = {v}$.",) * 2, (f"{W(k, 'gen')} хуваагдагчдыг дарааллаар нь бодоорой.", f"Go through the multiples of ${k}$ in order."), [f"Eq({v} % {k}, 0)", f"{v} > {m}", f"{v} - {k} <= {m}"])


@B.kind("figure", 1, [(6, 9, 4, 7), (8, 8, 3, 6), (15, 9, 2, 5)])
def _(k, t, lab, at):
    v = k * at
    one = ("Нэг алхмаар зөрсөн байна.", "This is one step out.")
    return P("Хуваариуд ижил зайтай байрлана. $A$ цэгийн тоог олоорой.", "The ticks are equally spaced. Find the number at $A$.", n(v),
             [(n(v - k), "one-step-off", one), (n(v + k), "one-step-off", one), (n(lab * k + at - lab), "arith", ("Нэг алхам $1$ нэгж биш.", "One step is not $1$ unit.")), (n(at), "stopped-early", ("Энэ нь алхмын тоо.", "That is the number of steps."))],
             (f"Нэг алхам ${lab*k} {D_} {lab} = {k}$. $A$ хүртэл ${at}$ алхам: ${at} {X_} {k} = {v}$.", f"One step is ${lab*k} {D_} {lab} = {k}$. It takes ${at}$ steps to $A$: ${at} {X_} {k} = {v}$."),
             (f"Тэгээс ${lab*k}$ хүртэл хэдэн алхам байна вэ?", f"How many steps are there from zero to ${lab*k}$?"), [f"Eq({lab*k}/{lab}*{at}, {v})"], fig=jumps(k, t, lab, at))


@B.kind("open", 2, [(5, 4), (7, 6), (8, 3)])
def _(t, k):
    g = [d for d in range(10) if (10 * t + d) % k == 0]
    near = [d + 1 for d in g if d < 9]
    return P(f"${t}\\square$ нь {W(k, 'gen')} хуваагдагч байхын тулд хоосон нүдэнд ямар цифр байж болох вэ? Бүгдийг бичээрэй.", f"Which digits can go in the box so that ${t}\\square$ is a multiple of ${k}$? Write them all.", L(g),
             [(L(near), "one-step-off"), (n(g[0]), "missed-one", MISS[len(g) - 1]), (n(g[-1]), "missed-one", MISS[len(g) - 1]), (L([d for d in range(10) if d and d % k == 0]), "arith", ("Зөвхөн сүүлийн цифрийг биш, бүтэн тоог хуваана.", "Divide the whole number, not only its last digit."))],
             (f"{W(k, 'gen')} хуваагдагчид: {L([10*t + d for d in g])}.", f"The multiples of ${k}$ are {L([10*t + d for d in g])}."),
             (f"{W(10*t, 'abl')} ${10*t+9}$ хүртэлх тоонуудыг шалгаарай.", f"Check the numbers from ${10*t}$ to ${10*t+9}$."), [f"Eq({10*t + d} % {k}, 0)" for d in g] + [f"Ne({10*t + d} % {k}, 0)" for d in range(10) if d not in g])


@B.kind("multi-step", 2, [(6, 50, 0), (7, 80, 0), (4, 90, 50)])
def _(k, m, lo):
    v = m // k - lo // k
    mn = f"{W(k, 'gen')} хуваагдагч хэд байдаг вэ?"
    return P((f"$1$-ээс ${m}$ хүртэл {mn}" if not lo else f"{W(lo, 'abl')} ${m}$ хүртэл {mn}"), f"How many multiples of ${k}$ are there from ${lo or 1}$ to ${m}$?", n(v),
             [(n(v + 1), "one-step-off"), (n(v - 1), "one-step-off"), (n(m // k * k if not lo else m // k), "stopped-early", ("Энэ бол сүүлийн хуваагдагч.", "That is the last multiple itself.") if not lo else (f"{W(lo, 'abl')} бага хуваагдагчдыг хасах ёстой.", f"The multiples below ${lo}$ have to be taken away.")), (n(m - lo), "arith")],
             ((f"${m} {D_} {k}$ нь ${m//k}$, үлдэгдэл ${m%k}$. Сүүлийнх нь ${k} {X_} {m//k} = {m//k*k}$, нийт ${v}$." if not lo else f"${m}$ хүртэл ${m//k}$, {W(lo, 'abl')} бага нь ${lo//k}$. ${m//k} - {lo//k} = {v}$."), (f"${m} {D_} {k}$ is ${m//k}$, remainder ${m%k}$. The last one is ${k} {X_} {m//k} = {m//k*k}$, so there are ${v}$." if not lo else f"Up to ${m}$ there are ${m//k}$, and ${lo//k}$ of them are below ${lo}$. ${m//k} - {lo//k} = {v}$.")),
             (f"{W(m, 'dat')} ${k}$ хэдэн удаа багтах вэ?", f"How many times does ${k}$ fit into ${m}$?"), [f"Eq(floor({m}/{k}) - floor({max(lo-1, 0)}/{k}), {v})"])


@B.kind("figure", 2, [(31, 8), (43, 9), (52, 7)])
def _(s, k):
    c = list(range(s, s + 18))
    g = [x for x in c if x % k == 0]
    t = table([n(x) for x in c[:6]], [[n(x) for x in c[6:12]], [n(x) for x in c[12:]]])
    return P(f"Хүснэгтээс {W(k, 'gen')} хуваагдагч бүрийг түүж бичээрэй.{t}", f"Write every multiple of ${k}$ in the table.{t}", L(g),
             [(L(g[:-1]), "missed-one"), (L([x + 1 for x in g if x + 1 in c]), "one-step-off"), (L(g[1:]), "missed-one"), (L([x for x in c if x % 10 == k]), "arith", ("Сүүлийн цифрээр нь биш, хувааж шалгана.", "Divide to check, do not go by the last digit."))],
             (", ".join(f"${x} = {k} {X_} {x//k}$" for x in g) + ".",) * 2, (f"Эхний хуваагдагчийг олоод {W(k, 'ins')} нэмээд яваарай.", f"Find the first one, then keep adding ${k}$."),
             [f"Eq({x} % {k}, 0)" for x in g] + [f"Eq({g[0]} - {k} < {s}, True)", f"Eq({g[-1]} + {k} > {s+17}, True)"])


@B.kind("explain", 2, [(3, 6, 20), (4, 8, 30), (5, 10, 50)])
def _(a, b, m):
    v = next(x for x in range(m + 1, m + 60) if x % a == 0 and x % b)
    return P(f"Билгүүн «{W(a, 'gen')} хуваагдагч бүр {W(b, 'gen')} хуваагдагч» гэв. Энэ буруу болохыг харуулах, {W(m, 'abl')} их хамгийн бага тоог олоорой.", f"Bilguun said: “Every multiple of ${a}$ is a multiple of ${b}$.” Find the smallest number greater than ${m}$ that shows he is wrong.", n(v),
             [(n(v + a), "condition-missed", (f"Энэ тоо {W(b, 'gen')} хуваагдагч тул Билгүүний буруу болохыг харуулахгүй.", f"This is a multiple of ${b}$, so it does not show that Bilguun is wrong.")), (n(m + 1), "condition-missed", (f"Энэ тоо {W(a, 'dat')} хуваагдах ёстой.", f"The number has to be a multiple of ${a}$.") if (m + 1) % a else ("Дахин шалгаарай.", "Check again.")), (n(v + 2 * a), "one-step-off", ("Үүнээс бага тоо бий.", "There is a smaller one.")), (n(v + 1), "condition-missed")],
             (f"${v} = {a} {X_} {v//a}$, харин {W(b, 'dat')} хуваахад ${v%b}$ үлдэнэ.", f"${v} = {a} {X_} {v//a}$, but dividing by ${b}$ leaves ${v%b}$."),
             (f"{W(a, 'dat')} хуваагдаад {W(b, 'dat')} хуваагдахгүй тоо хайгаарай.", f"Look for a number that ${a}$ divides and ${b}$ does not."), [f"Eq({v} % {a}, 0)", f"Ne({v} % {b}, 0)", f"{v} > {m}"] + [f"Or(Ne({x} % {a}, 0), Eq({x} % {b}, 0))" for x in range(m + 1, v)])


@B.kind("modelling", 1, [(12, 50), (8, 45), (15, 100)])
def _(k, m):
    p = m // k + 1
    v = p * k - m
    return P(f"Дэвтрийг ${k}$ ширхгээр нь багцалж зардаг. Ангид ${m}$ дэвтэр хэрэгтэй тул хамгийн цөөн багц авчээ. Хэдэн дэвтэр илүү гарах вэ?", f"Notebooks are sold in packs of ${k}$. A class needs ${m}$ notebooks and buys the fewest packs it can. How many notebooks are left over?", n(v),
             [(n(m % k), "remainder", ("Энэ нь дутах дэвтрийн тоо. Дахиад нэг багц авна.", "That is how many are still missing. One more pack is needed.")), (n(p), "stopped-early", ("Энэ нь багцын тоо.", "That is the number of packs.")), (n(v + 1), "one-step-off"), (n(p * k), "stopped-early", ("Энэ нь авсан дэвтрийн тоо.", "That is the number of notebooks bought."))],
             (f"${p-1}$ багцад ${k*(p-1)}$ дэвтэр байгаа тул хүрэлцэхгүй. ${p} {X_} {k} = {p*k}$, ${p*k} - {m} = {v}$.", f"${p-1}$ packs give only ${k*(p-1)}$. ${p} {X_} {k} = {p*k}$ and ${p*k} - {m} = {v}$."),
             (f"{W(m, 'abl')} багагүй байх {W(k, 'gen')} хуваагдагчийг олоорой.", f"Find the first multiple of ${k}$ that is at least ${m}$."), [f"Eq(ceiling(Rational({m},{k}))*{k} - {m}, {v})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Анхны ба зохиомол тоо", "Prime and composite numbers"),
         ("Анхны тоо яг хоёр хуваагчтай: $1$ ба өөрөө.", "A prime has exactly two factors: $1$ and itself."),
         ("Анхны тоог таних, анхны биш гэдгийг хуваагчаар нь харуулах.", "Recognise primes and show that a number is not prime by a factor."),
         ("$2$, $3$, $5$, $7$ тоонд хуваагдах эсэхийг дараалан шалгана. $1$ нь анхны ч биш, зохиомол ч биш.", "Try dividing by $2$, $3$, $5$ and $7$ in turn. $1$ is neither prime nor composite."))


@C.kind("direct", 1, [(20, 30, 27), (30, 40, 33), (40, 50, 49)])
def _(a, b, t):
    g = [x for x in range(a, b) if isprime(x)]
    return P(f"${a}$ ба ${b}$ хоёрын хооронд орших бүх анхны тоог бичээрэй.", f"Write all the prime numbers between ${a}$ and ${b}$.", L(g),
             [(L(sorted([*g, t])), "not-prime", (f"${t}$ анхны тоо биш: ${t} = {pf(t).split(' ')[0].split('^')[0]} {X_} {t//min(factorint(t))}$.", f"${t}$ is not prime: ${t} = {min(factorint(t))} {X_} {t//min(factorint(t))}$.")), (n(g[0]), "missed-one", MISS[len(g) - 1]), (L([x for x in range(a, b) if x % 2]), "not-prime", ("Сондгой тоо бүр анхны тоо биш.", "Not every odd number is prime.")), (n(g[-1]), "missed-one", MISS[len(g) - 1])],
             ("Тэгш тоонуудыг хасна. Үлдсэнээс " + ", ".join(f"${x} = {min(factorint(x))} {X_} {x//min(factorint(x))}$" for x in range(a + 1, b, 2) if not isprime(x)) + f" хасагдана. Анхны тоо нь {L(g)}.", "Leave out the even numbers. Of the rest, " + ", ".join(f"${x} = {min(factorint(x))} {X_} {x//min(factorint(x))}$" for x in range(a + 1, b, 2) if not isprime(x)) + f" drop out. The primes are {L(g)}."),
             ("Сондгой тоо бүрийг $3$, $5$, $7$ тоонд хувааж үзээрэй.", "Try dividing each odd number by $3$, $5$ and $7$."), [f"Eq(primepi({b}) - primepi({a}), {len(g)})"] + [f"Eq(divisor_count({x}), 2)" for x in g])


@C.kind("reverse", 1, [(51,), (77,), (85,)])
def _(m):
    p = min(factorint(m))
    return P(f"${m}$ зохиомол тоо. Түүний $1$-ээс их хамгийн бага хуваагчийг олоорой.", f"${m}$ is a composite number. Find its smallest factor greater than $1$.", n(p),
             [(n(m // p), "not-greatest", ("Энэ ч хуваагч мөн, гэхдээ үүнээс бага нь бий.", "This is a factor too, but there is a smaller one.")), (n(p - 1 if p == 3 else p - 2), "arith", (f"${m}$ энэ тоонд үлдэгдэлгүй хуваагдахгүй.", f"${m}$ does not divide by this without a remainder.")), (n(m), "stopped-early", ("Тоо өөрөөсөө бага хуваагчтай.", "The number has a smaller factor than itself.")), (n(p + 4), "arith")],
             (f"${m} {D_} {p} = {m//p}$. Үүнээс бага анхны тоонд хуваахад үлдэгдэл гарна.", f"${m} {D_} {p} = {m//p}$. Smaller primes leave a remainder."),
             ("$2$, $3$, $5$, $7$ тоонд дараалан хувааж үзээрэй.", "Try $2$, $3$, $5$ and $7$ in turn."), [f"Eq({m} % {p}, 0)"] + [f"Ne({m} % {q}, 0)" for q in range(2, p)])


@C.kind("figure", 2, [(11,), (31,), (51,)])
def _(s):
    c = list(range(s, s + 18))
    g = [x for x in c if isprime(x)]
    k = len(g)
    t = table([n(x) for x in c[:6]], [[n(x) for x in c[6:12]], [n(x) for x in c[12:]]])
    return P(f"Хүснэгтэд хэдэн анхны тоо байна вэ?{t}", f"How many prime numbers are in the table?{t}", n(k),
             [(n(9), "not-prime", ("Энэ нь сондгой тоонуудын тоо.", "That is the number of odd numbers.")), (n(k + 1), "extra-one", ("Нэг зохиомол тоог анхны гэж тоолжээ.", "One composite number was counted as prime.")), (n(k - 1), "missed-one")],
             (f"Анхны тоонууд: {L(g)}. Нийт ${k}$.", f"The primes are {L(g)}. That makes ${k}$."), ("Эхлээд тэгш тоо, дараа нь $3$, $5$, $7$ тоонд хуваагддагийг хасаарай.", "Cross out the even numbers, then those that $3$, $5$ or $7$ divides."),
             [f"Eq(primepi({s+17}) - primepi({s-1}), {k})"])


@C.kind("multi-step", 3, [(30, (2, 3), (25,)), (40, (2, 3), (25, 35)), (60, (2, 3, 5), (49,))])
def _(m, ps, g):
    pm = " ба ".join([", ".join(f"${p}$" for p in ps[:-1]), W(ps[-1], "gen")])
    pe = " and ".join([", ".join(f"${p}$" for p in ps[:-1]), f"${ps[-1]}$"])
    keep_m, keep_e = ", ".join(f"${p}$" for p in ps), ", ".join(f"${p}$" for p in ps)
    k = len(g)
    return P(f"$2$-оос ${m}$ хүртэлх тоог бичээд, {pm} хуваагдагчдыг хасав. Харин {keep_m} тоог үлдээсэн. {'Үлдсэн тоонуудаас цорын ганц зохиомол тоог' if k == 1 else 'Үлдсэн зохиомол тоонуудыг'} олоорой.", f"The numbers from $2$ to ${m}$ are written down and the multiples of {pe} are crossed out, but the numbers {keep_e} themselves are kept. {'Find the only composite number left.' if k == 1 else 'Find the composite numbers that are left.'}", L(g),
             [(L([*g, g[-1] + (4 if m != 60 else 10)]) if k == 1 else L(g[:-1]), "extra-one" if k == 1 else "missed-one"), (n(27 if m == 30 else 39 if m == 40 else 51), "condition-missed", ("Энэ тоо $3$-ын хуваагдагч тул хасагдсан.", "This is a multiple of $3$, so it was crossed out.")), (n(29 if m == 30 else 37 if m == 40 else 59), "condition-missed", ("Энэ бол анхны тоо.", "This is a prime number.")), (n(28 if m == 30 else 38), "condition-missed", ("Тэгш тоо хасагдсан.", "The even numbers were crossed out."))],
             (f"Үлдсэн зохиомол тооны анхны үржигдэхүүн бүр {W(ps[-1], 'abl')} их: " + ", ".join(f"${x} = {min(factorint(x))} {X_} {x//min(factorint(x))}$" for x in g) + ".", f"Every prime factor of a composite that is left is greater than ${ps[-1]}$: " + ", ".join(f"${x} = {min(factorint(x))} {X_} {x//min(factorint(x))}$" for x in g) + "."),
             (f"Дараагийн анхны тоо нь ${7 if ps[-1] == 5 else 5}$. Түүнийг юугаар үржүүлж болох вэ?", f"The next prime is ${7 if ps[-1] == 5 else 5}$. What can it be multiplied by?"),
             [f"Eq({len([x for x in range(2, m+1) if not isprime(x) and all(x % p for p in ps)])}, {k})"] + [f"Ne({x} % {p}, 0)" for x in g for p in ps] + [f"divisor_count({x}) > 2" for x in g])


@C.kind("open", 2, [(16,), (22,), (30,)])
def _(m):
    g = [(p, m - p) for p in range(2, m // 2 + 1) if isprime(p) and isprime(m - p)]
    pair = ("Нэг хосыг орхисон байна.", "One pair was missed.")
    ex = lambda v: "$" + ",\\ ".join(f"{a} + {b}" for a, b in v) + "$"
    bad = next((a, m - a) for a in (9, 15, 1) if 0 < m - a and (not isprime(a) or not isprime(m - a)) and a <= m)
    return P(f"{W(m, 'acc')} хоёр анхны тооны нийлбэр болгон бичих бүх боломжийг олоорой.", f"Write ${m}$ as a sum of two primes in every possible way.", ex(g),
             [(ex(g[:-1]), "missed-one", pair), (ex([(1, m - 1), *g]), "one-is-prime"), (ex([*g[:-1], (min(bad), max(bad))]), "not-prime", ("Нэг нэмэгдэхүүн нь анхны тоо биш.", "One of the numbers added is not prime.")), (ex(g[1:]), "missed-one", pair) if len(g) > 2 else (ex([*g, (2, m - 2)]), "not-prime")],
             (f"{W(m, 'abl')} бага анхны тоо бүрийг хасаж, үлдсэн нь анхны эсэхийг шалгана: {ex(g)}.", f"Subtract each smaller prime from ${m}$ and check whether the rest is prime: {ex(g)}."),
             ("$3$-аас эхэлж анхны тоонуудыг дараалан хасаж үзээрэй.", "Subtract the primes one after another, starting with $3$."), [f"Eq({a} + {b}, {m})" for a, b in g] + [f"Eq(divisor_count({x}), 2)" for p in g for x in p])


@C.kind("explain", 2, [("Анхны тоо бүр сондгой", "Every prime is odd", 2, "$2$ тэгш боловч яг хоёр хуваагчтай: $1$ ба $2$.", "$2$ is even, but it has exactly two factors: $1$ and $2$.", (3, 4, 1), ["Eq(divisor_count(2), 2)", "Eq(2 % 2, 0)"]),
                         ("$1$-ээс их сондгой тоо бүр анхны", "Every odd number greater than $1$ is prime", 9, "$9 = 3 \\cdot 3$. $3$, $5$, $7$ нь анхны тоо.", "$9 = 3 \\cdot 3$, while $3$, $5$ and $7$ are prime.", (15, 7, 4), ["Eq(9, 3*3)", "Eq(divisor_count(7), 2)", "Eq(divisor_count(5), 2)"]),
                         ("$3$ цифрээр төгссөн тоо бүр анхны", "Every number that ends in $3$ is prime", 33, "$3$, $13$, $23$ нь анхны, харин $33 = 3 \\cdot 11$.", "$3$, $13$ and $23$ are prime, but $33 = 3 \\cdot 11$.", (63, 23, 39), ["Eq(33, 3*11)", "Eq(divisor_count(23), 2)", "Eq(divisor_count(13), 2)"])])
def _(mn, en, v, wm, we, wr, ck):
    return P(f"Номин «{mn}» гэв. Энэ буруу болохыг харуулах хамгийн бага тоог олоорой.", f"Nomin said: “{en}.” Find the smallest number that shows she is wrong.", n(v),
             [(n(x), "condition-missed", ("Үүнээс бага тоо бий.", "There is a smaller one.") if x in (15, 63) else ("Энэ тоо Номины хэлсэнд харшлахгүй.", "This number does not contradict Nomin.")) for x in wr], (wm, we),
             ("Хэлсэн зүйлд таарахгүй тоог багаас нь эхэлж хайгаарай.", "Look for a number that breaks the claim, starting from the smallest."), ck)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Анхны үржигдэхүүнд задлах", "Prime factorisation"),
         ("Бүх үржигдэхүүн анхны тоо болтол задлаад, давтагдсаныг зэргээр бичнэ.", "Keep splitting until every factor is prime and write repeats as powers."),
         ("Тоог анхны үржигдэхүүнд задлах, задаргааг ашиглах.", "Write a number as a product of primes and use the product."),
         ("Хамгийн бага анхны тооноос эхэлж хуваана.", "Start dividing by the smallest prime."))


@D.kind("figure", 1, [(36, 4, 9, 2, 2, 3, None, 3), (60, 6, 10, 2, 3, None, 5, 2), (84, 12, 7, 4, None, None, None, 3)])
def _(top, l, r, ll, lr, rl, rr, v):
    f = tree(top, l, r, ll, "?" if lr is None else lr, *([] if r == 7 else ["?" if rl is None else rl, "?" if rr is None else rr]))
    par, o = (l, ll) if lr is None else (r, rl or rr)
    return P("Мод хэлбэрийн задаргаанд доод хоёр тооны үржвэр нь дээд тоо болно. Асуултын тэмдгийн оронд ямар тоо байх вэ?", "In this factor tree each number is the product of the two below it. What number replaces the question mark?", n(v),
             [(n(par), "stopped-early", ("Энэ бол дээд тоо.", "That is the number above.")), (n(par - o), "arith", ("Нийлбэр биш, үржвэр нь дээд тоо болно.", "The number above is a product, not a sum.")), (n(v + 1), "one-step-off"), (n(v + 3), "arith")],
             (f"${par} {D_} {o} = {v}$.",) * 2, ("Дээд тоог мэдэгдэж байгаа үржигдэхүүнд нь хуваагаарай.", "Divide the number above by the factor you know."), [f"Eq({v}*{o}, {par})", f"Eq({l}*{r}, {top})"], fig=f)


@D.kind("direct", 1, [(60,), (72,), (90,)])
def _(m):
    f = factorint(m)
    lp = max(f, key=f.get)
    one = f" {X_} ".join(map(str, f))
    rest = {**f}
    q = m // lp**2
    bad = f"{lp**2} {X_} {pf(q)}"
    low = f" {X_} ".join(str(p) if (e if p != lp else e - 1) == 1 else f"{p}^{e if p != lp else e - 1}" for p, e in f.items())
    lst = [p for p, e in f.items() for _i in range(e)]
    full = f" {X_} ".join(map(str, lst))
    return P(f"{W(m, 'acc')} анхны үржигдэхүүнд задалж, зэрэг ашиглан бичээрэй.", f"Write ${m}$ as a product of primes, using powers.", f"${pf(m)}$",
             [(f"${one}$", "wrong-power"), (f"${bad}$", "composite-left"), (f"${low}$", "wrong-power"), (f"$2 {X_} {m//2}$", "composite-left")],
             (f"${m} = {full} = {pf(m)}$.",) * 2, ("$2$-т хуваагдаж байвал $2$-оос эхлээрэй.", "If $2$ divides it, start with $2$."), [f"Eq({'*'.join(map(str, lst))}, {m})"] + [f"Eq(divisor_count({p}), 2)" for p in f])


@D.kind("figure", 1, [((132, 66, 33, 11, 1), 2), ((126, 63, 21, 7, 1), 1), ((150, 75, 25, 5, 1), 2)])
def _(c, i):
    ps = [a // b for a, b in zip(c, c[1:])]
    cell = lambda x, j: "$\\square$" if j == i else n(x)
    t = table([n(c[0]), n(ps[0])], [[cell(x, j), n(ps[j]) if j < len(ps) else " "] for j, x in enumerate(c) if j])
    return P(f"{W(c[0], 'acc')} анхны тоонд дараалан хувааж, хуваагчийг баруун талд нь бичив.{t}Хоосон нүдний тоог олоорой.", f"${c[0]}$ was divided by primes one after another, with each divisor on the right.{t}Find the missing number.", n(c[i]),
             [(n(c[i - 1] - ps[i - 1]), "arith", ("Хасахгүй, хуваана.", "Divide, do not subtract.")), (n(c[i] + 2), "arith"), (n(ps[i]), "stopped-early", ("Энэ бол хуваагч.", "That is the divisor.")), (n(c[i + 1]), "one-step-off", ("Энэ нь дараагийн мөрийн тоо.", "That is the number in the next row."))],
             (f"${c[i-1]} {D_} {ps[i-1]} = {c[i]}$. Задаргаа нь ${c[0]} = {pf(c[0])}$.", f"${c[i-1]} {D_} {ps[i-1]} = {c[i]}$. The factorisation is ${c[0]} = {pf(c[0])}$."),
             ("Дээд мөрийн тоог хажуугийнх нь хуваагчид хуваана.", "Divide the number in the row above by the divisor next to it."), [f"Eq({c[i-1]}/{ps[i-1]}, {c[i]})", f"Eq({'*'.join(map(str, ps))}, {c[0]})"])


@D.kind("reverse", 2, [("2^2", 4, 5, 220), ("3^2", 9, 1, 117), ("2", 2, 3, 102)])
def _(e, a, b, m):
    v = m // (a * b)
    s = f"{e} {X_} \\square" + (f" {X_} {b}" if b == 5 else "") if b != 3 else f"2 {X_} 3 {X_} \\square"
    return P(f"${s} = {m}$. Хоосон нүдэнд ямар анхны тоо байх вэ?", f"${s} = {m}$. Which prime goes in the box?", n(v),
             [(n(m // a if b > 1 else m // 3), "stopped-early", ("Бусад үржигдэхүүнд бүгдэд нь хуваана.", "Divide by all the other factors.")), (n(v - 2), "arith"), (n(v + 2), "arith"), (n(v * 2), "arith")],
             (f"${m} {D_} {a*b} = {v}$.",) * 2, ("Мэдэгдэж байгаа үржигдэхүүнүүдийн үржвэрийг олоорой.", "Find the product of the factors you know."), [f"Eq({a}*{b}*{v}, {m})", f"Eq(divisor_count({v}), 2)"])


@D.kind("multi-step", 3, [(84, 14), (198, 18), (280, 20)])
def _(m, k):
    v = m // k
    return P(f"$N = {pf(m)}$. $N$-ийг {W(k, 'dat')} хуваахад хэд гарах вэ?", f"$N = {pf(m)}$. What do you get when $N$ is divided by ${k}$?", n(v),
             [(n(k), "stopped-early", ("Энэ бол хуваагч.", "That is the divisor.")), (n(v * 2), "wrong-power"), (n(v + 1), "arith"), (n(v * 3), "wrong-power")],
             (f"${k} = {pf(k)}$. Эдгээр үржигдэхүүнийг задаргаанаас авч хаявал ${v}$ үлдэнэ.", f"${k} = {pf(k)}$. Taking these factors out of the product leaves ${v}$."),
             (f"{W(k, 'acc')} мөн анхны үржигдэхүүнд задлаарай.", f"Break ${k}$ into primes too."), [f"Eq({pf(m).replace(X_, '*').replace('^', '**')}, {m})", f"Eq({m}/{k}, {v})"])


@D.kind("find-the-mistake", 2, [(54, (2, 3, 9)), (80, (4, 4, 5)), (66, (6, 11))])
def _(m, v):
    w = f" {X_} ".join(map(str, v))
    q = [x for x in v if x > 1 and not isprime(x)]
    f = factorint(m)
    pw = any(e > 1 for e in f.values())
    return P(f"Сүхээ {W(m, 'acc')} анхны үржигдэхүүнд ${m} = {w}$ гэж задлав. Засаж{', зэрэг ашиглан' if pw else ''} бичээрэй.", f"Sukhee wrote ${m}$ as a product of primes: ${m} = {w}$. Correct it{', using powers' if pw else ''}.", f"${pf(m)}$",
             [(f"${w}$", "composite-left"), (f"${f' {X_} '.join(map(str, f))}$" if any(e > 1 for e in f.values()) else f"$3 {X_} {m//3}$", "wrong-power" if any(e > 1 for e in f.values()) else "composite-left"), (f"$2 {X_} {m//2}$", "composite-left"), (f"${q[0]} {X_} {m//q[0]}$", "composite-left")],
             (f"${q[0]} = {pf(q[0])}$ анхны тоо биш" + f". Тиймээс ${m} = {pf(m)}$.", f"${q[0]} = {pf(q[0])}$ is not prime" + f", so ${m} = {pf(m)}$."),
             ("Үржигдэхүүн бүр анхны тоо мөн үү?", "Is every factor prime?"), [f"Eq({'*'.join(map(str, v))}, {m})", f"Eq({'*'.join(f'{p}**{e}' for p, e in f.items())}, {m})", f"divisor_count({q[0]}) > 2"])


@D.kind("open", 3, [("Гурван өөр анхны хуваагчтай", "has three different prime factors", 30, (2, 3, 5), (12, 8, 42)), ("Дөрвөн анхны тооны үржвэр болдог (тоонууд давтагдаж болно)", "is a product of four primes (repeats are allowed)", 16, (2, 2, 2, 2), (210, 24, 8)), ("Хоёр өөр сондгой анхны хуваагчтай", "has two different odd prime factors", 15, (3, 5), (9, 6, 21))])
def _(mn, en, v, ps, wr):
    return P(f"{mn} хамгийн бага тоог олоорой.", f"Find the smallest number that {en}.", n(v),
             [(n(x), "condition-missed", ("Үүнээс бага тоо бий.", "There is a smaller one.") if x > v else ("Энэ тоо нөхцөлд тохирохгүй.", "This number does not fit the condition.")) for x in wr],
             (f"Хамгийн бага анхны тоонуудыг авна: ${f' {X_} '.join(map(str, ps))} = {v}$.", f"Take the smallest primes allowed: ${f' {X_} '.join(map(str, ps))} = {v}$."),
             ("Боломжтой хамгийн бага анхны тоонуудыг авч үржүүлээрэй.", "Multiply the smallest primes you can use."), [f"Eq({'*'.join(map(str, ps))}, {v})"] + [f"Eq(divisor_count({p}), 2)" for p in ps])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хамгийн их ерөнхий хуваагч", "Greatest common factor"),
         ("ХИЕХ нь хоёр тоог хоёуланг нь үлдэгдэлгүй хуваадаг хамгийн их тоо.", "The GCF is the largest number that divides both numbers."),
         ("Хоёр тооны ХИЕХ-ийг жагсаалтаар болон задаргаагаар олох.", "Find the GCF of two numbers from lists and from prime factors."),
         ("Хоёр задаргаанд хоёуланд нь орсон анхны тоонуудыг үржүүлнэ.", "Multiply the primes that appear in both factorisations."))


def gck(a, b):
    return [f"Eq(gcd({a}, {b}), {gcd(a, b)})"]


@E.kind("direct", 1, [(18, 30), (28, 42), (48, 60)])
def _(a, b):
    g = gcd(a, b)
    s = max(d for d in divisors(g) if d < g)
    return P(f"${a}$ ба ${b}$ тооны хамгийн их ерөнхий хуваагчийг олоорой.", f"Find the greatest common factor of ${a}$ and ${b}$.", n(g),
             [(n(s), "not-greatest"), (n(lcm(a, b)), "gcf-lcm-swap"), (n(b - a) if b - a != g else n(a // 2), "arith" if b - a != g else "not-common"), (n(2 * g), "not-common")],
             (f"Ерөнхий хуваагчид: {L(divisors(g))}. Хамгийн их нь ${g}$.", f"The common factors are {L(divisors(g))}. The greatest is ${g}$."),
             ("Бага тооны хуваагчдыг ихээс нь эхэлж шалгаарай.", "Test the factors of the smaller number, largest first."), gck(a, b))


@E.kind("figure", 2, [((2,), (2, 3), (5,)), ((7,), (3, 3), (2,)), ((3,), (2, 5), (2, 2))])
def _(l, c, r):
    from math import prod
    g, a, b = prod(c), prod(l + c), prod(r + c)
    return P("Зурагт $A$ ба $B$ тооны анхны үржигдэхүүнүүдийг харуулав. Дундах хэсэгт нь хоёуланд нь орсон үржигдэхүүн байна. $A$ ба $B$ тооны ХИЕХ-ийг олоорой.", "The picture shows the prime factors of the numbers $A$ and $B$. Those shared by both are in the middle. Find the GCF of $A$ and $B$.", n(g),
             [(n(sum(c)) if sum(c) != g else n(1), "added"), (n(prod(l + c + r)), "gcf-lcm-swap", ("Энэ нь ХБЕХ.", "That is the LCM.")), (n(max(c)) if max(c) != g else None, "not-greatest", ("Дундах бүх үржигдэхүүнийг үржүүлнэ.", "Multiply all the factors in the middle.")), (n(a), "not-common", ("Энэ нь $A$ тоо өөрөө.", "That is the number $A$ itself."))],
             (f"Дундах үржигдэхүүнүүд: ${f' {X_} '.join(map(str, c))} = {g}$. ($A = {a}$, $B = {b}$)", f"The factors in the middle: ${f' {X_} '.join(map(str, c))} = {g}$. ($A = {a}$, $B = {b}$)"),
             ("Хоёуланд нь орсон үржигдэхүүн аль нь вэ?", "Which factors belong to both?"), gck(a, b), fig=venn(l, c, r))


@E.kind("multi-step", 2, [(24, 60), (54, 90), (100, 140)])
def _(a, b):
    g = gcd(a, b)
    return P(f"$a = {pf(a)}$, $b = {pf(b)}$. $a$ ба $b$ тооны ХИЕХ-ийг олоорой.", f"$a = {pf(a)}$ and $b = {pf(b)}$. Find the GCF of $a$ and $b$.", n(g),
             [(n(lcm(a, b)), "gcf-lcm-swap"), (n(g // min(factorint(g))), "not-greatest"), (n(max(p for p in factorint(g))) if max(factorint(g)) != g else None, "not-greatest"), (n(2 * g), "not-common")],
             (f"Хоёуланд нь орсон үржигдэхүүн: ${pf(g)} = {g}$.", f"The factors in both: ${pf(g)} = {g}$."),
             ("Анхны тоо бүр хоёр задаргаанд хоёуланд нь хэдэн удаа орсон бэ?", "How many times does each prime appear in both?"), gck(a, b) + [f"Eq({pf(x).replace(X_, '*').replace('^', '**')}, {x})" for x in (a, b)])


@E.kind("explain", 2, [(13, 52, "$52 = 13 \\cdot 4$ тул $13$ өөрөө ерөнхий хуваагч", "$52 = 13 \\cdot 4$, so $13$ itself is a common factor", (1, 52, 26)), (24, 25, "дараалсан хоёр тоог зэрэг хуваадаг тоо зөвхөн $1$", "only $1$ divides two numbers in a row", (24, 5, 600)), (11, 17, "хоёулаа анхны тоо, ялгаатай тул ерөнхий хуваагч нь зөвхөн $1$", "both are prime and different, so only $1$ divides both", (11, 187, 28))])
def _(a, b, wm, we, wr):
    g = gcd(a, b)
    return P(f"Хуваагчдыг жагсаахгүйгээр ${a}$ ба ${b}$ тооны ХИЕХ-ийг хэлээрэй.", f"Give the GCF of ${a}$ and ${b}$ without listing factors.", n(g),
             [(n(x), "gcf-lcm-swap" if x == lcm(a, b) else "not-greatest" if g % x == 0 else "not-common") for x in wr], (f"ХИЕХ нь ${g}$, учир нь {wm}.", f"The GCF is ${g}$ because {we}."),
             ("Нэг нь нөгөөдөө хуваагдах уу?", "Does one of them divide the other?"), gck(a, b))


@E.kind("recall", 2, [(42, 56), (36, 60), (45, 75)])
def _(a, b):
    g = gcd(a, b)
    s = min(factorint(g))
    return P(f"${F(a, b)}$ бутархайг нэг алхмаар үл хураагдах болгохын тулд хүртвэр, хуваарийг ямар тоонд хуваах вэ?", f"By what number should the top and bottom of ${F(a, b)}$ be divided to reach lowest terms in one step?", n(g),
             [(n(s), "not-greatest", ("Хураагдсан ч дахин хураах боломжтой үлдэнэ.", "The fraction gets simpler but can be reduced again.")), (n(b - a) if b - a != g else n(a), "not-common"), (n(g // s) if g // s != s else n(2 * g), "not-greatest" if g // s != s else "not-common"), (n(lcm(a, b)), "gcf-lcm-swap"), (n(2 * g), "not-common")],
             (f"ХИЕХ нь ${g}$: ${F(a, b)} = {F(a//g, b//g)}$.", f"The GCF is ${g}$: ${F(a, b)} = {F(a//g, b//g)}$."),
             ("Хоёуланг нь хуваадаг хамгийн их тоог олоорой.", "Find the largest number that divides both."), gck(a, b) + [f"Eq(gcd({a//g}, {b//g}), 1)"])


@E.kind("reverse", 3, [(18, 9, 20, 30, 27), (20, 5, 20, 30, 25), (24, 8, 35, 45, 40)])
def _(b, g, lo, hi, v):
    c = [x for x in range(lo + 1, hi) if gcd(x, b) == g]
    assert c == [v]
    return P(f"Нэг тоо ${lo}$ ба ${hi}$ хоёрын хооронд оршино. Тэр тоо ба ${b}$ хоёрын ХИЕХ нь ${g}$. Тоог олоорой.", f"A number lies between ${lo}$ and ${hi}$. The GCF of this number and ${b}$ is ${g}$. Find the number.", n(v),
             [(n(v + g if v + g < hi + g else v - g), "condition-missed"), (n(v - 1), "condition-missed", (f"Энэ тоо {W(g, 'dat')} хуваагдахгүй.", f"${g}$ does not divide this number.")), (n(v + 1), "condition-missed", (f"Энэ тоо {W(g, 'dat')} хуваагдахгүй.", f"${g}$ does not divide this number.")), (n(g), "stopped-early", ("Энэ нь ХИЕХ нь.", "That is the GCF."))],
             (f"Тоо {W(g, 'gen')} хуваагдагч байх ёстой. ${lo}$ ба ${hi}$ хоёрын хооронд ийм тоо нь ${v}$.", f"The number must be a multiple of ${g}$. The one between ${lo}$ and ${hi}$ is ${v}$."),
             (f"Энэ завсарт {W(g, 'gen')} хуваагдагч аль вэ?", f"Which number in this range is a multiple of ${g}$?"), [f"Eq(gcd({v}, {b}), {g})", f"{lo} < {v}", f"{v} < {hi}"] + [f"Ne(gcd({x}, {b}), {g})" for x in range(lo + 1, hi) if x != v])


@E.kind("open", 3, [(24, 36), (27, 45), (40, 64)])
def _(a, b):
    g = gcd(a, b)
    s = g // min(factorint(g))
    ex = lambda k, x, y: f"${k} {X_} ({x} + {y})$"
    return P(f"Хоёр тооны ХИЕХ-ийг хаалтын өмнө гаргаж, ${a} + {b}$ нийлбэрийг үржвэр болгон бичээрэй.", f"Take the GCF of the two numbers in ${a} + {b}$ outside a bracket and write the sum as a product.", ex(g, a // g, b // g),
             [(ex(s, a // s, b // s), "not-greatest"), (ex(g, a, b), "stopped-early", ("Хаалт доторх тоонуудыг хуваах үлджээ.", "The numbers in the bracket still have to be divided.")), (ex(g, a // g, b), "stopped-early", ("Хоёр дахь тоог хуваагаагүй байна.", "The second number was not divided."))],
             (f"ХИЕХ нь ${g}$: ${a} = {g} {X_} {a//g}$, ${b} = {g} {X_} {b//g}$. Иймд ${a} + {b} = {g} {X_} ({a//g} + {b//g})$.", f"The GCF is ${g}$: ${a} = {g} {X_} {a//g}$, ${b} = {g} {X_} {b//g}$. So ${a} + {b} = {g} {X_} ({a//g} + {b//g})$."),
             ("Эхлээд хоёр тооны ХИЕХ-ийг олоорой.", "Find the GCF first."), gck(a, b) + [f"Eq({g}*({a//g} + {b//g}), {a} + {b})"])


# ---------------------------------------------------------------- F
M = Part("F", 2, ("Хамгийн бага ерөнхий хуваагдагч", "Least common multiple"),
         ("ХБЕХ нь хоёр тоонд хоёуланд нь үлдэгдэлгүй хуваагддаг хамгийн бага тоо.", "The LCM is the smallest number that both numbers divide."),
         ("Хоёр тооны ХБЕХ-ийг олж, хэрэглэх.", "Find and use the LCM of two numbers."),
         ("Их тооны хуваагдагчдыг дараалан шалгаж, бага тоонд хуваагдах эхнийхийг авна.", "Go through the multiples of the larger number and take the first that the smaller one divides."))


def lck(a, b):
    return [f"Eq(ilcm({a}, {b}), {lcm(a, b)})"]


@M.kind("direct", 1, [(6, 8), (9, 12), (10, 15)])
def _(a, b):
    m = lcm(a, b)
    return P(f"${a}$ ба ${b}$ тооны хамгийн бага ерөнхий хуваагдагчийг олоорой.", f"Find the least common multiple of ${a}$ and ${b}$.", n(m),
             [(n(a * b), "not-least"), (n(gcd(a, b)), "gcf-lcm-swap"), (n(a + b), "added"), (n(2 * b), "not-common")],
             (f"{W(b, 'gen')} хуваагдагчид: {L([b*i for i in range(1, m//b + 1)])}. Эдгээрээс {W(a, 'dat')} хуваагдах эхнийх нь ${m}$.", f"The multiples of ${b}$: {L([b*i for i in range(1, m//b + 1)])}. The first one that ${a}$ divides is ${m}$."),
             (f"{W(b, 'gen')} хуваагдагч бүрийг {W(a, 'dat')} хувааж үзээрэй.", f"Try dividing each multiple of ${b}$ by ${a}$."), lck(a, b))


@M.kind("figure", 2, [(4, 6, 3), (6, 9, 4), (8, 12, 3)])
def _(a, b, k):
    m = lcm(a, b)
    r = lambda x: [n(x * i) for i in range(1, 6)]
    t = table([n(x) for x in [a * i for i in range(1, 6)]] + ["$\\ldots$"], [r(b) + ["$\\ldots$"]])
    ord_m = {3: "гурав дахь", 4: "дөрөв дэх"}[k]
    ord_e = {3: "third", 4: "fourth"}[k]
    return P(f"Эхний мөрөнд {W(a, 'gen')}, хоёр дахь мөрөнд {W(b, 'gen')} хуваагдагчдыг бичив.{t}Хоёр мөрөнд хоёуланд нь гарах {ord_m} тоог олоорой.", f"The first row lists the multiples of ${a}$ and the second row those of ${b}$.{t}Find the {ord_e} number that appears in both rows.", n(k * m),
             [(n(m), "stopped-early", ("Энэ нь эхний ерөнхий хуваагдагч.", "That is the first common multiple.")), (n((k - 1) * m), "one-step-off", (f"Энэ нь {'хоёр' if k == 3 else 'гурав'} дахь ерөнхий хуваагдагч.", f"That is the {'second' if k == 3 else 'third'} common multiple.")), (n(k * a), "not-common"), (n(k * a * b), "multiplied", ("Эхний ерөнхий хуваагдагч нь тоонуудын үржвэр биш, түүнээс бага.", "The first common multiple is not the product of the numbers, it is smaller."))],
             (f"Эхний ерөнхий хуваагдагч нь ${m}$. Дараагийнх нь {W(m, 'ins')} нэмэгдсээр гарна: ${k} {X_} {m} = {k*m}$.", f"The first common multiple is ${m}$. The next ones go up by ${m}$: ${k} {X_} {m} = {k*m}$."),
             ("Эхний ерөнхий тоо нь хэд вэ? Дараагийнх нь хэдээр нэмэгдэх вэ?", "What is the first shared number? How much is added to get the next?"), lck(a, b) + [f"Eq({k}*{m}, {k*m})"])


@M.kind("multi-step", 2, [(8, 12, 80, 100), (6, 10, 100, 140), (9, 15, 50, 120)])
def _(a, b, lo, hi):
    m = lcm(a, b)
    v = [x for x in range(lo + 1, hi) if x % m == 0]
    assert len(v) == 1, v
    v = v[0]
    return P(f"${lo}$ ба ${hi}$ хоёрын хооронд ${a}$ ба ${b}$ тооны ерөнхий хуваагдагч нэг л байдаг. Түүнийг олоорой.", f"There is only one common multiple of ${a}$ and ${b}$ between ${lo}$ and ${hi}$. Find it.", n(v),
             [(n(m), "stopped-early", (f"Энэ нь ХБЕХ боловч ${lo}$ ба ${hi}$ хоёрын хооронд оршихгүй.", f"That is the LCM, but it is not between ${lo}$ and ${hi}$.")), (n((lo // b + 1) * b) if (lo // b + 1) * b != v else n(v - b), "not-common"), (n((lo // a + 1) * a) if (lo // a + 1) * a != v else n(v + a), "not-common")],
             (f"ХБЕХ нь ${m}$. ${m} {X_} {v//m} = {v}$.", f"The LCM is ${m}$. ${m} {X_} {v//m} = {v}$."), ("ХБЕХ-ийг олоод хуваагдагчдыг нь бодоорой.", "Find the LCM, then its multiples."), lck(a, b) + [f"Eq({v} % {m}, 0)", f"{v} - {m} <= {lo}", f"{v} + {m} >= {hi}"])


@M.kind("reverse", 3, [(8, 40, 5), (10, 30, 3), (9, 36, 4)])
def _(a, m, v):
    assert v == min(x for x in range(1, m + 1) if lcm(a, x) == m)
    return P(f"$n$ ба ${a}$ тооны ХБЕХ нь ${m}$. $n$ хамгийн багадаа хэд байх вэ?", f"The LCM of $n$ and ${a}$ is ${m}$. What is the smallest possible $n$?", n(v),
             [(n(m), "condition-missed", (f"ХБЕХ нь ${m}$ боловч үүнээс бага $n$ бий.", f"The LCM is ${m}$, but there is a smaller $n$.")), (n(v - 1), "condition-missed"), ((n(2 * v), "condition-missed", (f"ХБЕХ нь ${m}$ боловч үүнээс бага $n$ бий.", f"The LCM is ${m}$, but there is a smaller $n$.")) if lcm(a, 2 * v) == m else (n(2 * v), "condition-missed")), (n(m - a), "arith")],
             (f"${m} = {pf(m)}$, ${a} = {pf(a)}$. {W(a, 'dat')} дутуу байгаа хэсэг нь ${pf(v)}$, иймд $n = {v}$.", f"${m} = {pf(m)}$ and ${a} = {pf(a)}$. What ${a}$ is missing is ${pf(v)}$, so $n = {v}$."),
             (f"{W(m, 'gen')} хуваагчдыг багаас нь эхэлж шалгаарай.", f"Test the factors of ${m}$, starting from the smallest."), [f"Eq(ilcm({v}, {a}), {m})"] + [f"Ne(ilcm({x}, {a}), {m})" for x in range(1, v)])


@M.kind("recall", 2, [(1, 6, 3, 8), (5, 9, 1, 12), (3, 10, 4, 15)])
def _(p, a, q, b):
    from fractions import Fraction as Fr
    m = lcm(a, b)
    x, y = p * m // a, q * m // b
    s = Fr(p, a) + Fr(q, b)
    assert s.denominator == m
    return P(f"Хамгийн бага ерөнхий хуваарь ашиглан бодоорой: ${F(p, a)} + {F(q, b)}$.", f"Use the least common denominator to work out ${F(p, a)} + {F(q, b)}$.", f"${F(x+y, m)}$",
             [(f"${F(p+q, a+b)}$", "added", ("Хүртвэр, хуваарийг тус тусад нь нэмж болохгүй.", "Tops and bottoms are not added separately.")), (f"${F(p+q, m)}$", "stopped-early", ("Хүртвэрийг хуваарьтай нь ижил тоогоор үржүүлээгүй байна.", "The tops were not multiplied by the same numbers as the bottoms.")), (f"${F(x+y+1, m)}$", "arith")],
             (f"ХБЕХ нь ${m}$: ${F(x, m)} + {F(y, m)} = {F(x+y, m)}$.", f"The LCM is ${m}$: ${F(x, m)} + {F(y, m)} = {F(x+y, m)}$."), (f"${a}$ ба ${b}$ тооны ХБЕХ хэд вэ?", f"What is the LCM of ${a}$ and ${b}$?"), lck(a, b) + [f"Eq(Rational({p},{a}) + Rational({q},{b}), Rational({x+y},{m}))"])


@M.kind("find-the-mistake", 2, [(8, 12), (6, 15), (14, 21)])
def _(a, b):
    m = lcm(a, b)
    return P(f"Анужин ${a}$ ба ${b}$ тооны ХБЕХ нь ${a} {X_} {b} = {a*b}$ гэв. Үүнээс бага ерөнхий хуваагдагч бий. ХБЕХ-ийг зөв олоорой.", f"Anujin said that the LCM of ${a}$ and ${b}$ is ${a} {X_} {b} = {a*b}$. There is a smaller common multiple. Find the right LCM.", n(m),
             [(n(a * b), "not-least"), (n(gcd(a, b)), "gcf-lcm-swap"), (n(2 * b) if 2 * b != m else n(3 * a - a // 2), "not-common"), (n(a + b), "added")],
             (f"${m} = {a} {X_} {m//a} = {b} {X_} {m//b}$. Хоёр тоо ерөнхий хуваагчтай (${gcd(a, b)}$) үед үржвэр нь ХБЕХ-ээс их гарна.", f"${m} = {a} {X_} {m//a} = {b} {X_} {m//b}$. When the numbers share a factor (${gcd(a, b)}$), the product is larger than the LCM."),
             (f"{W(b, 'gen')} хуваагдагчдыг дараалан шалгаарай.", f"Go through the multiples of ${b}$."), lck(a, b) + [f"{m} < {a*b}"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
         ("Тэнцүү хэсэгт хуваах бол ХИЕХ, давтагдаж дахин таарах бол ХБЕХ хэрэгтэй.", "Sharing into equal groups needs the GCF. Things that repeat and meet again need the LCM."),
         ("ХИЕХ, ХБЕХ хоёрын аль нь хэрэгтэйг тогтоож, бодлого бодох.", "Decide whether the GCF or the LCM is needed and solve the problem."),
         ("Хариу нь өгсөн тоонуудаас бага байх уу, их байх уу гэж эхлээд бодоорой.", "Ask first whether the answer should be smaller or larger than the given numbers."))


@G.kind("stripped-drill", 1, [("$48$ алим, $36$ жүржийг үлдээлгүй, ижил бүрэлдэхүүнтэй аль болох олон уутанд хийнэ. Уутны тоог олно.", "$48$ apples and $36$ oranges are packed into as many identical bags as possible with nothing left over. We want the number of bags.", 1, 48, 36, "Уутны тоо $48$ ба $36$ тооны ерөнхий хуваагч байна", "The number of bags must be a factor of both $48$ and $36$"),
                               ("Нэг гэрэл $6$ секунд, нөгөө нь $10$ секунд тутамд анивчина. Одоо зэрэг анивчив. Дараагийн удаа хэдэн секундийн дараа зэрэг анивчихыг олно.", "One light flashes every $6$ seconds and another every $10$ seconds. They have just flashed together. We want the time until they next do so.", 0, 6, 10, "Хугацаа $6$ ба $10$ тооны ерөнхий хуваагдагч байна", "The time must be a multiple of both $6$ and $10$"),
                               ("$90$ см ба $60$ см урттай хоёр туузыг үлдэгдэлгүй, ижил урттай хэсгүүдэд хайчилна. Хэсгийн хамгийн их уртыг олно.", "Two ribbons, $90$ cm and $60$ cm long, are cut into pieces of the same length with nothing left over. We want the longest possible piece.", 1, 90, 60, "Хэсгийн урт $90$ ба $60$ тооны ерөнхий хуваагч байна", "The length must be a factor of both $90$ and $60$")])
def _(mn, en, isg, a, b, wm, we):
    r, o = (GCF, LCM) if isg else (LCM, GCF)
    return P(f"{mn} ХИЕХ, ХБЕХ хоёрын аль нь хэрэгтэй вэ? Бодох шаардлагагүй.", f"{en} Is the GCF or the LCM needed? Do not work it out.", r,
             [(o, "gcf-lcm-swap"), (("хоёр тооны үржвэр", "their product"), "multiplied", ("Үржвэр нь энд хэрэггүй.", "The product is not what is needed.")), (("хоёр тооны ялгавар", "their difference"), "arith", ("Ялгавар нь энд хэрэггүй.", "The difference is not what is needed."))],
             (f"{wm}, тиймээс {r[0]} хэрэгтэй.", f"{we}, so {r[1]} is needed."), ("Хариу нь өгсөн тоонуудаас их үү, бага уу?", "Will the answer be larger or smaller than the given numbers?"), [f"Eq({'gcd' if isg else 'ilcm'}({a}, {b}), {gcd(a, b) if isg else lcm(a, b)})"])


@G.kind("modelling", 1, [(24, 36, "чихэр", "шоколад", "sweets", "chocolates"), (40, 60, "харандаа", "дэвтэр", "pencils", "notebooks"), (28, 42, "алим", "мандарин", "apples", "mandarins")])
def _(a, b, x, y, ex, ey):
    g = gcd(a, b)
    return P(f"${a}$ {x}, ${b}$ {y} байна. Бүгдийг нь үлдээлгүй, ижил бэлгүүдэд хуваана. Хамгийн олондоо хэдэн бэлэг бэлтгэх вэ?", f"There are ${a}$ {ex} and ${b}$ {ey}. They are all shared out into identical gifts. What is the largest number of gifts?", n(g),
             [(n(g // 2), "not-greatest"), (n(lcm(a, b)), "gcf-lcm-swap"), (n(a // g), "stopped-early", ("Энэ нь нэг бэлэгт орох тоо.", "That is how many go into one gift.")), (n(b - a) if b - a != g else n(2 * g), "arith")],
             (f"${a}$ ба ${b}$ тооны ХИЕХ нь ${g}$. Нэг бэлэгт ${a//g}$ {x}, ${b//g}$ {y} орно.", f"The GCF of ${a}$ and ${b}$ is ${g}$. Each gift gets ${a//g}$ {ex} and ${b//g}$ {ey}."),
             ("Бэлгийн тоо хоёр тоог хоёуланг нь хуваах ёстой.", "The number of gifts must divide both numbers."), gck(a, b))


@G.kind("modelling", 2, [(12, 18), (15, 20), (10, 25)])
def _(a, b):
    m = lcm(a, b)
    t = lambda k: f"${8 + k//60}:{k%60:02d}$"
    return P(f"Нэг чиглэлийн автобус ${a}$ минут, нөгөө чиглэлийнх ${b}$ минут тутамд хөдөлдөг. $8:00$ цагт хоёулаа зэрэг хөдөлжээ. Дараагийн удаа хэдэн цагт зэрэг хөдлөх вэ?", f"Buses on one route leave every ${a}$ minutes and on another every ${b}$ minutes. At $8:00$ they left together. At what time will they next leave together?", t(m),
             [(t(a + b), "added"), (t(gcd(a, b)), "gcf-lcm-swap"), (t(a * b), "multiplied"), (t(2 * m), "not-least")],
             (f"${a}$ ба ${b}$ тооны ХБЕХ нь ${m}$. $8:00$ цагаас ${m}$ минутын дараа {t(m)} болно.", f"The LCM of ${a}$ and ${b}$ is ${m}$. ${m}$ minutes after $8:00$ is {t(m)}."),
             ("Хэдэн минутын дараа зэрэг хөдлөхийг эхлээд олоорой.", "First find after how many minutes they leave together."), lck(a, b) + [f"Eq(8*60 + {m}, {8 + m//60}*60 + {m%60})"])


@G.kind("figure", 2, [(12, 8), (10, 6), (12, 9)])
def _(w, h):
    g = gcd(w, h)
    v = (w // g) * (h // g)
    s = max(d for d in divisors(g) if d < g)
    return P("Дөрвөлжин шугамтай цаасан дээр тэгш өнцөгт зурав. Нэг нүдний тал $1$ см. Түүнийг үлдэгдэлгүй, хамгийн том ижил квадратуудад хуваавал хэдэн квадрат гарах вэ?", "A rectangle is drawn on squared paper. One square is $1$ cm wide. It is cut into the largest possible equal squares with nothing left over. How many squares are there?", n(v),
             [(n((w // s) * (h // s)), "not-greatest", ("Үүнээс том квадратаар хувааж болно.", "Larger squares are possible.")), (n(g), "stopped-early", ("Энэ нь квадратын тал.", "That is the side of a square.")), (n(w // g + h // g), "added", ("Мөр, баганын тоог үржүүлнэ.", "Multiply the rows by the columns.")), (n(v + 1), "one-step-off")],
             (f"Талууд ${w}$ ба ${h}$ см, ХИЕХ нь ${g}$. ${w} {D_} {g} = {w//g}$, ${h} {D_} {g} = {h//g}$, ${w//g} {X_} {h//g} = {v}$.", f"The sides are ${w}$ and ${h}$ cm and the GCF is ${g}$. ${w} {D_} {g} = {w//g}$, ${h} {D_} {g} = {h//g}$ and ${w//g} {X_} {h//g} = {v}$."),
             ("Квадратын тал хоёр талын уртыг хоёуланг нь хуваах ёстой.", "The side of a square must divide both lengths."), gck(w, h) + [f"Eq({w}*{h}/{g}**2, {v})"], fig=paper(w, h))


@G.kind("multi-step", 3, [(4, 6, 1, 30, 40), (3, 5, 2, 40, 55), (6, 8, 3, 45, 60)])
def _(a, b, r, lo, hi):
    m = lcm(a, b)
    c = [x for x in range(lo + 1, hi) if x % a == r and x % b == r]
    assert len(c) == 1
    v = c[0]
    return P(f"Зусланд ирсэн хүүхдүүдийг {W(a, 'ins')} ч, {W(b, 'ins')} ч бүлэглэхэд ${r}$ хүүхэд илүү гарна. Хүүхдийн тоо ${lo}$ ба ${hi}$ хоёрын хооронд. Хэдэн хүүхэд ирсэн бэ?", f"When the children at a camp are put into groups of ${a}$ or into groups of ${b}$, ${r}$ {'child is' if r == 1 else 'children are'} left over. There are between ${lo}$ and ${hi}$ children. How many are there?", n(v),
             [(n(v - r), "remainder"), (n(m + r), "condition-missed", (f"Энэ тоо ${lo}$ ба ${hi}$ хоёрын хооронд оршихгүй.", f"This is not between ${lo}$ and ${hi}$.")), (n(v - 2 * r), "remainder", ("Үлдэгдлийг хасахгүй, нэмнэ.", "Add the remainder, do not subtract it.")), (n(v + 2), "arith")],
             (f"ХБЕХ нь ${m}$. ${m} {X_} {(v-r)//m} = {v-r}$, илүү ${r}$ хүүхдийг нэмбэл ${v}$.", f"The LCM is ${m}$. ${m} {X_} {(v-r)//m} = {v-r}$, and with ${r}$ more it is ${v}$."),
             (f"Илүү гарсныг хасвал үлдсэн тоо ${a}$ ба ${b}$ хоёуланд нь хуваагдана.", f"Without the ones left over, the number is a multiple of both ${a}$ and ${b}$."), lck(a, b) + [f"Eq({v} % {a}, {r})", f"Eq({v} % {b}, {r})", f"{lo} < {v}", f"{v} < {hi}"])


@G.kind("modelling", 2, [(8, 6), (4, 10), (8, 12)])
def _(a, b):
    m = lcm(a, b)
    v = m // b
    return P(f"Хиам ${a}$ ширхгээр, талх ${b}$ ширхгээр савласан. Хиам, талхыг тэнцүү тоогоор авахын тулд хамгийн цөөндөө хэдэн багц талх авах вэ?", f"Sausages come in packs of ${a}$ and rolls in packs of ${b}$. To have the same number of each, what is the smallest number of packs of rolls to buy?", n(v),
             [(n(m // a), "arith", ("Энэ нь хиамны багцын тоо.", "That is the number of packs of sausages.")), (n(m), "stopped-early", ("Энэ нь талхны тоо, багцын тоо биш.", "That is the number of rolls, not of packs.")), (n(a), "multiplied", ("Үүнээс цөөн багцаар болно.", "Fewer packs are enough.")), (n(gcd(a, b)), "gcf-lcm-swap"), (n(v + 2), "arith")],
             (f"ХБЕХ нь ${m}$. Талхны багц: ${m} {D_} {b} = {v}$.", f"The LCM is ${m}$. Packs of rolls: ${m} {D_} {b} = {v}$."),
             ("Эхлээд тус бүрээс хэдэн ширхэг авахыг олоорой.", "First find how many of each there will be."), lck(a, b) + [f"Eq({v}*{b}, {m})"])


COL = [("Улаан", "Red"), ("Шар", "Yellow"), ("Ногоон", "Green")]


@G.kind("figure", 3, [(36, 48, 84), (24, 40, 56), (30, 45, 75)])
def _(*v):
    g = gcd(gcd(v[0], v[1]), v[2])
    k = [x // g for x in v]
    s = sum(k)
    d = max(x for x in divisors(g) if x < g)
    tb = lambda j: table([("Тууз", "Ribbon")[j], *[c[j] for c in COL]], [[("Урт, см", "Length, cm")[j], *map(n, v)]])
    return P(f"Гурван туузыг үлдэгдэлгүй, ижил урттай, аль болох урт хэсгүүдэд хайчилна.{tb(0)}Нийт хэдэн хэсэг гарах вэ?", f"Three ribbons are cut into equal pieces, as long as possible, with nothing left over.{tb(1)}How many pieces are there in all?", n(s),
             [(n(g), "stopped-early", ("Энэ нь нэг хэсгийн урт.", "That is the length of one piece.")), (n(sum(v) // d), "not-greatest", ("Хэсгийг үүнээс урт болгож болно.", "The pieces can be longer.")), (n(3), "arith"), (n(s + 1), "one-step-off")],
             (f"Гурван уртын ХИЕХ нь ${g}$ см. ${k[0]} + {k[1]} + {k[2]} = {s}$ хэсэг.", f"The GCF of the three lengths is ${g}$ cm. ${k[0]} + {k[1]} + {k[2]} = {s}$ pieces."),
             ("Гурван уртыг бүгдийг нь хуваадаг хамгийн их тоог олоорой.", "Find the largest number that divides all three lengths."), [f"Eq(gcd(gcd({v[0]}, {v[1]}), {v[2]}), {g})", f"Eq(({v[0]} + {v[1]} + {v[2]})/{g}, {s})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Хуваагч, хуваагдагч, анхны тоо, ХИЕХ, ХБЕХ бүгд орно.", "Factors, multiples, primes, the GCF and the LCM all together."),
         ("Нэг бодлогод хэд хэдэн ойлголтыг зэрэг хэрэглэх.", "Use several ideas in one problem."),
         ("Нөхцөл бүрийг тусад нь бичээд, бүгдийг хангах тоог хайна.", "Write down each condition, then look for the number that fits them all."))


@H.kind("find-the-mistake", 1, [(24, 6), (48, 16), (54, 18)])
def _(m, x):
    d = [y for y in divisors(m) if y != x]
    return P(f"Номин {W(m, 'gen')} бүх хуваагчийг бичлээ гэв: {L(d)}. Нэгийг нь орхижээ. Аль тоог орхисон бэ?", f"Nomin says these are all the factors of ${m}$: {L(d)}. She left one out. Which one?", n(x),
             [(n(x - 1), "one-step-off", (f"${m}$ энэ тоонд үлдэгдэлгүй хуваагдахгүй.", f"This does not divide ${m}$.")), (n(x + 4 if m % (x + 4) else x + 1), "arith", (f"${m}$ энэ тоонд үлдэгдэлгүй хуваагдахгүй.", f"This does not divide ${m}$.")), (n(2 * m), "factor-multiple-swap")],
             (f"Хосгүй үлдсэн хуваагч нь ${m//x}$: ${m} {D_} {m//x} = {x}$.", f"The factor without a partner is ${m//x}$: ${m} {D_} {m//x} = {x}$."), ("Хуваагчдыг хосолж үзээрэй.", "Pair up the factors."), [f"Eq({x}*{m//x}, {m})", f"Eq(divisor_count({m}), {len(d)+1})"])


KID = [("Батаа", "Bataa"), ("Марал", "Maral"), ("Сүхээ", "Sukhee")]


@H.kind("find-the-mistake", 2, [((("$37$ бол анхны тоо", "$37$ is prime"), ("$12$ нь $4$-ийн хуваагч", "$12$ is a factor of $4$"), ("$45$ нь $9$-ийн хуваагдагч", "$45$ is a multiple of $9$")), 1, "Эсрэгээрээ $4$ нь $12$-ын хуваагч", "It is the other way round: $4$ is a factor of $12$", ["Ne(4 % 12, 0)", "Eq(12 % 4, 0)", "Eq(divisor_count(37), 2)", "Eq(45 % 9, 0)"]),
                                 ((("$57$ бол анхны тоо", "$57$ is prime"), ("$1$ бол анхны тоо биш", "$1$ is not prime"), ("$91$ бол зохиомол тоо", "$91$ is composite")), 0, "$57 = 3 \\cdot 19$", "$57 = 3 \\cdot 19$", ["Eq(57, 3*19)", "Eq(91, 7*13)", "Eq(divisor_count(1), 1)"]),
                                 ((("$8$ ба $15$ тооны ХИЕХ нь $1$", "The GCF of $8$ and $15$ is $1$"), ("$5$ ба $20$ тооны ХБЕХ нь $20$", "The LCM of $5$ and $20$ is $20$"), ("$6$ ба $9$ тооны ХБЕХ нь $54$", "The LCM of $6$ and $9$ is $54$")), 2, "$18$ ч $6$ ба $9$ хоёуланд нь хуваагдана, иймд ХБЕХ нь $18$", "$18$ is already a multiple of both $6$ and $9$, so the LCM is $18$", ["Eq(gcd(8, 15), 1)", "Eq(ilcm(5, 20), 20)", "Eq(ilcm(6, 9), 18)"])])
def _(cl, i, wm, we, ck):
    tb = lambda k: table([("Сурагч", "Student")[k], ("Хэлсэн нь", "Claim")[k]], [[KID[j][k], cl[j][k]] for j in range(3)])
    ok = [j for j in range(3) if j != i]
    return P(f"Гурван сурагчийн нэг нь буруу хэлжээ.{tb(0)}Хэн буруу хэлсэн бэ?", f"One of these students is wrong.{tb(1)}Who is it?", KID[i],
             [(KID[j], "condition-missed", ("Энэ сурагч зөв хэлсэн.", "This student is right.")) for j in ok] + [(("бүгд зөв", "all are right"), "condition-missed", ("Нэг нь алдаатай.", "One of them has a mistake."))],
             (f"{KID[i][0]} буруу хэлсэн. {wm}.", f"{KID[i][1]} is wrong. {we}."), ("Хүн бүрийн хэлснийг тооцоогоор шалгаарай.", "Check each claim by calculating."), ck)


@H.kind("reverse", 2, [(12, 120, 30, 100, 60), (8, 72, 10, 50, 24), (15, 90, 20, 80, None)])
def _(k, m, lo, hi, v):
    c = [x for x in range(lo + 1, hi) if x % k == 0 and m % x == 0]
    ev = len(c) > 1
    c = [x for x in c if not ev or x % 2 == 0]
    assert len(c) == 1, c
    v = c[0]
    ex = (" Уг тоо тэгш.", " It is even.") if ev else ("", "")
    oth = [x for x in range(lo + 1, hi) if x % k == 0 and x != v]
    od = [x for x in divisors(m) if x % k and lo < x < hi]
    fit = [x for x in sorted([*oth, v]) if m % x == 0]
    end = (f"${m}$ нь эдгээрээс ${fit[0]}$ ба ${fit[-1]}$ тоонд хуваагдана. Тэгш нь ${v}$.", f"Of these, ${fit[0]}$ and ${fit[-1]}$ are factors of ${m}$. The even one is ${v}$.") if ev else (f"${m} {D_} {v} = {m//v}$ тул тохирох тоо нь ${v}$.", f"Since ${m} {D_} {v} = {m//v}$, the number is ${v}$.")
    assert len(fit) == (2 if ev else 1)
    return P(f"Нэг тоо {W(k, 'dat')} хуваагдана. ${m}$ нь тэр тоонд хуваагдана. Тоо ${lo}$ ба ${hi}$ хоёрын хооронд.{ex[0]} Тэр тоог олоорой.", f"A number is a multiple of ${k}$ and a factor of ${m}$. It is between ${lo}$ and ${hi}$.{ex[1]} Find it.", n(v),
             [(n(oth[0]), "condition-missed", (f"${m}$ энэ тоонд хуваагдахгүй." if m % oth[0] else "Энэ тоо сондгой.", f"This is not a factor of ${m}$." if m % oth[0] else "This number is odd.")), (n(oth[-1]), "condition-missed"), (n(od[0]) if od else None, "condition-missed", (f"Энэ тоо {W(k, 'dat')} хуваагдахгүй.", f"This is not a multiple of ${k}$.")), (n(k), "condition-missed", (f"Энэ тоо ${lo}$ ба ${hi}$ хоёрын хооронд оршихгүй.", f"This is not between ${lo}$ and ${hi}$."))],
             (f"{W(k, 'gen')} хуваагдагчид: {L(sorted([*oth, v]))}. {end[0]}", f"The multiples of ${k}$: {L(sorted([*oth, v]))}. {end[1]}"),
             (f"Энэ завсар дахь {W(k, 'gen')} хуваагдагчдыг бичээрэй.", f"List the multiples of ${k}$ in this range."), [f"Eq({v} % {k}, 0)", f"Eq({m} % {v}, 0)", f"{lo} < {v}", f"{v} < {hi}"] + ([f"Eq({v} % 2, 0)"] if ev else []))


@H.kind("multi-step", 2, [(12, 18), (20, 30), (16, 24)])
def _(a, b):
    g, m = gcd(a, b), lcm(a, b)
    v = m - g
    return P(f"${a}$ ба ${b}$ тооны ХБЕХ нь ХИЕХ-ээс хэдээр их вэ?", f"By how much is the LCM of ${a}$ and ${b}$ greater than their GCF?", n(v),
             [(n(m + g), "added", ("Нэмэхгүй, хасна.", "Subtract, do not add.")), (n(a * b - g), "not-least", (f"${a} {X_} {b}$ үржвэр нь ХБЕХ биш.", f"The product ${a} {X_} {b}$ is not the LCM.")), (n(m // g), "arith", ("Хэд дахин их болохыг биш, хэдээр их болохыг асуусан.", "The question is how much more, not how many times.")), (n(b - a), "arith")],
             (f"ХБЕХ нь ${m}$, ХИЕХ нь ${g}$. ${m} - {g} = {v}$.", f"The LCM is ${m}$ and the GCF is ${g}$. ${m} - {g} = {v}$."), ("Хоёуланг нь тусад нь олоорой.", "Find each of them first."), gck(a, b) + lck(a, b) + [f"Eq({m} - {g}, {v})"])


@H.kind("explain", 3, [("$b$ тоо $a$ тоонд үлдэгдэлгүй хуваагдана.", "$a$ is a factor of $b$.", GCF, "a", ("b", "1", "ab"), "$a$ нь $a$-г ч, $b$-г ч хуваана. $a$-аас их хуваагч $a$-д байхгүй. Жишээ нь $6$ ба $18$ тооны ХИЕХ нь $6$.", "$a$ divides both $a$ and $b$, and nothing larger than $a$ divides $a$. For example, the GCF of $6$ and $18$ is $6$.", ["Eq(gcd(6, 18), 6)", "Eq(gcd(5, 35), 5)"]),
                        ("$b$ тоо $a$ тоонд үлдэгдэлгүй хуваагдана.", "$a$ is a factor of $b$.", LCM, "b", ("a", "ab", "1"), "$b$ нь $a$-д ч, өөртөө ч хуваагдана. Үүнээс бага тоо $b$-д хуваагдахгүй. Жишээ нь $6$ ба $18$ тооны ХБЕХ нь $18$.", "$b$ is a multiple of both $a$ and itself, and no smaller number is a multiple of $b$. For example, the LCM of $6$ and $18$ is $18$.", ["Eq(ilcm(6, 18), 18)", "Eq(ilcm(5, 35), 35)"]),
                        ("$a$ ба $b$ нь хоёр өөр анхны тоо.", "$a$ and $b$ are two different primes.", LCM, "ab", ("1", "a", "b"), "Ерөнхий хуваагч нь зөвхөн $1$ тул ХБЕХ нь үржвэр $ab$. Жишээ нь $3$ ба $7$ тооны ХБЕХ нь $21$.", "Their only common factor is $1$, so the LCM is the product $ab$. For example, the LCM of $3$ and $7$ is $21$.", ["Eq(ilcm(3, 7), 3*7)", "Eq(ilcm(5, 11), 5*11)"])])
def _(mn, en, w, v, wr, wm, we, ck):
    both = ("Энэ тоо хоёуланд нь хуваагдахгүй.", "This is not a multiple of both numbers.")
    fb = {("a", "1"): ("$a$ нь ерөнхий хуваагч бөгөөд $1$-ээс их байж болно.", "$a$ is a common factor and it can be greater than $1$."),
          ("b", "1"): ("ХБЕХ нь $b$-д хуваагдах ёстой.", "The LCM has to be a multiple of $b$."), ("ab", "a"): both, ("ab", "b"): both}
    return P(f"{mn} $a$ ба $b$ тооны {w[0]}-ийг үсгээр илэрхийлж бичээрэй.", f"{en} Write {w[1]} of $a$ and $b$ using letters.", n(v),
             [(n(x), "condition-missed", fb[v, x]) if (v, x) in fb else (n(x), "multiplied" if x == "ab" else "gcf-lcm-swap") for x in wr], (wm, we), ("Нөхцөлд тохирох хоёр тоо авч үзээрэй.", "Try two numbers that fit."), ck)


@H.kind("reverse", 3, [(12, 4, 60), (18, 6, 36), (15, 5, 75)])
def _(a, g, m):
    b = g * m // a
    assert gcd(a, b) == g and lcm(a, b) == m
    return P(f"Хоёр тооны үржвэр нь ХИЕХ, ХБЕХ хоёрынх нь үржвэртэй тэнцүү байдаг. Хоёр тооны нэг нь ${a}$, ХИЕХ нь ${g}$, ХБЕХ нь ${m}$. Нөгөө тоог олоорой.", f"The product of two numbers always equals their GCF times their LCM. One number is ${a}$, the GCF is ${g}$ and the LCM is ${m}$. Find the other number.", n(b),
             [(n(m // a) if m // a != b else n(m - a), "stopped-early", ("ХИЕХ-ээр үржүүлээгүй байна.", "The GCF was left out.")), (n(g * m), "stopped-early", ("Энэ нь хоёр тооны үржвэр.", "That is the product of the two numbers.")), (n(m // g), "arith"), (n(b + g), "one-step-off")],
             (f"${g} {X_} {m} = {g*m}$, ${g*m} {D_} {a} = {b}$.",) * 2, ("Эхлээд хоёр тооны үржвэрийг олоорой.", "Find the product of the two numbers first."), [f"Eq(gcd({a}, {b}), {g})", f"Eq(ilcm({a}, {b}), {m})", f"Eq({a}*{b}, {g}*{m})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхамтай, арга олж бодох бодлого.", "Stretch problems that need a plan and several steps."),
         ("Хуваагч, хуваагдагчийн бүх аргыг хамтад нь ашиглах.", "Use everything about factors and multiples together."),
         ("Жижиг тоогоор туршиж, зүй тогтлыг нь хараарай.", "Try small numbers and look for a pattern."))


@X.kind("open", 4, [(6, 12), (5, 16), (8, 24)])
def _(k, v):
    assert v == min(x for x in range(1, 200) if len(divisors(x)) == k)
    return P(f"Яг ${k}$ хуваагчтай хамгийн бага тоог олоорой.", f"Find the smallest number that has exactly ${k}$ factors.", n(v),
             [(n({6: 18, 5: 81, 8: 30}[k]), "not-least", (f"Энэ тоо ${k}$ хуваагчтай ч үүнээс бага нь бий.", f"It has ${k}$ factors, but there is a smaller one.")), (n({6: 6, 5: 10, 8: 8}[k]), "condition-missed", ("Хуваагчдыг нь тоолоорой.", "Count its factors.")), (n({6: 16, 5: 12, 8: 36}[k]), "condition-missed", ("Хуваагчдыг нь тоолоорой.", "Count its factors."))],
             (f"{W(v, 'gen')} хуваагчид: {L(divisors(v))}. Үүнээс бага ямар ч тоо яг ${k}$ хуваагчгүй.", f"The factors of ${v}$ are {L(divisors(v))}. No smaller number has exactly ${k}$."),
             ("Жижиг тоонуудын хуваагчийн тоог хүснэгтэд бичиж яваарай." if k != 5 else "Хуваагчийн тоо сондгой байх тоо ямар байдаг вэ?", "Make a list of small numbers and how many factors each has." if k != 5 else "What kind of number has an odd number of factors?"), [f"Eq(divisor_count({v}), {k})"] + [f"Ne(divisor_count({x}), {k})" for x in range(1, v)])


@X.kind("multi-step", 4, [(4, 6, 10, 5), (6, 8, 12, 4), (10, 12, 15, 8)])
def _(a, b, c, t):
    m = lcm(lcm(a, b), c)
    v = t * 60 // m
    return P(f"Гурван гэрэл ${a}$, ${b}$, ${c}$ секунд тутамд анивчина. Одоо зэрэг анивчив. Дараагийн ${t}$ минутад дахин хэдэн удаа зэрэг анивчих вэ?", f"Three lights flash every ${a}$, ${b}$ and ${c}$ seconds. They have just flashed together. How many more times will they flash together in the next ${t}$ minutes?", n(v),
             [(n(v + 1), "one-step-off", ("Одоо анивчсаныг тооцохгүй.", "The flash now does not count.")), (n(m), "stopped-early", ("Энэ нь хоёр удаагийн хоорондох хугацаа, секундээр.", "That is the time between two of them, in seconds.")), (n(v - 1), "one-step-off"), (n(v * 2), "arith")],
             (f"Гурван тооны ХБЕХ нь ${m}$ секунд. ${t}$ минут бол ${60*t}$ секунд: ${60*t} {D_} {m} = {v}$.", f"The LCM of the three numbers is ${m}$ seconds. ${t}$ minutes is ${60*t}$ seconds: ${60*t} {D_} {m} = {v}$."),
             ("Хэдэн секунд тутамд гурвуулаа зэрэг анивчих вэ?", "How often do all three flash together?"), [f"Eq(ilcm({a}, {b}, {c}), {m})", f"Eq({t}*60/{m}, {v})"])


@X.kind("reverse", 5, [(6, 60, (12, 30)), (4, 48, (12, 16)), (5, 60, (15, 20))])
def _(g, m, v):
    al = [(x, y) for x in divisors(m) for y in divisors(m) if x < y and gcd(x, y) == g and lcm(x, y) == m and x != g]
    assert al == [v]
    q = m // g
    p, r = v[0] // g, v[1] // g
    return P(f"Хоёр тооны ХИЕХ нь ${g}$, ХБЕХ нь ${m}$. Аль нь ч {W(g, 'com')} тэнцүү биш. Хоёр тоог олоорой.", f"Two numbers have GCF ${g}$ and LCM ${m}$. Neither of them is ${g}$. Find the two numbers.", L(v),
             [(L((g, m)), "condition-missed", (f"Нэг нь {W(g, 'com')} тэнцүү байж болохгүй.", f"Neither number may be ${g}$.")), (L((p, r)), "stopped-early", (f"Хоёуланг нь {W(g, 'ins')} үржүүлэх үлджээ.", f"Both still have to be multiplied by ${g}$.")), (L((v[0], m)), "condition-missed", ("ХИЕХ нь тохирохгүй.", "The GCF does not fit.")), (L((2 * g, q)), "condition-missed")],
             (f"Тоонуудыг ${g}a$ ба ${g}b$ гэвэл $ab = {m} {D_} {g} = {q}$, $a$ ба $b$ хоёр $1$-ээс өөр ерөнхий хуваагчгүй. ${q} = {p} {X_} {r}$ тул тоонууд нь ${v[0]}$ ба ${v[1]}$.", f"Call the numbers ${g}a$ and ${g}b$. Then $ab = {m} {D_} {g} = {q}$, and $a$ and $b$ share no factor except $1$. ${q} = {p} {X_} {r}$, so the numbers are ${v[0]}$ and ${v[1]}$."),
             (f"Хоёр тоо хоёулаа {W(g, 'gen')} хуваагдагч.", f"Both numbers are multiples of ${g}$."), [f"Eq(gcd({v[0]}, {v[1]}), {g})", f"Eq(ilcm({v[0]}, {v[1]}), {m})"])


@X.kind("multi-step", 5, [(2, 3, 5), (3, 4, 5), (4, 6, 9)])
def _(a, b, c):
    m = lcm(lcm(a, b), c)
    v = m - 1
    return P(f"Тоог {W(a, 'dat')} хуваахад ${a-1}$, {W(b, 'dat')} хуваахад ${b-1}$, {W(c, 'dat')} хуваахад ${c-1}$ үлдэнэ. Ийм хамгийн бага тоог олоорой.", f"Dividing a number by ${a}$ leaves ${a-1}$, dividing it by ${b}$ leaves ${b-1}$ and dividing it by ${c}$ leaves ${c-1}$. Find the smallest such number.", n(v),
             [(n(m + 1), "remainder", (f"Энэ тоог хуваахад $1$ үлдэнэ.", "This one leaves $1$ each time.")), (n(m), "remainder"), (n(a * b * c - 1) if a * b * c != m else n(2 * m - 1), "not-least", ("Үлдэгдлүүд таарна, гэхдээ үүнээс бага тоо бий.", "The remainders fit, but there is a smaller number.")), (n(v - c), "condition-missed")],
             (f"Тоон дээр $1$ нэмбэл ${a}$, ${b}$, ${c}$ гуравт бүгдэд нь хуваагдана. ХБЕХ нь ${m}$, иймд ${m} - 1 = {v}$.", f"Add $1$ and the number is a multiple of ${a}$, ${b}$ and ${c}$. Their LCM is ${m}$, so ${m} - 1 = {v}$."),
             ("Тоон дээр $1$ нэмбэл юу болох вэ?", "What happens if you add $1$ to the number?"), [f"Eq({v} % {a}, {a-1})", f"Eq({v} % {b}, {b-1})", f"Eq({v} % {c}, {c-1})", f"Eq(ilcm({a}, {b}, {c}), {m})"])


PARTS = [A, B, C, D, E, M, G, H, X]
