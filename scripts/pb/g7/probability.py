# -*- coding: utf-8 -*-
"""Grade 7 · Probability.

Skill: give a probability as a number from 0 to 1, count every outcome of a
one-step or two-step experiment, and use probability to predict.
What goes wrong: part over the other part instead of part over the whole,
outcomes that are not equally likely counted as equal, stages added instead of
multiplied, the bag not updated after a draw, a prediction taken as a promise.
Can do it: lists or draws the sample space of a two-step experiment, finds the
probability of an event and predicts how often it will happen.
"""
from itertools import permutations, product
from math import cos, pi, sin

from bank_kit import WHY, P, Part, W, big, plane, rat, table
from sympy import Rational as Q

UNIT, PREFIX = "probability", "g7-pb"
TITLE = ("Магадлал", "Probability")
BLURB = ("Энгийн магадлал, гүйцээлт, боломжит үр дүнгийн орон, модны схем, нийлмэл үзэгдэл, туршилтын магадлал ба урьдчилсан таамаглал.",
         "Simple probability, complements, sample spaces, tree diagrams, compound events, experimental probability and prediction.")
MASTERY = {
    "skill": ("Туршилтын бүх үр дүнг тоолж, үзэгдлийн магадлалыг $0$-ээс $1$ хүртэлх тоогоор илэрхийлж, түүгээр цаашдын үр дүнг таамаглана.",
              "Count all the outcomes of an experiment, give the probability of an event as a number from $0$ to $1$, and use it to predict."),
    "mistakes": [
        ("Таатай үр дүнг нийт үр дүнд биш, үлдсэн хэсэгт нь хуваах.", "Dividing the favourable outcomes by the other outcomes instead of by all of them."),
        ("Адил боломжтой биш үр дүнг адил боломжтой гэж үзэх.", "Treating outcomes that are not equally likely as if they were."),
        ("Хоёр шатны магадлалыг үржүүлэхийн оронд нэмэх.", "Adding the probabilities of two stages instead of multiplying them."),
        ("Буцааж хийхгүй авах үед хоёр дахь бутархайг шинэчлэхгүй орхих.", "Not updating the second fraction when nothing is put back."),
        ("Өмнөх үр дүн дараагийн шидэлтэд нөлөөлнө гэж бодох.", "Thinking that earlier results change the next toss."),
    ],
    "canDo": ("Хоёр шаттай туршилтын бүх үр дүнг хүснэгт эсвэл модны схемээр гаргаж, магадлалыг олоод, үзэгдэл ойролцоогоор хэдэн удаа болохыг таамаглана.",
              "List the outcomes of a two-step experiment in a table or a tree, find a probability and predict about how many times the event will happen."),
}
WHY.update({
    "part-to-part": ("Нийт тоонд биш, үлдсэн хэсэгт нь хуваажээ.", "Divided by the other part instead of by the total."),
    "complement-given": ("Энэ нь эсрэг үзэгдлийн магадлал.", "That is the probability of the opposite event."),
    "one-of-all": ("Таатай үр дүнг нэг гэж тоолжээ. Таатай үр дүн хэд байгааг тоолоорой.", "Only one favourable outcome was counted. Count all of them."),
    "other-event": ("Өөр үзэгдлийн магадлалыг олжээ. Асуултыг дахин уншаарай.", "That is the probability of another event. Read the question again."),
    "miscount": ("Таатай үр дүнг буруу тоолжээ.", "The favourable outcomes were miscounted."),
    "added-stages": ("Дараалсан алхмуудыг нэмжээ. Үржүүлэх хэрэгтэй.", "The stages were added. They have to be multiplied."),
    "one-stage": ("Зөвхөн нэг алхмыг тооцжээ.", "Only one of the stages was used."),
    "order-ignored": ("Дарааллаараа ялгаатай хоёр үр дүнг нэг гэж тоолжээ.", "Two outcomes that differ in order were counted as one."),
    "not-equally-likely": ("Эдгээр үр дүн адил боломжтой биш.", "These outcomes are not equally likely."),
    "not-updated": ("Эхний бөмбөгийг авсны дараа уутанд үлдсэн тоо өөрчлөгдөнө.", "After the first draw the numbers in the bag change."),
    "wrong-operation": ("Буруу үйлдэл хийжээ. Бутархай ямар тооны хэсгийг заасныг хараарай.", "The wrong operation was used. See what the fraction is a part of."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "expect-exact": ("Цөөн туршилтад үр дүн их хэлбэлзэнэ. Тиймээс үндэслэл сул.", "With few trials results swing a lot, so the evidence is weak."),
    "overlap": ("Хоёр нөхцөлийг зэрэг хангах үр дүнг хоёр удаа тоолжээ.", "Outcomes that satisfy both conditions were counted twice."),
    "wrong-reason": ("Энэ шалтгаан буруу.", "This reason is not right."),
})
COL = {"r": ("улаан", "red"), "b": ("цэнхэр", "blue"), "g": ("ногоон", "green"), "w": ("цагаан", "white")}


# --- helpers ---------------------------------------------------------------
def m(v):
    return f"${rat(v)}$"


def ws(*pairs):
    """Wrong values with their tags."""
    return [(m(p[0]), *p[1:]) for p in pairs]


def eq(a, v):
    return f"Eq({a}, {v})"


def lst(xs):
    return ", ".join(f"${x}$" for x in xs)


def spinner(*wheels, height=165):
    """Spinners with equal sectors, side by side; each wheel is a list of short labels."""
    pts, obj = [], []
    for k, labels in enumerate(wheels):
        n, cx = len(labels), 14.5 * k
        ring = n * (12 if n < 5 else 6 if n < 9 else 4)
        pts.append({"id": f"o{k}", "x": cx, "y": 0})
        for i in range(ring):
            t = pi / 2 - 2 * pi * i / ring
            pts.append({"id": f"p{k}-{i}", "x": round(cx + 6 * cos(t), 3), "y": round(6 * sin(t), 3)})
            obj.append({"kind": "segment", "from": f"p{k}-{i}", "to": f"p{k}-{(i + 1) % ring}"})
        step = ring // n
        for i, lab in enumerate(labels):
            a, b = f"p{k}-{i * step}", f"p{k}-{(i + 1) % n * step}"
            obj.append({"kind": "segment", "from": f"o{k}", "to": a})
            obj.append({"kind": "angle", "at": f"o{k}", "from": a, "to": b, "label": str(lab), "radius": 0.01, "color": "var(--fg)"})
    return {"mode": "geo", "geo": {"points": pts, "hidePoints": [p["id"] for p in pts], "height": height, "objects": obj}}


def tree(stages, height=190, dx=5.0, gap=None):
    """A tree diagram: stages = [[(label, branch), ...], ...], the same choices at every node."""
    leaves = 1
    for s in stages:
        leaves *= len(s)
    gap = gap or (1.7 if leaves < 7 else 1.25)
    pts, hide, obj = [], ["t"], []

    def grow(pid, depth, lo, hi):
        y = (lo + hi) / 2
        pts.append({"id": pid, "x": dx * depth, "y": round(-y * gap, 3), **({"label": name[pid]} if pid in name else {})})
        if depth == len(stages):
            return
        w = (hi - lo) / len(stages[depth])
        for i, (lab, br) in enumerate(stages[depth]):
            q = f"{pid}{i}"
            name[q] = lab
            obj.append({"kind": "segment", "from": pid, "to": q, **({"label": br} if br else {})})
            grow(q, depth + 1, lo + i * w, lo + (i + 1) * w)
    name = {}
    grow("t", 0, 0, leaves)
    return {"mode": "geo", "geo": {"points": pts, "hidePoints": hide, "height": height, "objects": obj}}


INK = {"red": "#dc2626", "blue": "#3b82f6", "green": "#16a34a", "white": "#ffffff"}


def bars(mn, en, vals, step, unit):
    """A bar chart in both languages; a bar named after a colour has that colour."""
    ink = [INK.get(x) for x in en]
    return tuple({"mode": "barChart", "barChart": {"categories": [{"label": a, "value": v, **({"color": c} if c else {})} for a, v, c in zip(L, vals, ink)], "step": step, "unit": unit[k]}} for k, L in enumerate((mn, en)))


def roads(a, b):
    """Towns A, B, C with a roads from A to B and b roads from B to C."""
    pts = [{"id": "A", "x": 0, "y": 0}, {"id": "B", "x": 6, "y": 0}, {"id": "C", "x": 12, "y": 0}]
    obj, hide = [], []
    for u, v, n, x in (("A", "B", a, 3), ("B", "C", b, 9)):
        for i in range(n):
            pid = f"{u}{i}"
            pts.append({"id": pid, "x": x, "y": round((i - (n - 1) / 2) * 1.5, 2)})
            hide.append(pid)
            obj += [{"kind": "segment", "from": u, "to": pid}, {"kind": "segment", "from": pid, "to": v}]
    return {"mode": "geo", "geo": {"points": pts, "hidePoints": hide, "height": 120, "objects": obj}}


DICE = list(product(range(1, 7), repeat=2))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Энгийн магадлал", "Simple probability"),
         ("Хариуг хялбарчилсан бутархайгаар бичнэ.", "Write each answer as a fraction in simplest form."),
         ("Адил боломжтой үр дүнгүүдээс магадлал олох.", "Find a probability from equally likely outcomes."),
         ("Таатай үр дүнгийн тоог нийт үр дүнгийн тоонд хуваана.", "Divide the number of favourable outcomes by the number of all outcomes."))


@A.kind("direct", 1, [(3, 5, 4, "b"), (6, 2, 7, "r"), (4, 5, 9, "g")])
def _(r, b, g, c):
    d = {"r": r, "b": b, "g": g}
    k, n = d[c], r + b + g
    return P(f"Уутанд ${r}$ улаан, ${b}$ цэнхэр, ${g}$ ногоон бөмбөг бий. Нэг бөмбөгийг харалгүй авахад {COL[c][0]} байх магадлал хэд вэ?", f"A bag holds ${r}$ red, ${b}$ blue and ${g}$ green balls. One ball is taken without looking. What is the probability that it is {COL[c][1]}?",
             m(Q(k, n)), ws((Q(k, n - k), "part-to-part"), (Q(n - k, n), "complement-given"), (Q(1, 3), "not-equally-likely", ("Гурван өнгөтэй ч өнгө бүрийн бөмбөгийн тоо өөр.", "There are three colours, but not the same number of each.")), (Q(1, n), "one-of-all")),
             (f"Нийт ${r} + {b} + {g} = {n}$ бөмбөг. Магадлал нь ${k} \\div {n} = {rat(Q(k, n))}$.", f"There are ${r} + {b} + {g} = {n}$ balls. The probability is ${k} \\div {n} = {rat(Q(k, n))}$."),
             ("Эхлээд нийт бөмбөгийг тоолоорой.", "Count all the balls first."), [eq(f"{k}/({r}+{b}+{g})", Q(k, n))])


@A.kind("figure", 1, [([1, 3, 2, 3, 4, 3, 2, 1], ("$3$ гэсэн тоон дээр", "on the number $3$"), lambda v: v == 3), ([2, 5, 4, 2, 6, 9], ("тэгш тоон дээр", "on an even number"), lambda v: v % 2 == 0), ([7, 2, 9, 4, 1, 10, 6, 3, 8, 5], ("$7$ гэсэн тооноос их тоон дээр", "on a number greater than $7$"), lambda v: v > 7)])
def _(labs, c, ok):
    n, k = len(labs), sum(map(ok, labs))
    return P(f"Эргэгчийн хэсгүүд тэнцүү. Зүү {c[0]} зогсох магадлал хэд вэ?", f"All sectors of the spinner are equal. What is the probability that the pointer stops {c[1]}?",
             m(Q(k, n)), ws((Q(k, n - k), "part-to-part"), (Q(1, n), "one-of-all"), (Q(n - k, n), "complement-given"), (Q(k + 1, n), "miscount"), (Q(k - 1, n), "miscount")),
             (f"${n}$ тэнцүү хэсгийн ${k}$ нь таатай: ${k} \\div {n} = {rat(Q(k, n))}$.", f"${k}$ of the ${n}$ equal sectors are favourable: ${k} \\div {n} = {rat(Q(k, n))}$."),
             ("Нийт хэсэг ба таатай хэсгийг тус тусад нь тоолоорой.", "Count all the sectors, then the favourable ones."), [eq(f"({'+'.join(str(int(ok(v))) for v in labs)})/{n}", Q(k, n))], fig=spinner(labs))


@A.kind("recall", 2, [(("$6$-гийн хуваагч", "a divisor of $6$"), (1, 2, 3, 6)), (("анхны тоо", "a prime number"), (2, 3, 5)), (("$3$-т хуваагддаг тоо", "a multiple of $3$"), (3, 6))])
def _(c, good):
    k = len(good)
    tests = {4: "6 % v == 0", 3: "v in (2, 3, 5)", 2: "v % 3 == 0"}
    assert tuple(v for v in range(1, 7) if eval(tests[k])) == good
    return P(f"Шоог нэг удаа шидэв. Буусан тоо {c[0]} байх магадлал хэд вэ?", f"A die is rolled once. What is the probability that the number is {c[1]}?",
             m(Q(k, 6)), ws((Q(1, 6), "one-of-all"), (Q(k, 6 - k), "part-to-part"), (Q(6 - k, 6), "complement-given"), (Q(k - 1, 6), "miscount"), (Q(k + 1, 6), "miscount")),
             (f"Таатай тоонууд: {lst(good)}. ${k} \\div 6 = {rat(Q(k, 6))}$.", f"The favourable numbers are {lst(good)}. ${k} \\div 6 = {rat(Q(k, 6))}$."),
             ("$1$-ээс $6$ хүртэл бичээд таатайг нь дугуйлаарай.", "Write $1$ to $6$ and circle the favourable ones."), [eq(f"{'+'.join(['1'] * k)}", k), eq(f"{k}/6", Q(k, 6))])


@A.kind("figure", 2, [((12, 9, 6, 3), 1), ((8, 14, 10, 8), 0), ((15, 6, 9, 20), 3)])
def _(v, i):
    mn, en = ["Автобус", "Явган", "Машин", "Дугуй"], ["Bus", "Walking", "Car", "Bicycle"]
    how = [("автобусаар ирдэг", "comes by bus"), ("явган ирдэг", "walks"), ("машинаар ирдэг", "comes by car"), ("дугуйгаар ирдэг", "comes by bicycle")][i]
    n, k = sum(v), v[i]
    T = [table([h, c], [[a, f"${x}$"] for a, x in zip(L, v)]) for h, c, L in (("Хичээлдээ ирэх арга", "Сурагчийн тоо", mn), ("Way to school", "Pupils", en))]
    return P(f"Хүснэгтэд орсон сурагчдаас нэгийг санамсаргүй сонгов. Сонгогдсон сурагч {how[0]} байх магадлал хэд вэ?{T[0]}", f"One pupil from the table is chosen at random. What is the probability that this pupil {how[1]}?{T[1]}",
             m(Q(k, n)), ws((Q(1, 4), "not-equally-likely", ("Дөрвөн арга бий ч сурагчийн тоо нь өөр өөр.", "There are four ways, but not equal numbers of pupils.")), (Q(k, n - k), "part-to-part"), (Q(n - k, n), "complement-given"), (Q(k, 100), "arith", ("Нийт сурагчийн тоонд хуваана.", "Divide by the number of pupils."))),
             (f"Нийт ${' + '.join(map(str, v))} = {n}$ сурагч. ${k} \\div {n} = {rat(Q(k, n))}$.", f"There are ${' + '.join(map(str, v))} = {n}$ pupils. ${k} \\div {n} = {rat(Q(k, n))}$."),
             ("Нийт сурагчийн тоо хүснэгтэд бичээгүй байна.", "The total is not written in the table."), [eq(f"{k}/({'+'.join(map(str, v))})", Q(k, n))])


@A.kind("reverse", 2, [(24, 3, 8, 0), (32, 5, 8, 1), (15, 2, 5, 2)])
def _(n, a, b, mode):
    r = n * a // b
    f = f"\\frac{{{a}}}{{{b}}}"
    if mode == 2:
        st = (f"Уутанд ${r}$ улаан бөмбөг бий. Улаан бөмбөг гарах магадлал ${f}$ бол уутанд нийт хэдэн бөмбөг байна вэ?", f"A bag holds ${r}$ red balls. The probability of taking a red ball is ${f}$. How many balls are in the bag altogether?")
        ans, bad = n, ws((n - r, "part-to-part", ("Энэ нь улаанаас бусад бөмбөг.", "Those are the balls that are not red.")), (r * b, "wrong-operation"), (Q(r * a, b), "wrong-operation"), (n + r, "arith"))
        why = f"$\\frac{{{r}}}{{n}} = {f}$, $n = {r} \\cdot {b} \\div {a} = {n}$."
    else:
        st = (f"Уутанд ${n}$ бөмбөг бий. Улаан бөмбөг гарах магадлал ${f}$. " + ("Улаан биш хэдэн бөмбөг байна вэ?" if mode else "Хэдэн улаан бөмбөг байна вэ?"), f"A bag holds ${n}$ balls. The probability of taking a red ball is ${f}$. " + ("How many balls are not red?" if mode else "How many red balls are there?"))
        ans = n - r if mode else r
        bad = ws((n - ans, "complement-given", ("Энэ нь улаан бөмбөгийн тоо. Улаан биш бөмбөгийг асуусан.", "That is the number of red balls. The question asks for the balls that are not red.") if mode else ("Энэ нь бусад бөмбөгийн тоо.", "That is the number of the other balls.")), (n // b, "one-of-all", (f"Бөмбөгийг ${b}$ тэнцүү хэсэгт хуваахад гарах нэг хэсэг.", f"That is one of ${b}$ equal parts of the balls.")), (a, "arith", ("Хүртвэр нь бөмбөгийн тоо биш.", "The numerator is not the number of balls.")), (n - b, "wrong-operation"))
        why = f"${n} \\cdot {f} = {r}$" + (f", ${n} - {r} = {n - r}$." if mode else ".")
    return P(*st, m(ans), bad, (why,) * 2, ("Улаан бөмбөгийн тоог нийт тоонд хуваахад өгсөн бутархай гарна.", "Red balls divided by all balls gives the fraction."), [eq(f"{r}/{n}", Q(a, b)), eq(f"{n}-{r}" if mode == 1 else (n if mode == 2 else r), ans)])


@A.kind("figure", 2, [("cards", 3, (0.3, 0.5, 0.7, 0.8)), ("coin", 5, (0.2, 0.4, 0.5, 1)), ("sure", 10, (0, 0.1, 0.9, 1))])
def _(ev, k, xs):
    t = {"cards": ("$1$-ээс $10$ хүртэл дугаарласан $10$ картаас нэгийг авахад $7$-гоос их тоо гарах", "taking a number greater than $7$ from $10$ cards numbered $1$ to $10$"),
         "coin": ("Зоос шидэхэд сүлдтэй тал буух", "getting heads when a coin is tossed"),
         "sure": ("Зөвхөн $10$ улаан бөмбөгтэй уутнаас улаан бөмбөг гарах", "taking a red ball from a bag that holds $10$ red balls only")}[ev]
    v = Q(k, 10)
    i = [Q(str(x)) for x in xs].index(v)
    L = "ABCD"
    return P(f"{t[0]} магадлалыг тоон шулуун дээрх аль цэг илэрхийлэх вэ?", f"Which point on the number line shows the probability of {t[1]}?", f"${L[i]}$",
             [(f"${c}$", "other-event", ("Энэ цэгийн утга тухайн магадлалтай тэнцүү биш.", "The value of this point is not this probability.")) for c in L if c != L[i]],
             (f"Магадлал нь ${k} \\div 10 = {rat(v)}$. Энэ нь ${L[i]}$ цэг.", f"The probability is ${k} \\div 10 = {rat(v)}$. That is point ${L[i]}$.") if ev != "coin" else (f"Магадлал нь $\\frac{{1}}{{2}} = 0.5$. Энэ нь ${L[i]}$ цэг.", f"The probability is $\\frac{{1}}{{2}} = 0.5$. That is point ${L[i]}$."),
             ("Эхлээд магадлалыг аравтын бутархайгаар олоорой.", "First find the probability as a decimal."), [eq(f"{k}/10", Q(str(xs[i])))],
             fig={"mode": "numberLine", "numberLine": {"min": 0, "max": 1, "points": [{"value": x, "label": c} for x, c in zip(xs, L)]}})


@A.kind("compare", 2, [((4, 10), (3, 6)), ((5, 8), (6, 10)), ((9, 12), (12, 15))])
def _(a, b):
    p, q = Q(*a), Q(*b)
    w, l, hi, lo = ("A", "B", p, q) if p > q else ("B", "A", q, p)
    return P(f"$A$ уутны ${a[1]}$ бөмбөгийн ${a[0]}$ нь, $B$ уутны ${b[1]}$ бөмбөгийн ${b[0]}$ нь улаан. Аль уутнаас улаан бөмбөг гарах магадлал их вэ? Магадлалыг нь бичээрэй.", f"In bag $A$ ${a[0]}$ of the ${a[1]}$ balls are red, and in bag $B$ ${b[0]}$ of the ${b[1]}$. Which bag gives the greater probability of a red ball? Write that probability.",
             f"${w}$, {m(hi)}", [(f"${l}$, {m(lo)}", "part-to-part", ("Хоёр бутархайг жишээрэй. Энэ нь бага байна.", "Compare the two fractions. This one is smaller.")), (f"${l}$, {m(hi)}", "other-event", ("Энэ магадлал нөгөө уутных.", "This probability belongs to the other bag.")), (f"${w}$, {m(lo)}", "other-event", ("Энэ магадлал нөгөө уутных.", "This probability belongs to the other bag."))],
             (f"$A$: ${a[0]} \\div {a[1]} = {float(p):g}$. $B$: ${b[0]} \\div {b[1]} = {float(q):g}$. ${w}$ уут илүү.", f"$A$: ${a[0]} \\div {a[1]} = {float(p):g}$. $B$: ${b[0]} \\div {b[1]} = {float(q):g}$. Bag ${w}$ is better."),
             ("Улаан бөмбөгийн тоог биш, магадлалыг жишнэ.", "Compare the probabilities, not the numbers of red balls."), [f"Rational({a[0]},{a[1]}) {'>' if p > q else '<'} Rational({b[0]},{b[1]})"])


@A.kind("explain", 2, [(("0.7", "\\frac{5}{4}", "0", "85\\%"), 1, Q(5, 4)), (("130\\%", "1", "\\frac{2}{9}", "0.05"), 0, Q(13, 10)), (("\\frac{7}{8}", "4\\%", "0.5", "-0.2"), 3, Q(-1, 5))])
def _(xs, i, v):
    r = ("$1$-ээс их", "it is greater than $1$") if v > 1 else ("$0$-ээс бага", "it is less than $0$")
    w = [x for j, x in enumerate(xs) if j != i]
    return P(f"{', '.join(f'${x}$' for x in xs)} тоонуудын нэг нь магадлал байж чадахгүй. Тэр тоог олж, шалтгааныг бичээрэй.", f"One of the numbers {', '.join(f'${x}$' for x in xs)} cannot be a probability. Find it and give the reason.",
             (f"${xs[i]}$, {r[0]}", f"${xs[i]}$, {r[1]}"), [((f"${x}$, хэт {'их' if j == 0 else 'бага'}", f"${x}$, it is too {'large' if j == 0 else 'small'}"), "wrong-reason", ("Энэ тоо $0$-ээс $1$ хүртэлх завсарт багтана.", "This number is between $0$ and $1$.")) for j, x in enumerate(w)],
             (f"Магадлал $0$-ээс $1$ хүртэлх тоо. ${xs[i]}$ энэ завсарт багтахгүй.", f"A probability is a number from $0$ to $1$. ${xs[i]}$ is outside."),
             ("Боломжгүй ба гарцаагүй үзэгдлийн магадлал хэд вэ?", "What are the probabilities of an impossible and a certain event?"), [f"{v} > 1" if v > 1 else f"{v} < 0"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Гүйцээлт ба нийцгүй үзэгдэл", "Complements and events that cannot happen together"),
         ("Үзэгдлийн гүйцээлтийг эсрэг үзэгдэл ч гэнэ. Үзэгдэл ба түүний гүйцээлтийн магадлалын нийлбэр $1$.", "The complement of an event is also called the opposite event. An event and its complement have probabilities that add up to $1$."),
         ("Гүйцээлтийн магадлал олох, нийцгүй үзэгдлийн магадлалыг нэмэх.", "Find the probability of a complement and add the probabilities of events that cannot happen together."),
         ("Болохгүй байх магадлалыг олохдоо $1$-ээс хасна.", "To find the probability that something does not happen, subtract from $1$."))


@B.kind("direct", 1, [("35\\%", Q(35, 100), "65\\%", 0), ("\\frac{2}{9}", Q(2, 9), "\\frac{7}{9}", 1), ("0.08", Q(8, 100), "0.92", 2)])
def _(t, p, a, i):
    st = [("Маргааш цас орох магадлал $%s$. Цас орохгүй байх магадлал хэд вэ?", "The probability of snow tomorrow is $%s$. What is the probability of no snow?"),
          ("Дасгалжигч багийн гишүүдээс нэгийг сугалаагаар сонгоно. Номин сонгогдох магадлал $%s$. Номин сонгогдохгүй байх магадлал хэд вэ?", "A coach picks one team member by lot. The probability that Nomin is picked is $%s$. What is the probability that Nomin is not picked?"),
          ("Гэрлийн чийдэн гэмтэлтэй байх магадлал $%s$. Чийдэн гэмтэлгүй байх магадлал хэд вэ?", "The probability that a light bulb is faulty is $%s$. What is the probability that it works?")][i]
    bad = [["35\\%", "50\\%", "75\\%"], ["\\frac{2}{9}", "\\frac{2}{7}", "\\frac{1}{2}"], ["0.08", "0.2", "0.5"]][i]
    tags = [("complement-given",), ("arith",) if i != 1 else ("part-to-part",), ("not-equally-likely", ("Болох ба болохгүй байх нь адил боломжтой биш.", "Happening and not happening are not equally likely."))]
    if i == 0:
        tags[1], tags[2] = tags[2], ("arith",)
    return P(st[0] % t, st[1] % t, f"${a}$", [(f"${b}$", *tg) for b, tg in zip(bad, tags)],
             (f"$1 - {t} = {a}$." if i else "$100\\% - 35\\% = 65\\%$.",) * 2, ("Хоёр магадлалын нийлбэр хэдтэй тэнцэх вэ?", "What do the two probabilities add up to?"), [eq(f"1 - {p}", {0: Q(65, 100), 1: Q(7, 9), 2: Q(92, 100)}[i])])


@B.kind("stripped-drill", 1, [(0,), (1,), (2,)])
def _(i):
    st = [("Шоо шидэв. «$4$-өөс их тоо буух» үзэгдлийн гүйцээлтэд ямар тоонууд орох вэ?", "A die is rolled. Which numbers belong to the complement of “a number greater than $4$”?"),
          ("$1$-ээс $8$ хүртэл дугаарласан картаас нэгийг авна. «Тэгш тоо гарах» үзэгдлийн гүйцээлтэд ямар тоонууд орох вэ?", "One card is taken from cards numbered $1$ to $8$. Which numbers belong to the complement of “an even number”?"),
          ("$1$-ээс $9$ хүртэл дугаарласан картаас нэгийг авна. «$3$-т хуваагддаг тоо гарах» үзэгдлийн гүйцээлтэд ямар тоонууд орох вэ?", "One card is taken from cards numbered $1$ to $9$. Which numbers belong to the complement of “a multiple of $3$”?")][i]
    n, ok = [(6, lambda v: v > 4), (8, lambda v: v % 2 == 0), (9, lambda v: v % 3 == 0)][i]
    yes, no = [v for v in range(1, n + 1) if ok(v)], [v for v in range(1, n + 1) if not ok(v)]
    j = lambda xs: "$" + ",\\ ".join(map(str, xs)) + "$"
    edge = ("Гүйцээлтэд үлдсэн бүх тоо орох ёстой.", "The complement holds every number that is left.")
    return P(*st, j(no), [(j(yes), "complement-given", ("Эдгээр нь үзэгдэлд өөрт нь орох тоонууд.", "These numbers belong to the event itself.")), (j(no[:-1]), "miscount", edge), (j(no[1:]), "miscount", edge)],
             (f"Үзэгдэлд {j(yes)} орно. Үлдсэн бүх тоо гүйцээлтэд орно.", f"The event holds {j(yes)}. All the other numbers make the complement."),
             ("Эхлээд үзэгдэлд орох тоонуудыг бичээрэй.", "First write the numbers in the event."), [eq(f"{len(yes)} + {len(no)}", n), eq("+".join(map(str, no)), f"{n}*{n + 1}/2 - ({'+'.join(map(str, yes))})")])


@B.kind("figure", 2, [((25, 40, None, 15), 100), ((30, None, 10, 45), 100), ((None, 20, 35, 5), 100)])
def _(v, _s):
    x = 100 - sum(k for k in v if k)
    i = v.index(None)
    c = [COL[k] for k in "rbgw"]
    d = lambda k: f"{k / 100:g}"
    T = [table([h, *[t[k] for t in c]], [[g, *["?" if a is None else f"${d(a)}$" for a in v]]]) for k, (h, g) in enumerate((("Өнгө", "Магадлал"), ("Colour", "Probability")))]
    s = sum(k for k in v if k)
    return P(f"Эргэгчийн зүү дөрвөн өнгөний нэг дээр зогсоно. Зүү {c[i][0]} дээр зогсох магадлалыг олоорой.{T[0]}", f"A spinner always stops on one of four colours. Find the probability of {c[i][1]}.{T[1]}",
             f"${d(x)}$", [(f"${d(s)}$", "complement-given"), ("$0.25$", "not-equally-likely"), (f"${d(x + 10)}$", "arith"), (f"${d(x + 5)}$", "arith")],
             (f"$1 - ({' + '.join(d(k) for k in v if k)}) = 1 - {d(s)} = {d(x)}$.",) * 2, ("Бүх өнгөний магадлалын нийлбэр хэд вэ?", "What do all the probabilities add up to?"), [eq(f"({'+'.join(str(k) for k in v if k)} + {x})/100", 1)])


@B.kind("multi-step", 2, [(15, 4, 5), (20, 6, 7), (12, 5, 4)])
def _(n, a, b):
    xs, ys = list(range(a, n + 1, a)), list(range(b, n + 1, b))
    assert not set(xs) & set(ys)
    k = len(xs) + len(ys)
    return P(f"$1$-ээс ${n}$ хүртэл дугаарласан ${n}$ картаас нэгийг авна. {W(a, 'dat')} эсвэл {W(b, 'dat')} хуваагддаг тоо гарах магадлал хэд вэ?", f"One card is taken from ${n}$ cards numbered $1$ to ${n}$. What is the probability of a multiple of ${a}$ or of ${b}$?",
             m(Q(k, n)), ws((Q(len(xs) * len(ys), n * n), "wrong-operation", ("Энд нэг л карт авч байна. Үржүүлэх биш, нэмэх хэрэгтэй.", "Only one card is taken here. Add, do not multiply.")), (Q(len(xs), n), "one-stage", (f"Зөвхөн {W(a, 'dat')} хуваагддаг тоог тоолжээ.", f"Only the multiples of ${a}$ were counted.")), (Q(len(ys), n), "one-stage", (f"Зөвхөн {W(b, 'dat')} хуваагддаг тоог тоолжээ.", f"Only the multiples of ${b}$ were counted.")), (Q(2, n), "one-of-all")),
             (f"Таатай тоонууд: {lst(xs)} ба {lst(ys)}. Давхцсан тоо алга: $({len(xs)} + {len(ys)}) \\div {n} = {rat(Q(k, n))}$.", f"The multiples are {lst(xs)} and {lst(ys)}. None is in both lists: $({len(xs)} + {len(ys)}) \\div {n} = {rat(Q(k, n))}$."),
             ("Тоо тус бүрд хуваагддаг тоонуудыг бичээрэй.", "List the multiples of each number."), [eq(f"(floor({n}/{a}) + floor({n}/{b}))/{n}", Q(k, n)), f"{a}*{b} > {n}"])


@B.kind("figure", 2, [((8, 5, 4, 3), "rb"), ((6, 9, 12, 8), "gw"), ((7, 4, 9, 5), "bg")])
def _(v, pair):
    ks = "rbgw"
    n = sum(v)
    bad = sum(v[ks.index(c)] for c in pair)
    k = n - bad
    c = [COL[x] for x in pair]
    one = v[ks.index(pair[0])]
    return P(f"Уутан дахь бөмбөгийг диаграммд үзүүлэв. Нэг бөмбөг авахад {c[0][0]} ч биш, {c[1][0]} ч биш байх магадлал хэд вэ?", f"The chart shows the balls in a bag. One ball is taken. What is the probability that it is neither {c[0][1]} nor {c[1][1]}?",
             m(Q(k, n)), ws((Q(bad, n), "complement-given"), (Q(n - one, n), "one-stage", ("Зөвхөн нэг өнгийг хасжээ.", "Only one of the colours was left out.")), (Q(k, bad), "part-to-part"), (Q(1, 2), "not-equally-likely")),
             (f"Нийт ${n}$ бөмбөг. Таатай нь ${n} - {bad} = {k}$. Магадлал нь ${k} \\div {n} = {rat(Q(k, n))}$.", f"There are ${n}$ balls and ${n} - {bad} = {k}$ are favourable. The probability is ${k} \\div {n} = {rat(Q(k, n))}$."),
             ("Хоёр өнгийг хасаад хэд үлдэх вэ?", "How many balls are left when you take out both colours?"), [eq(f"1 - {bad}/({'+'.join(map(str, v))})", Q(k, n))], fig=bars([COL[x][0] for x in ks], [COL[x][1] for x in ks], v, 3, ("бөмбөг", "balls")))


@B.kind("reverse", 3, [(3,), (4,), (9,)])
def _(k):
    p = Q(k, k + 1)
    return P(f"Тоглоомд тэнцээ гардаггүй. Ялах магадлал ялагдах магадлалаас ${k}$ дахин их. Ялах магадлал хэд вэ?", f"A game cannot end in a draw. The probability of winning is ${k}$ times the probability of losing. What is the probability of winning?",
             m(p), ws((Q(1, k + 1), "complement-given"), (Q(1, k), "part-to-part", ("Энэ нь хоёр магадлалын харьцаа.", "That is the ratio of the two probabilities.")), (Q(k - 1, k), "arith"), (Q(1, 2), "not-equally-likely")),
             (f"Ялагдах магадлал $x$ бол $x + {k}x = 1$, $x = {rat(Q(1, k + 1))}$. Ялах магадлал ${k}x = {rat(p)}$.", f"If the probability of losing is $x$, then $x + {k}x = 1$ and $x = {rat(Q(1, k + 1))}$. Winning has probability ${k}x = {rat(p)}$."),
             ("Ялагдах магадлалыг $x$ гэж тэмдэглээрэй.", "Call the probability of losing $x$."), [eq(f"{p}", f"{k}*(1 - {p})")])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: үр дүнг зөвхөн тоолох", "Drill: only count the outcomes"),
         ("Магадлал олох шаардлагагүй. Зөвхөн үр дүнг тоолно эсвэл бичнэ.", "Do not find a probability. Only count or list outcomes."),
         ("Боломжит үр дүнгийн тоог жагсаалт, схем, тооллын зарчмаар олох.", "Find the number of outcomes with a list, a diagram or the counting principle."),
         ("Дараалсан алхам бүрийн сонголтын тоог үржүүлнэ.", "Multiply the number of choices at each step."))


@C.kind("stripped-drill", 1, [(1, 1), (2, 1), (1, 2)])
def _(c, d):
    n = 2 ** c * 6 ** d
    mn = f"{'Нэг зоос' if c == 1 else 'Хоёр зоос'}, {'нэг шоо' if d == 1 else 'хоёр шоо'}"
    en = f"{'one coin' if c == 1 else 'two coins'} and {'one die' if d == 1 else 'two dice'}"
    steps = " \\cdot ".join(["2"] * c + ["6"] * d)
    return P(f"{mn} хамт шидэв. Нийт хэдэн боломжит үр дүн гарах вэ?", f"You throw {en} together. How many outcomes are possible?",
             f"${n}$", [(f"${2 * c + 6 * d}$", "added-stages"), (f"${n // 2}$", "one-stage"), (f"${n // 6}$", "one-stage"), (f"${n + 6}$", "arith")],
             (f"${steps} = {n}$.",) * 2, ("Зоос хоёр, шоо зургаан үр дүнтэй.", "A coin has two outcomes and a die has six."), [eq(steps.replace(" \\cdot ", "*"), n)])


@C.kind("stripped-drill", 1, [(4,), (11,), (10,)])
def _(s):
    good = [t for t in DICE if sum(t) == s]
    j = lambda xs: "$" + ",\\ ".join(f"({a}, {b})" for a, b in xs) + "$"
    un = [t for t in good if t[0] <= t[1]]
    return P(f"Улаан, цэнхэр хоёр шоо шидэв. Үр дүнг (улаан, цэнхэр) гэсэн хосоор бичнэ. Нийлбэр нь ${s}$ байх бүх хосыг бичээрэй.", f"A red die and a blue die are rolled. Write each outcome as a pair (red, blue). List every pair with sum ${s}$.",
             j(good), [(j(un), "order-ignored"), (j([t for t in good if t[0] != t[1]] if len(good) > 2 else [(5, 6)]), "miscount", ("Нэг хос дутуу байна.", "A pair is missing.")), (j(good[:1]), "miscount", ("Хосууд дутуу байна.", "Some pairs are missing.")), (j(good + [(s - 7 if s > 7 else 0, 7 if s > 7 else 4)]), "miscount", ("Шоон дээр байхгүй тоо орсон байна.", "This uses a number that is not on a die.")), ("$(5, 6),\\ (6, 6)$", "arith", ("Хос бүрийн нийлбэрийг шалгаарай.", "Check the sum of each pair."))],
             (f"Улаан шооны тоог дараалан шалгавал {j(good)} гарна.", f"Try each number on the red die in turn: {j(good)}."),
             ("Улаан, цэнхэр шооны тоог соливол өөр үр дүн болно.", "Swapping the red and blue numbers gives a different outcome."), [eq("+".join(str(a + b) for a, b in good), f"{len(good)}*{s}"), eq(len(good), f"6 - Abs(7 - {s})")])


@C.kind("figure", 1, [(3, 2), (2, 4), (4, 3)])
def _(a, b):
    return P("Зурагт $A$, $B$, $C$ хотыг холбосон замууд байна. $A$ хотоос $B$ хотоор дайран $C$ хотод хэдэн янзаар хүрэх вэ?", "The picture shows the roads between towns $A$, $B$ and $C$. In how many ways can you travel from $A$ through $B$ to $C$?",
             f"${a * b}$", [(f"${a + b}$", "added-stages"), (f"${max(a, b)}$", "one-stage"), (f"${a * b * 2}$", "arith", ("Буцах замыг тоолох хэрэггүй.", "Do not count the way back.")), (f"${a * b - 1}$", "miscount")],
             (f"$A$-аас $B$ хүртэл ${a}$, $B$-ээс $C$ хүртэл ${b}$ зам бий: ${a} \\cdot {b} = {a * b}$.", f"There are ${a}$ roads from $A$ to $B$ and ${b}$ from $B$ to $C$: ${a} \\cdot {b} = {a * b}$."),
             ("Эхний зам бүрийн дараа хэдэн сонголт байна вэ?", "How many choices follow each first road?"), [eq(f"{a}*{b}", a * b)], fig=roads(a, b))


@C.kind("figure", 2, [((3, 2), 4), ((2, 3), 5), ((2, 2), 6)])
def _(s, k):
    n = s[0] * s[1]
    return P(f"Модны схем хоёр алхмын бүх үр дүнг үзүүлж байна. ${k}$ сонголттой гурав дахь алхам нэмбэл нийт хэдэн үр дүн гарах вэ?", f"The tree shows every outcome of two steps. A third step with ${k}$ choices is added. How many outcomes will there be?",
             f"${n * k}$", [(f"${n + k}$", "added-stages"), (f"${n}$", "one-stage"), (f"${sum(s) + k}$", "added-stages"), (f"${s[1] * k}$", "one-stage")],
             (f"Одоо ${s[0]} \\cdot {s[1]} = {n}$ төгсгөл бий. Төгсгөл бүр ${k}$ салаална: ${n} \\cdot {k} = {n * k}$.", f"There are ${s[0]} \\cdot {s[1]} = {n}$ ends now. Each splits into ${k}$: ${n} \\cdot {k} = {n * k}$."),
             ("Схемийн баруун талын төгсгөлүүдийг тоолоорой.", "Count the ends on the right of the tree."), [eq(f"{s[0]}*{s[1]}*{k}", n * k)],
             fig=tree([[("ABCD"[i], "") for i in range(s[0])], [("KLMN"[i], "") for i in range(s[1])]]))


@C.kind("reverse", 2, [(3, 2, 30), (4, 3, 24), (5, 4, 60)])
def _(a, b, n):
    x = n // (a * b)
    return P(f"Гуанзны нэг багц хоолонд нэг шөл, нэг хоёрдугаар хоол, нэг ундаа орно. ${a}$ хоёрдугаар хоол, ${b}$ ундаа сонгож болно. Багцыг ${n}$ янзаар бүрдүүлж болох бол хэдэн төрлийн шөлтэй вэ?", f"A set lunch has one soup, one main dish and one drink. There are ${a}$ main dishes and ${b}$ drinks. The set can be made in ${n}$ ways. How many soups are there?",
             f"${x}$", [(f"${n - a - b}$", "added-stages", ("Нэмж хасах биш, хуваах хэрэгтэй.", "Divide here, do not subtract.")), (f"${n // a}$", "one-stage"), (f"${n // b}$", "one-stage"), (f"${a * b}$", "one-stage", ("Энэ нь шөлийг тооцоогүй хослолын тоо.", "That is the number of choices without the soup."))],
             (f"$x \\cdot {a} \\cdot {b} = {n}$, $x = {n} \\div {a * b} = {x}$.",) * 2, ("Шөлийн тоог $x$ гээд үржвэр бичээрэй.", "Call the number of soups $x$ and write a product."), [eq(f"{x}*{a}*{b}", n)])


@C.kind("multi-step", 2, [((2, 5, 7), 2), ((1, 3, 6, 8), 2), ((4, 5, 7, 9), 3)])
def _(ds, k):
    n = len(list(permutations(ds, k)))
    L = len(ds)
    w = {2: ("хоёр", "two"), 3: ("гурван", "three")}[k]
    steps = " \\cdot ".join(str(L - i) for i in range(k))
    return P(f"{lst(ds)} цифрүүдээр {w[0]} оронтой тоо бичнэ. Нэг цифрийг хоёр удаа ашиглахгүй. Хэдэн өөр тоо бичиж болох вэ?", f"Write a {w[1]}-digit number with the digits {lst(ds)}. No digit is used twice. How many different numbers can be made?",
             f"${n}$", [(f"${L ** k}$", "not-updated", ("Ашигласан цифрийг дахин тоолжээ.", "A digit that was already used was counted again.")), (f"${sum(L - i for i in range(k))}$", "added-stages"), (f"${n // 2}$", "order-ignored", ("Гурав дахь цифрийн сонголтыг тооцоогүй байна.", "The choice of the third digit was left out.") if k == 3 else ("Цифрийн байрыг солиход өөр тоо гарна.", "Swapping digits makes a different number.")), (f"${L}$", "one-stage"), (f"${n + L}$", "arith")],
             (f"Эхний цифрийг ${L}$ янзаар сонгоно. Дараагийнх бүрд сонголт нэгээр цөөрнө: ${steps} = {n}$.", f"There are ${L}$ choices for the first digit and one fewer each time: ${steps} = {n}$."),
             ("Эхний цифрийг сонгосны дараа хэдэн цифр үлдэх вэ?", "How many digits are left after the first choice?"), [eq(steps.replace(" \\cdot ", "*"), n)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Боломжит үр дүнгийн орон", "Sample spaces"),
         ("Бүх үр дүнг хүснэгт, схем эсвэл жагсаалтаар гаргаад тоолно.", "Lay out all the outcomes in a table, a tree or a list, then count."),
         ("Хоёр ба гурван алхамтай туршилтын магадлалыг бүх үр дүнгээс олох.", "Find probabilities for two-step and three-step experiments from all the outcomes."),
         ("Эхлээд нийт үр дүнг, дараа нь таатай үр дүнг тоолно.", "Count all the outcomes first, then the favourable ones."))


@D.kind("direct", 1, [(7,), (4,), (9,)])
def _(s):
    k = sum(1 for t in DICE if sum(t) == s)
    u = sum(1 for t in DICE if sum(t) == s and t[0] <= t[1])
    return P(f"Хоёр шоо шидэв. Буусан хоёр тооны нийлбэр ${s}$ байх магадлал хэд вэ?", f"Two dice are rolled. What is the probability that the sum of the two numbers is ${s}$?",
             m(Q(k, 36)), ws((Q(1, 11), "not-equally-likely", ("$2$-оос $12$ хүртэлх нийлбэрүүд адил боломжтой биш.", "The sums from $2$ to $12$ are not equally likely.")), (Q(u, 36), "order-ignored"), (Q(k, 12), "added-stages", ("Нийт үр дүн $6 + 6$ биш, $6 \\cdot 6$.", "There are $6 \\cdot 6$ outcomes, not $6 + 6$.")), (Q(s, 36), "miscount")),
             (f"Нийт $6 \\cdot 6 = 36$ үр дүнгийн ${k}$ нь таатай: ${k} \\div 36 = {rat(Q(k, 36))}$.", f"There are $6 \\cdot 6 = 36$ outcomes and ${k}$ are favourable: ${k} \\div 36 = {rat(Q(k, 36))}$."),
             ("Эхний шоо $1$, $2$, $3$ гэх мэт буухад хоёр дахь нь хэд байх ёстой вэ?", "If the first die shows $1$, $2$, $3$ and so on, what must the second show?"), [eq(f"(6 - Abs(7 - {s}))/36", Q(k, 36))])


@D.kind("figure", 2, [((1, 2, 3, 4), (1, 2, 3), "e"), ((1, 2, 3, 5), (2, 3, 4), "g"), ((2, 3, 4, 5), (1, 2, 5), "f")])
def _(xs, ys, w):
    cond, test = {"e": (("тэгш тоо", "even"), lambda v: v % 2 == 0), "g": (("$9$-өөс их", "greater than $9$"), lambda v: v > 9), "f": (("$5$-д хуваагддаг тоо", "a multiple of $5$"), lambda v: v % 5 == 0)}[w]
    n = len(xs) * len(ys)
    k = sum(test(x * y) for x in xs for y in ys)
    s = sum(test(x * y) for x in xs for y in ys[:-1])
    T = table(["$\\times$", *[f"${x}$" for x in xs]], [[f"${y}$", *[f"${x * y}$" if y != ys[-1] else "?" for x in xs]] for y in ys])
    return P(f"Тэнцүү хэсгүүдтэй хоёр эргэгчийг эргүүлж, гарсан тоонуудыг үржүүлнэ. Хүснэгтийн сүүлийн мөрийг бөглөөгүй байна. Үржвэр {cond[0]} байх магадлал хэд вэ?{T}", f"Two spinners with equal sectors are spun and the numbers are multiplied. The last row of the table is not filled in. What is the probability that the product is {cond[1]}?{T}",
             m(Q(k, n)), ws((Q(s, n), "miscount", ("Сүүлийн мөрийг тоолоогүй байна.", "The last row was not counted.")), (Q(n - k, n), "complement-given"), (Q(k, n - k), "part-to-part"), (Q(k + 1, n), "miscount")),
             (f"Сүүлийн мөр: {lst([x * ys[-1] for x in xs])}. ${n}$ үржвэрийн ${k}$ нь таатай: ${k} \\div {n} = {rat(Q(k, n))}$.", f"The last row is {lst([x * ys[-1] for x in xs])}. ${k}$ of the ${n}$ products are favourable: ${k} \\div {n} = {rat(Q(k, n))}$."),
             ("Хүснэгтэд нийт хэдэн үржвэр байна вэ?", "How many products are there in the table?"), [eq(f"({'+'.join(str(int(test(x * y))) for x in xs for y in ys)})/({len(xs)}*{len(ys)})", Q(k, n))])


@D.kind("figure", 2, [(2, 0), (3, 0), (1, 1)])
def _(c, least):
    outs = list(product("AB", repeat=3))
    k = sum((t.count("A") >= c) if least else (t.count("A") == c) for t in outs)
    q = ("дор хаяж нэг удаа", "at least once") if least else {2: ("яг хоёр удаа", "exactly twice"), 3: ("гурван удаа", "all three times")}[c]
    return P(f"Эргэгч $A$, $B$ гэсэн хоёр тэнцүү хэсэгтэй. Гурван удаа эргүүлэхэд гарах бүх үр дүнг схемд үзүүлэв. $A$ {q[0]} гарах магадлал хэд вэ?", f"A spinner has two equal sectors, $A$ and $B$. The tree shows every outcome of three spins. What is the probability of getting $A$ {q[1]}?",
             m(Q(k, 8)), ws((Q(3, 4) if least else Q(1, 4), "not-equally-likely", ("$A$ гарах тоогоор ялгасан дөрвөн тохиолдол адил боломжтой биш.", "The four possible numbers of $A$ are not equally likely.")), (Q(k, 6), "added-stages", ("Нийт үр дүн $2 + 2 + 2$ биш, $2 \\cdot 2 \\cdot 2$.", "There are $2 \\cdot 2 \\cdot 2$ outcomes, not $2 + 2 + 2$.")), (Q(8 - k, 8), "complement-given"), (Q(1, 2), "one-stage")),
             (f"Нийт $2 \\cdot 2 \\cdot 2 = 8$ замын ${k}$ нь таатай. Магадлал нь ${rat(Q(k, 8))}$.", f"There are $2 \\cdot 2 \\cdot 2 = 8$ paths and ${k}$ of them fit. The probability is ${rat(Q(k, 8))}$."),
             ("Зүүн талаас төгсгөл хүртэлх зам бүрийг уншаарай.", "Read each path from the left to an end."), [eq(f"({'+'.join(str(int((t.count('A') >= c) if least else (t.count('A') == c))) for t in outs)})/2**3", Q(k, 8))],
             fig=tree([[("A", ""), ("B", "")]] * 3, height=210))


@D.kind("multi-step", 2, [((1, 2, 5), "e"), ((2, 3, 4, 7), "g"), ((1, 5, 6, 8), "f")])
def _(ds, w):
    cond, test = {"e": (("тэгш", "even"), lambda v: v % 2 == 0), "g": (("$40$-өөс их", "greater than $40$"), lambda v: v > 40), "f": (("$5$-д хуваагддаг", "a multiple of $5$"), lambda v: v % 5 == 0)}[w]
    ns = [10 * a + b for a, b in permutations(ds, 2)]
    n, k = len(ns), sum(map(test, ns))
    al = sum(test(10 * a + b) for a in ds for b in ds)
    good = [v for v in ns if test(v)]
    return P(f"{lst(ds)} тоотой картуудаас хоёрыг дараалан авч, зүүнээс баруун тийш тавьж хоёр оронтой тоо гаргана. Тэр тоо {cond[0]} байх магадлал хэд вэ?", f"Two cards are drawn one after the other from cards with {lst(ds)} and placed from left to right to make a two-digit number. What is the probability that the number is {cond[1]}?",
             m(Q(k, n)), ws((Q(al, len(ds) ** 2), "not-updated", ("Нэг картыг хоёр удаа ашиглаж болохгүй.", "The same card cannot be used twice.")), (Q(n - k, n), "complement-given"), (Q(k, n - k), "part-to-part"), (Q(1, n), "one-of-all"), (Q(k + 1, n), "miscount")),
             (f"Нийт ${n}$ тоо гарна. Таатай нь {lst(good)}. Магадлал нь ${k} \\div {n} = {rat(Q(k, n))}$.", f"There are ${n}$ possible numbers. The favourable ones are {lst(good)}. The probability is ${k} \\div {n} = {rat(Q(k, n))}$."),
             ("Гарч болох бүх тоог жагсаагаарай.", "List every number that can be made."), [eq(f"({'+'.join(str(int(test(v))) for v in ns)})/({len(ds)}*{len(ds) - 1})", Q(k, n))])


@D.kind("open", 2, [(4,), (5,), (3,)])
def _(n):
    N = [("Ану", "Anu"), ("Бат", "Bat"), ("Дорж", "Dorj"), ("Номин", "Nomin"), ("Сараа", "Saraa")][:n]
    t = n * (n - 1) // 2
    k = n - 1
    lm, le = ", ".join(a for a, _ in N), ", ".join(b for _, b in N[:-1]) + " and " + N[-1][1]
    return P(f"{lm} нарын дундаас хоёр хүнийг сугалаагаар жижүүр болгоно. Бат жижүүр болох магадлал хэд вэ?", f"Two of {le} are chosen by lot to be on duty. What is the probability that Bat is chosen?",
             m(Q(k, t)), ws((Q(1, n), "one-stage", ("Нэг биш, хоёр хүн сонгож байна.", "Two people are chosen, not one.")), (Q(1, t), "one-of-all"), (Q(t - k, t), "complement-given"), (Q(k, n * n), "order-ignored", ("Нэг хүн өөртэйгөө хос болохгүй. Боломжит хосуудыг бичээд дахин тоолоорой.", "Nobody makes a pair with himself or herself. List the possible pairs and count again.")), (Q(k, t + 1), "miscount")),
             (f"Нийт ${t}$ хос гарна. Баттай хос ${k}$. Магадлал нь ${rat(Q(k, t))}$.", f"There are ${t}$ pairs. Bat is in ${k}$ of them. The probability is ${rat(Q(k, t))}$."),
             ("Боломжит бүх хосыг бичээрэй. Хосод хүмүүсийн дараалал хамаагүй.", "List all the possible pairs. The order of the two people in a pair does not matter."), [eq(f"{k}/({'+'.join(str(i) for i in range(1, n))})", Q(k, t))])


@D.kind("reverse", 3, [(16,), (10,), (24,)])
def _(t):
    n = t // 2
    return P(f"Зоос шидэж, тэнцүү хэсгүүдтэй эргэгчийг эргүүлнэ. Эргэгчийн нэг хэсэг улаан. Сүлдтэй тал бууж, зүү улаан дээр зогсох магадлал $\\frac{{1}}{{{t}}}$ бол эргэгч хэдэн хэсэгтэй вэ?", f"A coin is tossed and a spinner with equal sectors is spun. One sector is red. The probability of heads and red is $\\frac{{1}}{{{t}}}$. How many sectors does the spinner have?",
             f"${n}$", [(f"${t}$", "one-stage", ("Энэ нь нийт үр дүнгийн тоо.", "That is the number of all outcomes.")), (f"${t - 2}$", "added-stages"), (f"${2 * t}$", "wrong-operation"), (f"${t - 1}$", "arith")],
             (f"Нийт үр дүн ${t}$. Зоос $2$ үр дүнтэй тул $2 \\cdot n = {t}$, $n = {n}$.", f"There are ${t}$ outcomes in all. The coin has $2$, so $2 \\cdot n = {t}$ and $n = {n}$."),
             ("Зоос ба эргэгчийн үр дүнгийн тоо үржигдэнэ.", "The numbers of outcomes of the coin and the spinner multiply."), [eq(f"1/(2*{n})", Q(1, t))])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Нийлмэл үзэгдэл", "Compound events"),
         ("Дараалсан хоёр үзэгдлийн магадлалыг үржүүлнэ. Буцааж хийхгүй бол хоёр дахь бутархай өөрчлөгдөнө.", "Multiply the probabilities of two events in a row. If nothing is put back, the second fraction changes."),
         ("Хараат бус ба хараат үзэгдлийн магадлал олох.", "Find probabilities of independent and dependent events."),
         ("Хоёр дахь алхмын өмнө уутанд юу үлдсэнийг шалгана.", "Before the second step, check what is left."))


@E.kind("direct", 1, [(80,), (60,), (90,)])
def _(p):
    a = p * p // 100
    return P(f"Сурын харваачийн сум байг онох магадлал ${p}\\%$. Харвалтууд бие биеэсээ хамаарахгүй. Хоёр сум хоёулаа онох магадлал хэдэн хувь вэ?", f"An archer hits the target with probability ${p}\\%$, and the shots are independent. What is the probability, in percent, that two shots both hit?",
             f"${a}\\%$", [(f"${p}\\%$", "one-stage"), (f"${2 * p - 100}\\%$", "added-stages", ("Алдах хувийг $100\\%$-иас хоёр удаа хасжээ. Онох магадлалуудыг үржүүлэх хэрэгтэй.", "The percent of misses was subtracted from $100\\%$ twice. Multiply the probabilities of a hit.")), (f"${p // 2}\\%$", "wrong-operation", ("Хагаслах биш, өөрөөр нь үржүүлнэ.", "Do not halve. Multiply it by itself.")), (f"${100 - a}\\%$", "complement-given")],
             (f"${p / 100:g} \\cdot {p / 100:g} = {a / 100:g} = {a}\\%$.",) * 2, ("Хувийг аравтын бутархай болгоорой.", "Turn the percent into a decimal."), [eq(f"({p}/100)**2", Q(a, 100))])


@E.kind("figure", 2, [("ABAC", "BACABC", "A", "B"), ("BABBA", "ACBC", "B", "C"), ("CABCBC", "AABB", "C", "A")])
def _(s1, s2, x, y):
    p, q = Q(s1.count(x), len(s1)), Q(s2.count(y), len(s2))
    return P(f"Хоёр эргэгчийг зэрэг эргүүлэв. Эргэгч бүрийн хэсгүүд тэнцүү. Зүүн талынх ${x}$, баруун талынх ${y}$ дээр зогсох магадлал хэд вэ?", f"Both spinners are spun. The sectors of each spinner are equal. What is the probability that the left one stops on ${x}$ and the right one on ${y}$?",
             m(p * q), ws((p + q, "added-stages") if p + q <= 1 else (Q(s1.count(x) + s2.count(y), len(s1) + len(s2)), "added-stages"), (p, "one-stage"), (q, "one-stage"), (Q(1, len(s1) * len(s2)), "one-of-all")),
             (f"${rat(p)} \\cdot {rat(q)} = {rat(p * q)}$.",) * 2, ("Эргэгч бүрийн магадлалыг тусад нь олоорой.", "Find the probability for each spinner first."), [eq(f"({s1.count(x)}/{len(s1)})*({s2.count(y)}/{len(s2)})", p * q)], fig=spinner(list(s1), list(s2)))


@E.kind("compare", 2, [(3, 5, 0), (4, 7, 1), (5, 9, 0)])
def _(r, n, back):
    a, b = Q(r, n), Q(r - 1, n - 1)
    st = (f"Уутан дахь ${n}$ бөмбөгийн ${r}$ нь улаан. Эхлээд улаан бөмбөг гарав. Түүнийг " + ("буцааж хийгээд" if back else "буцааж хийлгүй") + " дахин нэг бөмбөг авна. Хоёр дахь бөмбөг улаан байх магадлал өөрчлөгдөх үү? Магадлалыг нь бичээрэй.",
          f"${r}$ of the ${n}$ balls in a bag are red. A red ball is taken and " + ("put back" if back else "not put back") + ", then another is taken. Does the probability of red change for the second ball? Write that probability.")
    yes, no = (f"өөрчлөгдөнө, {m(b)}", f"it changes, {m(b)}"), (f"өөрчлөгдөхгүй, {m(a)}", f"it does not change, {m(a)}")
    return P(*st, no if back else yes, [(yes if back else no, "not-updated", ("Бөмбөгийг буцааж хийсэн үү, үгүй юу гэдгийг хараарай.", "Look at whether the ball was put back.")), ((f"өөрчлөгдөнө, {m(Q(r - 1, n))}", f"it changes, {m(Q(r - 1, n))}"), "not-updated"), ((f"өөрчлөгдөнө, {m(Q(r, n - 1))}", f"it changes, {m(Q(r, n - 1))}"), "not-updated")],
             (f"Уутанд дахин ${n}$ бөмбөг, ${r}$ улаан байна: {m(a)}. Хоёр үзэгдэл хараат бус.", f"There are again ${n}$ balls with ${r}$ red: {m(a)}. The events are independent.") if back else (f"Уутанд ${n - 1}$ бөмбөг, ${r - 1}$ улаан үлдэнэ: {m(b)}. Хоёр дахь үзэгдэл эхнийхээс хамаарна.", f"There are ${n - 1}$ balls left with ${r - 1}$ red: {m(b)}. The second event depends on the first."),
             ("Хоёр дахь удаад уутанд хэдэн бөмбөг байгаа вэ?", "How many balls are in the bag the second time?"), [eq(f"{r}/{n}" if back else f"({r}-1)/({n}-1)", a if back else b), f"Ne({a}, {b})"])


@E.kind("multi-step", 2, [(4, 6), (3, 7), (5, 5)])
def _(r, b):
    n = r + b
    v = Q(r * (r - 1), n * (n - 1))
    return P(f"Уутанд ${r}$ улаан, ${b}$ цагаан бөмбөг бий. Хоёр бөмбөгийг дараалан авч, буцааж хийхгүй. Хоёулаа улаан байх магадлал хэд вэ?", f"A bag holds ${r}$ red and ${b}$ white balls. Two balls are taken one after the other and not put back. What is the probability that both are red?",
             m(v), ws((Q(r * r, n * n), "not-updated"), (Q(r, n) + Q(r - 1, n - 1), "added-stages") if Q(r, n) + Q(r - 1, n - 1) <= 1 else (Q(r, n), "one-stage"), (Q(2, n), "one-of-all", ("Авсан бөмбөгийн тоог нийт тоонд хуваажээ. Хоёр алхмын магадлалыг үржүүлээрэй.", "The number of balls taken was divided by the total. Multiply the probabilities of the two steps.")), (Q(r * (r - 1), n * n), "not-updated", ("Нийт бөмбөгийн тоо ч бас нэгээр цөөрнө.", "The number of all balls also goes down by one."))),
             (f"$\\frac{{{r}}}{{{n}}} \\cdot \\frac{{{r - 1}}}{{{n - 1}}} = {rat(v)}$.",) * 2, ("Эхний улаан бөмбөгийг авсны дараа хэдэн улаан, нийт хэдэн бөмбөг үлдэх вэ?", "After the first red ball, how many red balls and how many balls are left?"), [eq(f"({r}/{n})*({r - 1}/{n - 1})", v)])


@E.kind("reverse", 2, [(2, 3, 1, 6), (3, 4, 3, 10), (2, 5, 4, 15)])
def _(a, b, c, d):
    p, t = Q(a, b), Q(c, d)
    q = t / p
    return P(f"$A$ ба $B$ хараат бус үзэгдэл. $P(A) = {rat(p)}$, харин хоёулаа болох магадлал ${rat(t)}$. $P(B)$-г олоорой.", f"$A$ and $B$ are independent events. $P(A) = {rat(p)}$ and the probability that both happen is ${rat(t)}$. Find $P(B)$.",
             m(q), ws((p * t, "wrong-operation", ("Үржүүлэх биш, хуваах хэрэгтэй.", "Divide here, do not multiply.")), (p - t, "added-stages", ("Хоёулаа болох магадлалд үржүүлэх үйлдэл ашигласан.", "The probability of both comes from multiplying.")), (1 - p, "complement-given"), (1 - t, "complement-given")),
             (f"${rat(p)} \\cdot P(B) = {rat(t)}$, $P(B) = {rat(t)} \\div {rat(p)} = {rat(q)}$.",) * 2, ("Хоёр магадлалын үржвэр өгөгдсөн байна.", "The product of the two probabilities is given."), [eq(f"({p})*({q})", t)])


@E.kind("figure", 3, [((2, 5), (1, 4)), ((3, 7), (2, 3)), ((1, 3), (2, 5))])
def _(a, b):
    p, q = Q(*a), Q(*b)
    v = (1 - p) * q
    f = lambda x: f"{x.p}/{x.q}"
    return P("Модны схемд хоёр хараат бус алхмын магадлалыг бичжээ. Нэг магадлалын оронд асуултын тэмдэг байна. Эхлээд $B$, дараа нь $K$ гарах магадлал хэд вэ?", "The tree shows the probabilities of two independent steps. One of them is replaced by a question mark. What is the probability of $B$ followed by $K$?",
             m(v), ws((p * q, "other-event", ("Энэ нь $A$, дараа нь $K$ гарах магадлал.", "That is the probability of $A$ followed by $K$.")), (1 - p, "one-stage", ("Энэ нь зөвхөн $B$ гарах магадлал.", "That is only the probability of $B$.")), ((1 - p) * (1 - q), "other-event"), (Q(1, 4), "not-equally-likely")),
             (f"$P(B) = 1 - {rat(p)} = {rat(1 - p)}$. ${rat(1 - p)} \\cdot {rat(q)} = {rat(v)}$.",) * 2, ("Нэг цэгээс салсан салааны магадлалын нийлбэр $1$.", "Branches from one point add up to $1$."), [eq(f"(1 - {p})*({q})", v)],
             fig=tree([[("A", f(p)), ("B", "?")], [("K", f(q)), ("L", f(1 - q))]], height=230, dx=7, gap=3.4))


@E.kind("compare", 3, [(3, 5), (2, 4), (4, 6)])
def _(r, n):
    a, b = Q(r * r, n * n), Q(r * (r - 1), n * (n - 1))
    return P(f"Уутан дахь ${n}$ бөмбөгийн ${r}$ нь улаан. Хоёр бөмбөг дараалан авна. Эхнийхийг буцааж хийвэл хоёулаа улаан байх магадлал буцааж хийхгүй үеийнхээс хэдээр их вэ?", f"${r}$ of the ${n}$ balls in a bag are red. Two balls are taken one after the other. How much greater is the probability that both are red if the first ball is put back than if it is not?",
             m(a - b), ws((a, "one-stage", ("Энэ нь буцааж хийх үеийн магадлал.", "That is the probability when the ball is put back.")), (b, "one-stage", ("Энэ нь буцааж хийхгүй үеийн магадлал.", "That is the probability when it is not put back.")), (a + b, "added-stages", ("Зөрүүг олохдоо хасна.", "Subtract to find a difference.")), (Q(r, n) - Q(r - 1, n - 1), "one-stage")),
             (f"Буцааж хийвэл ${rat(Q(r, n))} \\cdot {rat(Q(r, n))} = {rat(a)}$. Хийхгүй бол ${rat(Q(r, n))} \\cdot {rat(Q(r - 1, n - 1))} = {rat(b)}$. Зөрүү ${rat(a)} - {rat(b)} = {rat(a - b)}$.", f"Put back: ${rat(Q(r, n))} \\cdot {rat(Q(r, n))} = {rat(a)}$. Not put back: ${rat(Q(r, n))} \\cdot {rat(Q(r - 1, n - 1))} = {rat(b)}$. The difference is ${rat(a)} - {rat(b)} = {rat(a - b)}$."),
             ("Хоёр тохиолдлыг тусад нь бодоорой.", "Work out the two cases separately."), [eq(f"({r}/{n})**2 - ({r}/{n})*({r - 1}/{n - 1})", a - b)])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Туршилт ба таамаглал", "Experiments and predictions"),
          ("Туршилтын магадлал нь болсон тоог нийт туршилтад хуваасантай тэнцүү.", "Experimental probability is the number of times it happened divided by the number of trials."),
          ("Туршилтын магадлал олж, цаашид хэдэн удаа болохыг таамаглах.", "Find an experimental probability and predict how often an event will happen."),
          ("Хүлээгдэх тоо нь магадлалыг туршилтын тоогоор үржүүлсэнтэй тэнцүү.", "The expected count is the probability times the number of trials."))


@G_.kind("figure", 1, [((18, 15, 9, 8), 0), ((24, 16, 12, 8), 2), ((30, 26, 10, 14), 3)])
def _(v, i):
    mn, en = ["хонь", "ямаа", "морь", "тэмээ"], ["sheep", "goat", "horse", "camel"]
    n, k = sum(v), v[i]
    return P(f"Шагайг олон удаа орхиж, үр дүнг диаграммд тэмдэглэв. {mn[i].capitalize()} буух туршилтын магадлалыг олоорой.", f"A shagai (an ankle bone with four sides) was thrown many times. The chart shows the results. Find the experimental probability of “{en[i]}”.",
             m(Q(k, n)), ws((Q(1, 4), "not-equally-likely", ("Шагайн дөрвөн тал адил боломжтой биш. Өгөгдлийг ашиглана.", "The four sides of a shagai are not equally likely. Use the data.")), (Q(k, n - k), "part-to-part"), (Q(n - k, n), "complement-given"), (Q(k, 100), "arith", ("Нийт орхисон тоонд хуваана.", "Divide by the number of throws."))),
             (f"Нийт ${n}$ удаа орхижээ. ${k} \\div {n} = {rat(Q(k, n))}$.", f"There were ${n}$ throws. ${k} \\div {n} = {rat(Q(k, n))}$."),
             ("Нийт хэдэн удаа орхисныг олоорой.", "Find the number of throws first."), [eq(f"{k}/({'+'.join(map(str, v))})", Q(k, n))], fig=bars(mn, en, v, 5, ("удаа", "times")))


@G_.kind("modelling", 1, [(40, 14, 200), (50, 6, 750), (80, 30, 400)])
def _(n, k, t):
    a = k * t // n
    st = {40: ("Сагсан бөмбөгчин $40$ шидэлтийн $14$-ийг оруулжээ. $200$ удаа шидвэл ойролцоогоор хэдийг нь оруулах вэ?", "A basketball player scored on $14$ of $40$ shots. About how many of $200$ shots will go in?"),
          50: ("Тариаланч $50$ үр суулгахад $6$ нь соёолсонгүй. $750$ үр суулгавал ойролцоогоор хэд нь соёолохгүй вэ?", "A farmer planted $50$ seeds and $6$ did not sprout. About how many of $750$ seeds will not sprout?"),
          80: ("Номын сангаас ном авсан $80$ хүний $30$ нь роман авчээ. Дараагийн $400$ хүний ойролцоогоор хэд нь роман авах вэ?", "Of $80$ people who borrowed a book from a library, $30$ took a novel. About how many of the next $400$ people will take a novel?")}[n]
    return P(*st, f"${a}$", [(f"${t - a}$", "complement-given", ("Энэ нь үлдсэн хэсгийн тоо.", "That is the number of the others.")), (f"${t - n + k}$", "added-stages", ("Нэмж хасах биш, магадлалаар үржүүлнэ.", "Multiply by the probability, do not add or subtract.")), (f"${t // n}$", "one-stage", ("Энэ нь туршилт хэд дахин олон болсныг заана.", "That is how many times more trials there are.")), (f"${k}$", "one-stage")],
             (f"$\\frac{{{k}}}{{{n}}} \\cdot {t} = {a}$.",) * 2, ("Туршилт хэд дахин олон болсон бэ?", "How many times as many trials are there?"), [eq(f"{k}/{n}*{t}", a)])


@G_.kind("compare", 2, [("coin", 80, 46), ("die", 60, 15), ("spin", 100, 12)])
def _(w, n, k):
    p = {"coin": Q(1, 2), "die": Q(1, 6), "spin": Q(1, 5)}[w]
    e = n * p
    d = abs(k - e)
    st = {"coin": (f"Зоосыг ${n}$ удаа шидэхэд ${k}$ удаа сүлдтэй тал буув.", f"A coin was tossed ${n}$ times and landed heads ${k}$ times."),
          "die": (f"Шоог ${n}$ удаа шидэхэд ${k}$ удаа $6$ буув.", f"A die was rolled ${n}$ times and showed $6$ on ${k}$ of them."),
          "spin": (f"Тэнцүү $5$ хэсгийн нэг нь улаан эргэгчийг ${n}$ удаа эргүүлэхэд ${k}$ удаа улаан гарав.", f"A spinner has $5$ equal sectors and one is red. In ${n}$ spins it stopped on red ${k}$ times.")}[w]
    return P(st[0] + " Энэ тоо онолын магадлалаар бодсон тооноос хэдээр зөрж байна вэ?", st[1] + " By how much does this differ from the number expected from the theoretical probability?",
             m(d), ws((e, "one-stage", ("Энэ нь хүлээгдэх тоо. Зөрүүг олоорой.", "That is the expected number. Find the difference.")), (n - k, "complement-given", ("Энэ нь бусад үр дүнгийн тоо.", "That is how many times it did not happen.")), (n - k - e if n - k != 2 * e else e + 1, "arith", *([("Хэдээр зөрж байгааг эерэг тоогоор бичнэ. Их тооноос багыг нь хасаарай.", "Write the difference as a positive number. Subtract the smaller number from the greater.")] if n - k < e else [])), (k + e, "arith"), (abs(n - 2 * k), "part-to-part", ("Болсон ба болоогүй тоог жишжээ.", "This compares how often it happened with how often it did not."))),
             (f"Хүлээгдэх тоо ${rat(p)} \\cdot {n} = {e}$. Зөрүү ${max(k, e)} - {min(k, e)} = {d}$.", f"The expected number is ${rat(p)} \\cdot {n} = {e}$. The difference is ${max(k, e)} - {min(k, e)} = {d}$."),
             ("Онолын магадлалыг туршилтын тоогоор үржүүлээрэй.", "Multiply the theoretical probability by the number of trials."), [eq(f"Abs({k} - {n}*{p})", d)])


@G_.kind("figure", 2, [([9, 7, 5, 6, 6, 6, 6, 6, 6, 6], 6), ([1, 2, 3, 3, 3, 3, 3, 3, 3, 3], 3), ([10, 6, 7, 7, 7, 7, 7, 7, 7, 7], 7)])
def _(f, v):
    heads = [a * (i + 1) for i, a in enumerate(f)]  # the counts behind the curve must be possible
    assert all(0 <= b - a <= 10 for a, b in zip(heads, heads[1:]))
    ps = [(10 * (i + 1), a / 10) for i, a in enumerate(f)]
    L = (("Туршилтын тоо", "Харьцангуй давтамж"), ("Number of trials", "Relative frequency"))
    v2 = v * 50
    fig = tuple(plane(x=(0, 100), y=(0, 1), paths=[ps], points=ps, data=True, xStep=10, yStep=0.1, xLabel=a, yLabel=b) for a, b in L)
    f0 = f[0]
    return P("Гажигтай зоосыг олон удаа шидэж, сүлдтэй тал буух харьцангуй давтамжийг графикт тэмдэглэв. Энэ зоосыг $500$ удаа шидвэл сүлдтэй тал ойролцоогоор хэдэн удаа буух вэ?", "A bent coin was tossed many times. The graph shows the relative frequency of heads. About how many heads will there be in $500$ tosses?",
             f"${v2}$", [("$250$", "not-equally-likely", ("Гажигтай зоосны хоёр тал адил боломжтой биш.", "The two sides of a bent coin are not equally likely.")), (f"${f0 * 50}$", "expect-exact", ("Цөөн туршилтын утгыг авчээ. Тогтворжсон утгыг уншаарай.", "This uses the value after few trials. Read where the graph settles.")), (f"${500 - v2}$", "complement-given"), (f"${v2 + 25}$", "arith")],
             (f"График ${v / 10:g}$ орчимд тогтворжив. ${v / 10:g} \\cdot 500 = {v2}$.", f"The graph settles near ${v / 10:g}$. ${v / 10:g} \\cdot 500 = {v2}$."),
             ("График баруун талдаа ямар утга дээр тогтворжсон бэ?", "At what value does the graph settle on the right?"), [eq(f"{heads[-1]}/100*500", v2)], fig=fig)


@G_.kind("reverse", 2, [(3, 20, 30), (2, 5, 60), (3, 8, 45)])
def _(a, b, k):
    n = k * b // a
    return P(f"Нэг тоглолтод ялах магадлал $\\frac{{{a}}}{{{b}}}$. Ойролцоогоор ${k}$ удаа ялахын тулд хэдэн удаа тоглох хэрэгтэй вэ?", f"The probability of winning one game is $\\frac{{{a}}}{{{b}}}$. How many games should you play to expect about ${k}$ wins?",
             f"${n}$", [(m(Q(k * a, b)), "wrong-operation"), (f"${k * b}$", "one-of-all", ("Хүртвэрт хуваахаа мартжээ.", "It still has to be divided by the numerator.")), (f"${n - k}$", "complement-given", ("Энэ нь ялагдах тоглолтын тоо.", "That is the number of games lost.")), (f"${k + b}$", "added-stages")],
             (f"$\\frac{{{a}}}{{{b}}} \\cdot n = {k}$, $n = {k} \\cdot {b} \\div {a} = {n}$.",) * 2, ("Тоглолтын тоог $n$ гэж тэмдэглээд тэгшитгэл бичээрэй.", "Call the number of games $n$ and write an equation."), [eq(f"{a}/{b}*{n}", k)])


@G_.kind("modelling", 3, [(400, 1000, 10, 6000), (300, 2000, 15, 10000), (250, 1000, 25, 8000)])
def _(n, c, d, z):
    w = n // d
    v = n * c - w * z
    T = lambda x: (f"${big(x)}$ төгрөг", f"${big(x)}$ tugriks")
    return P(f"Сургуулийн баярт ${n}$ сугалааг тус бүр ${c}$ төгрөгөөр зарна. Нэг сугалаа шагнал хожих магадлал $\\frac{{1}}{{{d}}}$, шагнал бүр ${big(z)}$ төгрөгийн үнэтэй. Шагналын зардлыг хасаад ойролцоогоор хэдэн төгрөг үлдэх вэ?", f"A school fair sells ${n}$ tickets for ${c}$ tugriks each. A ticket wins with probability $\\frac{{1}}{{{d}}}$, and each prize costs ${big(z)}$ tugriks. About how many tugriks are left after paying for the prizes?",
             T(v), [(T(n * c), "one-stage", ("Шагналын зардлыг хасаагүй байна.", "The cost of the prizes was not subtracted.")), (T(w * z), "one-stage", ("Энэ нь зөвхөн шагналын зардал.", "That is only the cost of the prizes.")), (T(n * c - z), "one-of-all", ("Зөвхөн нэг шагналыг хасжээ.", "Only one prize was subtracted.")), (T(n * c + w * z), "arith")],
             (f"${n} \\cdot {c} = {big(n * c)}$. Ойролцоогоор ${n} \\div {d} = {w}$ шагнал гарна: ${w} \\cdot {big(z)} = {big(w * z)}$. Үлдэх нь ${big(n * c)} - {big(w * z)} = {big(v)}$.", f"${n} \\cdot {c} = {big(n * c)}$. About ${n} \\div {d} = {w}$ tickets win: ${w} \\cdot {big(z)} = {big(w * z)}$. What is left is ${big(n * c)} - {big(w * z)} = {big(v)}$."),
             ("Хэдэн сугалаа хожихыг эхлээд таамаглаарай.", "First predict how many tickets win."), [eq(f"{n}*{c} - {n}/{d}*{z}", v), f"{v} > 0"])


@G_.kind("explain", 2, [(10, 7, 1000), (20, 8, 500), (10, 3, 400)])
def _(a, k, b):
    kk = k * b // a
    return P(f"Сараа зоосыг ${a}$ удаа шидэхэд ${k}$ удаа, Тэмүүлэн өөр зоосыг ${b}$ удаа шидэхэд ${kk}$ удаа сүлдтэй тал буув. Хэний зоос гажигтай гэж дүгнэх үндэслэл илүү хүчтэй вэ? Яагаад?", f"Saraa tossed a coin ${a}$ times and got ${k}$ heads. Temuulen tossed another coin ${b}$ times and got ${kk}$ heads. For whose coin is there stronger evidence that it is unfair? Why?",
             ("Тэмүүлэнгийнх, туршилтын тоо олон", "Temuulen's, there are many more tosses"),
             [(("Сараагийнх, туршилтын тоо цөөн", "Saraa's, there are fewer tosses"), "expect-exact"), (("адилхан, харьцангуй давтамж нь тэнцүү", "the same, the relative frequencies are equal"), "expect-exact", ("Давтамж тэнцүү ч цөөн шидэлтэд ийм зөрүү амархан гардаг.", "The frequencies are equal, but such a gap is common in few tosses.")), (("аль нь ч биш, зоос үргэлж шударга", "neither, coins are always fair"), "wrong-reason", ("Зоос гажигтай байж болно. Давтамжийг $\\frac{1}{2}$-тэй харьцуулаарай.", "A coin can be unfair. Compare the frequency with $\\frac{1}{2}$."))],
             (f"Хоёулангийнх нь давтамж ${rat(Q(k, a))}$. ${a}$ шидэлтэд ийм зөрүү санамсаргүй гарч болно. ${b}$ шидэлтэд шударга зоосны давтамж ${rat(Q(1, 2))}$ орчимд байх ёстой.", f"Both relative frequencies are ${rat(Q(k, a))}$. In ${a}$ tosses such a gap can come by chance. In ${b}$ tosses the frequency of a fair coin should be near ${rat(Q(1, 2))}$."),
             ("Туршилт олшрох тусам харьцангуй давтамж яах ёстой вэ?", "What should happen to the relative frequency as trials increase?"), [eq(f"{k}/{a}", f"{kk}/{b}"), f"{b} > {a}", f"Ne({k}/{a}, 1/2)"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтын алдааг нэрлээд, зөв магадлалыг бичнэ.", "Name the mistake, then write the right probability."),
         ("Магадлалын түгээмэл алдааг таньж засах.", "Recognise and correct common mistakes with probability."),
         ("Нийт үр дүн зөв үү? Үр дүнгүүд адил боломжтой юу?", "Is the total right? Are the outcomes equally likely?"))


@G.kind("find-the-mistake", 1, [(3, 5), (4, 7), (2, 9)])
def _(r, b):
    n = r + b
    return P(f"Уутанд ${r}$ улаан, ${b}$ цэнхэр бөмбөг бий. Ану улаан бөмбөг гарах магадлалыг $\\frac{{{r}}}{{{b}}}$ гэж бичжээ. Алдааг засаж, зөв магадлалыг бичээрэй.", f"A bag holds ${r}$ red and ${b}$ blue balls. Anu wrote $\\frac{{{r}}}{{{b}}}$ for the probability of red. Correct the mistake and write the right probability.",
             m(Q(r, n)), ws((Q(b, n), "complement-given"), (Q(1, 2), "not-equally-likely"), (Q(1, n), "one-of-all")),
             (f"Ану цэнхэр бөмбөгийн тоонд хуваажээ. Нийт ${r} + {b} = {n}$ бөмбөгт хуваана: ${rat(Q(r, n))}$.", f"Anu divided by the number of blue balls. Divide by all ${r} + {b} = {n}$ balls: ${rat(Q(r, n))}$."),
             ("Хуваарьт ямар тоо байх ёстой вэ?", "Which number belongs in the denominator?"), [eq(f"{r}/({r}+{b})", Q(r, n))])


@G.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    st = [("Хоёр зоос шидэв. Дорж: «$0$, $1$, $2$ сүлдтэй тал гэсэн гурван үр дүн бий, тиймээс яг нэг сүлдтэй тал буух магадлал $\\frac{1}{3}$». Зөв магадлалыг олоорой.", "Two coins are tossed. Dorj says: “There are three outcomes, $0$, $1$ or $2$ heads, so the probability of exactly one head is $\\frac{1}{3}$.” Find the right probability."),
          ("Хоёр шоо шидэв. Дорж: «Нийлбэр $2$-оос $12$ хүртэл $11$ янз, тиймээс нийлбэр $12$ байх магадлал $\\frac{1}{11}$». Зөв магадлалыг олоорой.", "Two dice are rolled. Dorj says: “The sum can be any of $11$ numbers from $2$ to $12$, so the probability of $12$ is $\\frac{1}{11}$.” Find the right probability."),
          ("Уутанд $1$ алтан, $9$ хар бөмбөг бий. Дорж: «Алтан гарна эсвэл гарахгүй, тиймээс алтан гарах магадлал $\\frac{1}{2}$». Зөв магадлалыг олоорой.", "A bag holds $1$ gold and $9$ black balls. Dorj says: “I get gold or I do not, so the probability of gold is $\\frac{1}{2}$.” Find the right probability.")][i]
    v, bad, why, ch = [(Q(1, 2), ws((Q(1, 4), "order-ignored"), (Q(3, 4), "miscount"), (Q(1, 3), "not-equally-likely")), ("Адил боломжтой үр дүн дөрөв: хоёулаа сүлд, сүлд тоо, тоо сүлд, хоёулаа тоо. Таатай нь хоёр: $2 \\div 4 = \\frac{1}{2}$.", "There are four equally likely outcomes: both heads, heads tails, tails heads, both tails. Two are favourable: $2 \\div 4 = \\frac{1}{2}$."), "2/(2*2)"),
                       (Q(1, 36), ws((Q(1, 12), "added-stages"), (Q(1, 6), "one-stage"), (Q(1, 11), "not-equally-likely"), (Q(1, 18), "miscount")), ("Адил боломжтой $36$ үр дүн бий. Нийлбэр $12$ зөвхөн $6$ ба $6$ буухад гарна: $\\frac{1}{36}$.", "There are $36$ equally likely outcomes. Only $6$ and $6$ give $12$: $\\frac{1}{36}$."), "1/(6*6)"),
                       (Q(1, 10), ws((Q(1, 9), "part-to-part"), (Q(9, 10), "complement-given"), (Q(1, 2), "not-equally-likely")), ("Хоёр үр дүн адил боломжтой биш. $10$ бөмбөгийн $1$ нь алтан: $\\frac{1}{10}$.", "The two outcomes are not equally likely. $1$ of $10$ balls is gold: $\\frac{1}{10}$."), "1/(1+9)")][i]
    return P(*st, m(v), bad, why, ("Доржийн тоолсон үр дүнгүүд адил боломжтой юу?", "Are the outcomes that Dorj counted equally likely?"), [eq(ch, v)])


@G.kind("find-the-mistake", 2, [("coin", "6", Q(1, 2), Q(1, 6)), ("spin", "R", Q(1, 4), Q(1, 2)), ("die", "e", Q(1, 6), Q(1, 2))])
def _(w, _x, p, q):
    st = {"coin": ("Зоос, шоо хоёрыг шидэв. Номин сүлдтэй тал ба $6$ хамт буух магадлалыг", "A coin and a die are thrown. For heads and a $6$ Nomin wrote"),
          "spin": ("Дөрвөн тэнцүү хэсгийн нэг нь улаан эргэгчийг эргүүлж, зоос шидэв. Номин улаан ба сүлдтэй тал хамт гарах магадлалыг", "A spinner has four equal sectors and one is red. It is spun and a coin is tossed. For red and heads Nomin wrote"),
          "die": ("Улаан, цэнхэр хоёр шоо шидэв. Номин улаан шоонд $1$, цэнхэр шоонд тэгш тоо буух магадлалыг", "A red die and a blue die are rolled. For $1$ on the red die and an even number on the blue die Nomin wrote")}[w]
    return P(f"{st[0]} ${rat(p)} + {rat(q)} = {rat(p + q)}$ гэж бодов. Алдааг засаж, зөв магадлалыг олоорой.", f"{st[1]} ${rat(p)} + {rat(q)} = {rat(p + q)}$. Correct the mistake and find the right probability.",
             m(p * q), ws((p, "one-stage"), (q, "one-stage"), (p + q, "added-stages"), (abs(q - p), "wrong-operation")),
             (f"Хоёулаа болох ёстой тул нэмэх биш, үржүүлнэ: ${rat(p)} \\cdot {rat(q)} = {rat(p * q)}$.", f"Both must happen, so multiply instead of adding: ${rat(p)} \\cdot {rat(q)} = {rat(p * q)}$."),
             ("Хоёулаа болох магадлал нэгнийхээс нь их байж болох уу?", "Can both happening be more likely than one of them alone?"), [eq(f"({p})*({q})", p * q), f"{p * q} < {min(p, q)}"])


@G.kind("find-the-mistake", 2, [(3, 9), (5, 8), (6, 10)])
def _(r, n):
    a = Q(r, n)
    v = Q(r * (r - 1), n * (n - 1))
    F_ = f"\\frac{{{r}}}{{{n}}}"
    return P(f"Хайрцагт ${n}$ чихэр байгаагийн ${r}$ нь шоколадтай. Билгүүн харалгүй хоёр чихэр дараалан авч идэв. Хоёулаа шоколадтай байх магадлалыг ${F_} \\cdot {F_}$ гэж бодсон нь буруу. Зөв магадлалыг олоорой.", f"${r}$ of the ${n}$ sweets in a box are chocolates. Bilguun takes two sweets without looking, one after the other, and eats them. The probability that both are chocolates is not ${F_} \\cdot {F_}$. Find the right probability.",
             m(v), ws((a * a, "not-updated", ("Нэг чихэр идсэний дараа чихэр нэгээр цөөрнө.", "After one sweet is eaten there is one fewer.")), (a, "one-stage"), (Q(r * (r - 1), n * n), "not-updated", ("Нэг чихэр идсэний дараа чихэр нэгээр цөөрнө.", "After one sweet is eaten there is one fewer.")), (Q(r - 1, n - 1), "one-stage"), (Q(1, n), "one-of-all")),
             (f"Эхний чихрийг идсэний дараа ${n - 1}$ чихэр, ${r - 1}$ шоколадтай нь үлдэнэ: ${F_} \\cdot \\frac{{{r - 1}}}{{{n - 1}}} = {rat(v)}$.", f"After the first sweet is eaten ${n - 1}$ are left, ${r - 1}$ of them chocolates: ${F_} \\cdot \\frac{{{r - 1}}}{{{n - 1}}} = {rat(v)}$."),
             ("Идсэн чихэр хайрцагт буцаж орох уу?", "Does an eaten sweet go back into the box?"), [eq(f"({r}/{n})*(({r}-1)/({n}-1))", v)])


@G.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    st = [("Шударга зоосыг таван удаа шидэхэд бүгд сүлдтэй талаараа буув. Марал: «Одоо тоотой тал буух магадлал илүү их». Дараагийн шидэлтэд тоотой тал буух магадлал үнэндээ хэд вэ?", "A fair coin landed heads five times in a row. Maral says: “Now tails is more likely.” What is the probability of tails on the next toss really?"),
          ("Шоог арван удаа шидэхэд $6$ нэг ч буугаагүй. Марал: «Одоо $6$ буух магадлал их болсон». Дараагийн шидэлтэд $6$ буух магадлал үнэндээ хэд вэ?", "A die was rolled ten times without a $6$. Maral says: “Now a $6$ is more likely.” What is the probability of a $6$ on the next roll really?"),
          ("Дөрвөн тэнцүү хэсгийн нэг нь улаан эргэгч гурван удаа дараалан улаан дээр зогсов. Марал: «Улаан дахин гарах нь бараг боломжгүй». Дараагийн удаад улаан гарах магадлал үнэндээ хэд вэ?", "A spinner has four equal sectors and one is red. It stopped on red three times in a row. Maral says: “Red is almost impossible now.” What is the probability of red on the next spin really?")][i]
    n = (2, 6, 4)[i]
    t = (6, 11, 4)[i]
    mem = ("Зоос, шоо, эргэгч өмнөх үр дүнг санадаггүй.", "A coin, a die or a spinner does not remember earlier results.")
    return P(*st, m(Q(1, n)), [(m(Q(1, n ** (2 if n > 2 else 6))), "added-stages", ("Энэ нь хэд хэдэн үр дүн дараалан гарах магадлал. Энд зөвхөн дараагийнх нь асуугдсан.", "That is the probability of several results in a row. Only the next one is asked.")), (m(Q(t - 1, t)), "wrong-reason", mem), (m(Q(1, t + 1)), "wrong-reason", mem)],
             (f"Туршилт бүр хараат бус. Дараагийн удаад ч ${n}$ адил боломжтой үр дүнгийн $1$ нь таатай: ${rat(Q(1, n))}$.", f"Each trial is independent. Next time $1$ of ${n}$ equally likely outcomes is favourable again: ${rat(Q(1, n))}$."),
             mem, [eq(f"1/{n}", Q(1, n))])


@G.kind("find-the-mistake", 3, [("e", 3), ("o", 2), ("p", 3)])
def _(w, k):
    nm, t = {"e": (("Тэгш тоо", "an even number"), lambda v: v % 2 == 0), "o": (("Сондгой тоо", "an odd number"), lambda v: v % 2 == 1), "p": (("Анхны тоо", "a prime number"), lambda v: v in (2, 3, 5))}[w]
    a = [v for v in range(1, 7) if t(v)]
    b = [v for v in range(1, 7) if v > k]
    u = sorted(set(a) | set(b))
    s = len(a) + len(b)
    c = [f"${v}$" for v in a if v in b]
    both = (" ба ".join(c), f"The number {c[0]} satisfies both conditions and was" if len(c) == 1 else f"The numbers {' and '.join(c)} satisfy both conditions and were")
    return P(f"Шоо шидэв. {nm[0]} эсвэл {W(k, 'abl')} их тоо буух магадлалыг Мөнхөө $\\frac{{{len(a)}}}{{6}} + \\frac{{{len(b)}}}{{6}} = {rat(Q(s, 6))}$ гэж бодов. Алдааг засаж, зөв магадлалыг олоорой.", f"A die is rolled. For {nm[1]} or a number greater than ${k}$ Munkhuu wrote $\\frac{{{len(a)}}}{{6}} + \\frac{{{len(b)}}}{{6}} = {rat(Q(s, 6))}$. Correct the mistake and find the right probability.",
             m(Q(len(u), 6)), ws((Q(s, 6), "overlap"), (Q(s - len(u), 6), "other-event", ("Энэ нь хоёр нөхцөлийг зэрэг хангах тоонуудынх.", "That is for numbers that satisfy both conditions.")), (Q(len(a) * len(b), 36), "wrong-operation", ("«Эсвэл» гэсэн үед хоёр магадлалыг үржүүлэхгүй. Таатай тоонуудыг тоолоорой.", "With “or” the two probabilities are not multiplied. Count the favourable numbers.")), (Q(1, 2), "one-stage")),
             (f"{both[0]} нь хоёр нөхцөлийг зэрэг хангах тул давхар тоологджээ. Таатай тоонууд: {lst(u)}. Магадлал нь ${rat(Q(len(u), 6))}$.", f"{both[1]} counted twice. The favourable numbers are {lst(u)}. The probability is ${rat(Q(len(u), 6))}$."),
             ("Таатай тоонуудыг нэг нэгээр нь бичээрэй.", "Write out the favourable numbers one by one."), [eq(f"({'+'.join(str(int(t(v) or v > k)) for v in range(1, 7))})/6", Q(len(u), 6))])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Хэд хэдэн алхам хийнэ. Эхлээд бүх тохиолдлыг ялгана.", "These take several steps. Separate the cases first."),
         ("Гүйцээлт, үржвэр, тооллого, загварчлалыг хослуулах.", "Combine complements, products, counting and simulation."),
         ("Шууд тоолоход хэцүү бол эсрэг үзэгдлийг бодоорой.", "If counting directly is hard, use the opposite event."))


@H.kind("multi-step", 3, [(Q(3, 4), Q(2, 3)), (Q(1, 2), Q(3, 5)), (Q(4, 5), Q(1, 4))])
def _(p, q):
    a, b = p * (1 - q), (1 - p) * q
    v = a + b
    return P(f"Бат бодлогыг зөв бодох магадлал ${rat(p)}$, Сарааных ${rat(q)}$. Тэд тус тусдаа бодно. Яг нэг нь зөв бодох магадлал хэд вэ?", f"Bat solves a problem correctly with probability ${rat(p)}$ and Saraa with probability ${rat(q)}$. They work separately. What is the probability that exactly one of them is right?",
             m(v), ws((p * q, "other-event", ("Энэ нь хоёулаа зөв бодох магадлал.", "That is the probability that both are right.")), (a, "one-stage", ("Зөвхөн Бат зөв бодох тохиолдлыг тооцжээ.", "This covers only the case where Bat is right.")), (b, "one-stage", ("Зөвхөн Сараа зөв бодох тохиолдлыг тооцжээ.", "This covers only the case where Saraa is right.")), (1 - p * q, "complement-given", ("Энэ нь хоёулаа зөв бодохоос бусад бүх тохиолдлын магадлал. Хоёулаа буруу бодох тохиолдлыг хасаарай.", "That is the probability of everything except both being right. Take away the case where both are wrong."))),
             (f"Зөвхөн Бат: ${rat(p)} \\cdot {rat(1 - q)} = {rat(a)}$. Зөвхөн Сараа: ${rat(1 - p)} \\cdot {rat(q)} = {rat(b)}$. Нийлбэр нь ${rat(v)}$.", f"Only Bat: ${rat(p)} \\cdot {rat(1 - q)} = {rat(a)}$. Only Saraa: ${rat(1 - p)} \\cdot {rat(q)} = {rat(b)}$. Together ${rat(v)}$."),
             ("Хоёр тохиолдол бий: нэг нь зөв, нөгөө нь буруу.", "There are two cases: one is right and the other wrong."), [eq(f"1 - ({p})*({q}) - (1-{p})*(1-{q})", v)])


@H.kind("multi-step", 3, [(6, 2, 0), (4, 2, 1), (2, 4, 2)])
def _(d, n, i):
    st = [("Шоог хоёр удаа шидэв. Дор хаяж нэг удаа $6$ буух магадлал хэд вэ?", "A die is rolled twice. What is the probability of at least one $6$?"),
          ("Дөрвөн тэнцүү хэсгийн нэг нь улаан эргэгчийг хоёр удаа эргүүлэв. Дор хаяж нэг удаа улаан гарах магадлал хэд вэ?", "A spinner has four equal sectors and one is red. It is spun twice. What is the probability of red at least once?"),
          ("Зоосыг дөрвөн удаа шидэв. Дор хаяж нэг удаа сүлдтэй тал буух магадлал хэд вэ?", "A coin is tossed four times. What is the probability of at least one head?")][i]
    none = Q(d - 1, d) ** n
    pw = " \\cdot ".join([rat(Q(d - 1, d))] * n)
    return P(*st, m(1 - none), ws((none, "complement-given", ("Энэ нь нэг ч удаа гарахгүй байх магадлал.", "That is the probability that it never happens.")), (Q(1, d) ** n, "other-event", ("Энэ нь бүх удаад гарах магадлал.", "That is the probability that it happens every time.")), (Q(n, d) if n < d else Q(1, 2), "added-stages" if n < d else "one-stage"), (1 - Q(1, d) ** n, "other-event"), (1 - none - Q(1, d) ** n, "miscount")),
             (f"Нэг ч гарахгүй байх магадлал ${pw} = {rat(none)}$. $1 - {rat(none)} = {rat(1 - none)}$.", f"The probability that it never happens is ${pw} = {rat(none)}$. $1 - {rat(none)} = {rat(1 - none)}$."),
             ("Нэг ч удаа гарахгүй байх магадлалаас эхлээрэй.", "Start with the probability that it never happens."), [eq(f"1 - (1 - 1/{d})**{n}", 1 - none)])


@H.kind("modelling", 2, [(35, 0), (12, 1), (80, 2)])
def _(p, i):
    st = [("Тоглогч торгуулийн шидэлтийн $35\\%$-ийг оруулдаг.", "A player scores on $35\\%$ of free throws."), ("Автобус хоцрох магадлал $12\\%$.", "A bus is late with probability $12\\%$."), ("Тарьсан мод ургах магадлал $80\\%$.", "A planted tree grows with probability $80\\%$.")][i]
    s = f"{p - 1:02d}"
    return P(f"{st[0]} Үүнийг $00$-ээс $99$ хүртэлх санамсаргүй тоогоор загварчилна. $00$-ээс эхлээд хэд хүртэлх тоо энэ үзэгдлийг төлөөлөх вэ?", f"{st[1]} To simulate this you use random numbers from $00$ to $99$. The numbers from $00$ up to which number should stand for this event?",
             f"${s}$", [(f"${p}$", "miscount", (f"$00$-ийг мөн тоолвол энэ нь ${p + 1}$ тоо болно.", f"Counting $00$ as well, that is ${p + 1}$ numbers.")), (f"${99 - p}$", "complement-given", ("Энэ нь эсрэг үзэгдэлд тохирох хариу.", "That answer fits the opposite event.")), (f"${p + 1}$", "miscount"), ("$49$", "not-equally-likely")],
             (f"$100$ тооны ${p}$ нь хэрэгтэй. $00$-ээс ${s}$ хүртэл яг ${p}$ тоо бий.", f"You need ${p}$ of the $100$ numbers. From $00$ to ${s}$ there are exactly ${p}$ numbers."),
             ("$00$ ч бас нэг тоо гэдгийг санаарай.", "Remember that $00$ is a number too."), [eq(f"({int(s)} - 0 + 1)/100", Q(p, 100))])


SIM = [(3, 40, "381 042 975 126 830 719 264 503 698 157"), (5, 60, "472 918 305 687 159 240 896 531 764 083"), (2, 30, "150 824 936 217 408 571 062 395 849 713")]


@H.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    top, p, s = SIM[i]
    gs = s.split()
    hits = [g for g in gs if sum(int(c) <= top for c in g) >= 2]
    k, one = len(hits), sum(sum(int(c) <= top for c in g) == 1 for g in gs)
    tb = table([f"${g}$" for g in gs[:5]], [[f"${g}$" for g in gs[5:]]])
    return P(f"Харваач байг ${p}\\%$ магадлалтай онодог. $0$-ээс ${top}$ хүртэлх цифр оносныг, бусад нь алдсаныг заана. Гурван харвалтыг арван удаа загварчилжээ. Гурваас дор хаяж хоёр онох магадлалыг үнэлээрэй.{tb}", f"An archer hits the target with probability ${p}\\%$. Digits from $0$ to ${top}$ mean a hit and the others a miss. Three shots were simulated ten times. Estimate the probability of at least two hits in three.{tb}",
             m(Q(k, 10)), ws((Q(p, 100), "one-stage", ("Энэ нь нэг сум онох магадлал.", "That is the probability for one shot.")), (Q(10 - k, 10), "complement-given"), (Q(one, 10), "other-event", ("Энэ нь яг нэг онох тохиолдол.", "That is exactly one hit.")), (Q(k + 1, 10), "miscount"), (Q(k - 1, 10), "miscount"), (Q(k + 2, 10), "miscount")),
             (f"Дор хаяж хоёр оносон загварчлал: {lst(hits)}. Нийт $10$-ын ${k}$ нь: ${rat(Q(k, 10))}$.", f"The runs with at least two hits are {lst(hits)}. That is ${k}$ of $10$: ${rat(Q(k, 10))}$."),
             ("Гурван оронтой тоо бүрд онолтыг заасан хэдэн цифр байна вэ?", "How many digits in each group mean a hit?"), [eq(f"({'+'.join('floor((' + '+'.join(str(int(int(c) <= top)) for c in g) + ')/2)' for g in gs)})/10", Q(k, 10))])


@H.kind("reverse", 3, [(4, 12, Q(1, 2)), (5, 20, Q(2, 5)), (2, 10, Q(1, 3))])
def _(r, n, p):
    k = (p * n - r) / (1 - p)
    assert k.q == 1 and k > 0
    return P(f"Уутан дахь ${n}$ бөмбөгийн ${r}$ нь улаан. Улаан бөмбөг гарах магадлалыг ${rat(p)}$ болгохын тулд хэдэн улаан бөмбөг нэмж хийх вэ?", f"${r}$ of the ${n}$ balls in a bag are red. How many red balls must be added to make the probability of red ${rat(p)}$?",
             m(k), ws((p * n - r, "not-updated", ("Нийт бөмбөгийн тоо ч бас нэмэгдэнэ.", "The total number of balls also grows.")), (p * n, "one-stage"), (n - 2 * r, "arith"), (k + 1, "arith"), (k + r, "one-stage", ("Энэ нь улаан бөмбөгийн шинэ тоо.", "That is the new number of red balls.")))[0:5],
             (f"$\\frac{{{r} + x}}{{{n} + x}} = {rat(p)}$. $x = {k}$ үед ${r + k} \\div {n + k} = {rat(p)}$ болно.", f"$\\frac{{{r} + x}}{{{n} + x}} = {rat(p)}$. With $x = {k}$, ${r + k} \\div {n + k} = {rat(p)}$."),
             ("Улаан ба нийт бөмбөгийн тоо хоёулаа $x$-ээр өснө.", "Both the red balls and all the balls go up by $x$."), [eq(f"({r}+{k})/({n}+{k})", p)])


@H.kind("modelling", 2, [(20, 60, 24), (15, 50, 20), (24, 80, 30)])
def _(b, n, k):
    v = b * k // n
    return P(f"Уутанд ${b}$ бөмбөг бий, өнгө нь мэдэгдэхгүй. Нэг бөмбөг авч, өнгийг нь тэмдэглээд буцааж хийх үйлдлийг ${n}$ удаа давтахад ${k}$ удаа улаан гарав. Уутанд хэдэн улаан бөмбөг байгааг үнэлээрэй.", f"A bag holds ${b}$ balls of unknown colours. A ball is taken, its colour is noted and it is put back. In ${n}$ trials red came up ${k}$ times. Estimate how many balls in the bag are red.",
             f"${v}$", [(f"${b - v}$", "complement-given", ("Энэ нь улаан биш бөмбөгийн тоо.", "That is the number of balls that are not red.")), (f"${k}$", "one-stage", ("Энэ нь улаан гарсан тоо. Уутанд ердөө " + f"${b}$ бөмбөг бий.", "That is how often red came up. There are only " + f"${b}$ balls.")), (f"${n // b}$", "wrong-operation"), (f"${b // 2}$", "not-equally-likely")],
             (f"Туршилтын магадлал ${k} \\div {n} = {rat(Q(k, n))}$. ${rat(Q(k, n))} \\cdot {b} = {v}$.", f"The experimental probability is ${k} \\div {n} = {rat(Q(k, n))}$. ${rat(Q(k, n))} \\cdot {b} = {v}$."),
             ("Улаан гарах туршилтын магадлалыг олоорой.", "Find the experimental probability of red."), [eq(f"{k}/{n}*{b}", v)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Хэд хэдэн алхам шаардана.", "Stretch problems that take several steps."),
         ("Магадлалын талаар мэддэгээ шинэ нөхцөлд ашиглах.", "Use what you know about probability in a new setting."),
         ("Мэдэхгүй тоогоо туршиж эсвэл үсгээр тэмдэглэж олоорой.", "Try values for the unknown or give it a letter."))


@X.kind("reverse", 5, [(3,), (4,), (5,)])
def _(r):
    p = Q(r - 1, r + 1)
    return P(f"Уутанд нэг цагаан, хэд хэдэн улаан бөмбөг бий. Хоёр бөмбөгийг буцааж хийлгүй авахад хоёулаа улаан байх магадлал ${rat(p)}$. Уутанд хэдэн улаан бөмбөг байна вэ?", f"A bag holds one white ball and some red balls. Two balls are taken without putting any back. The probability that both are red is ${rat(p)}$. How many red balls are in the bag?",
             f"${r}$", [(f"${r + 1}$", "one-stage", ("Энэ нь нийт бөмбөгийн тоо.", "That is the number of all the balls.")), (f"${r - 1}$", "arith"), (f"${r + 2}$", "arith")],
             (f"Улаан $r$ бол $\\frac{{r}}{{r + 1}} \\cdot \\frac{{r - 1}}{{r}} = \\frac{{r - 1}}{{r + 1}}$. $r = {r}$ үед ${rat(p)}$ гарна.", f"With $r$ red balls, $\\frac{{r}}{{r + 1}} \\cdot \\frac{{r - 1}}{{r}} = \\frac{{r - 1}}{{r + 1}}$. When $r = {r}$ this is ${rat(p)}$."),
             ("Улаан бөмбөгийг $2$, $3$, $4$ гэж туршиж үзээрэй.", "Try $2$, $3$, $4$ red balls."), [eq(f"({r}/{r + 1})*({r - 1}/{r})", p)])


@X.kind("compare", 5, [("p",), ("d",), ("t",)])
def _(w):
    c, t = {"p": (("үржвэр тэгш бол", "the product is even"), lambda a, b: a * b % 2 == 0), "d": (("хоёр тоо өөр бол", "the two numbers are different"), lambda a, b: a != b), "t": (("нийлбэр $3$-т хуваагдахгүй бол", "the sum is not a multiple of $3$"), lambda a, b: (a + b) % 3 != 0)}[w]
    k = sum(t(*q) for q in DICE)
    v = Q(k, 36 - k)
    assert v.q == 1
    return P(f"Хоёр шоо шидэхэд {c[0]} Ану $1$ оноо, бусад үед Бат $x$ оноо авна. Тоглоом хоёуланд нь адил ашигтай байхын тулд $x$ хэд байх ёстой вэ?", f"Two dice are rolled. If {c[1]}, Anu gets $1$ point; otherwise Bat gets $x$ points. What must $x$ be for the game to be fair?",
             m(v), [("$1$", "not-equally-likely", ("Хоёр хүний оноо авах магадлал тэнцүү биш.", "The two players do not score equally often.")), (m(Q(1, v)), "part-to-part", ("Харьцааг урвуу авчээ.", "The ratio is upside down.")), (m(v + 1), "arith"), (m(36 - k), "one-stage", ("Энэ нь Бат оноо авах үр дүнгийн тоо.", "That is the number of outcomes where Bat scores."))],
             (f"$36$ үр дүнгийн ${k}$-д Ану, ${36 - k}$-д Бат оноо авна. ${k} \\cdot 1 = {36 - k} \\cdot x$, $x = {v}$.".replace(f"${k}$-д", f"{W(k, 'dat')}").replace(f"${36 - k}$-д", f"{W(36 - k, 'dat')}"), f"Of $36$ outcomes ${k}$ give Anu a point and ${36 - k}$ give Bat points. ${k} \\cdot 1 = {36 - k} \\cdot x$, so $x = {v}$."),
             ("$36$ үр дүнгийн хэдэд нь Ану оноо авах вэ?", "In how many of the $36$ outcomes does Anu score?"), [eq(f"({'+'.join(str(int(t(*q))) for q in DICE)})*1", f"(36-{k})*{v}")])


@X.kind("multi-step", 5, [(Q(2, 3),), (Q(3, 5),), (Q(3, 4),)])
def _(p):
    q = 1 - p
    two, three = p * p, 2 * p * p * q
    v = two + three
    return P(f"Хоёр баг эхлээд хоёр хожсон нь ялах хүртэл тоглоно. Тоглолт бүрд $A$ баг хожих магадлал ${rat(p)}$, тэнцээ гардаггүй. $A$ баг ялах магадлал хэд вэ?", f"Two teams play until one of them has won two games. Team $A$ wins each game with probability ${rat(p)}$ and there are no draws. What is the probability that team $A$ wins the match?",
             m(v), ws((two, "one-stage", ("Зөвхөн хоёр тоглолтоор ялах тохиолдлыг тооцжээ.", "This covers only a win in two games.")), (two + three / 2, "one-stage", ("Гурван тоглолтоор ялах хоёр зам бий.", "There are two ways to win in three games.")), (p, "one-stage", ("Энэ нь нэг тоглолтод хожих магадлал.", "That is the probability for a single game.")), (three, "one-stage")),
             (f"Хоёр тоглолтоор: ${rat(p)} \\cdot {rat(p)} = {rat(two)}$. Гурван тоглолтоор эхний хоёрын нэгд нь хожигдоно: $2 \\cdot {rat(p)} \\cdot {rat(q)} \\cdot {rat(p)} = {rat(three)}$. Нийлбэр нь ${rat(v)}$.", f"In two games: ${rat(p)} \\cdot {rat(p)} = {rat(two)}$. In three games one of the first two is lost: $2 \\cdot {rat(p)} \\cdot {rat(q)} \\cdot {rat(p)} = {rat(three)}$. Together ${rat(v)}$."),
             ("$A$ баг ялах бүх дарааллыг бичээрэй.", "Write out every order in which team $A$ can win."), [eq(f"({p})**3 + 3*({p})**2*(1-{p})", v)])


PARTS = [A, B, C, D, E, G_, G, H, X]
