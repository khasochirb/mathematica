# -*- coding: utf-8 -*-
"""Grade 6 · Percentages.

Skill: read a percent as hundredths, find a percent of a number, what percent
a part is, the percent change and the whole, and tell these questions apart.
What goes wrong: 5% written as 0.5, the discount given as the price, a part
divided by the other part, a change divided by the new value, the percent
taken of the part when the whole is unknown.
Can do it: says what stands for 100% in a story, a table or a drawing, solves
it in two or three steps and checks that the answer is sensible.
"""
from bank_kit import WHY, F, Part, W, big, plane, rat
from sympy import Rational as Q

from g6.ratios import D, Draw, P, q, rows

UNIT, PREFIX = "percentages", "g6-pc"
TITLE = ("Хувь", "Percentages")
BLURB = ("Хувь ба бутархай, тооны хувийг олох, хэдэн хувь болохыг олох, хямдрал ба нэмэгдэл, хувиар өсөх, буурах, бүхлийг олох.",
         "Percents and fractions, a percent of a number, what percent a part is, discounts and charges, increase and decrease, and finding the whole.")
MASTERY = {
    "skill": ("Юу нь $100\\%$ болохыг тогтоож, хэсэг, хувь, бүхэл, өөрчлөлтийг олно.",
              "Decide what stands for $100\\%$ and find a part, a percent, a whole or a change."),
    "mistakes": [
        ("$5\\%$-ийг $0.5$ гэж бичих.", "Writing $5\\%$ as $0.5$."),
        ("Хямдралын хэмжээг хямдарсан үнэ гэж бодох.", "Giving the discount as the new price."),
        ("Хэсгийг бүхэлд биш, нөгөө хэсэгт хуваах.", "Dividing a part by the other part instead of the whole."),
        ("Өөрчлөлтийг анхны биш, шинэ хэмжээнд хуваах.", "Dividing a change by the new amount instead of the original."),
        ("Бүхэл нь үл мэдэгдэх үед хэсгээс хувь авах.", "Taking the percent of the part when the whole is unknown."),
    ],
    "canDo": ("Өгүүлбэр, хүснэгт, зурагт юу нь $100\\%$ болохыг хэлж, хоёр, гурван алхамтай хувийн бодлогыг бодно.",
              "Say what is $100\\%$ in a story, a table or a drawing and solve a percent problem in two or three steps."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "forgot-to-divide": ("Нэгжид ногдох хэмжээг олоогүй байна.", "The amount for one was not found."),
    "not-simplest": ("Цааш хялбарчилж болно.", "It can be simplified further."),
    "one-part": ("Энэ нь нэг хэсгийн хэмжээ.", "That is the size of one part."),
    "one-step-only": ("Бодолт дутуу байна. Дараагийн алхмыг хийгээрэй.", "The work stops too early. One more step is needed."),
    "other-part": ("Энэ нь үлдсэн хэсэг.", "That is the other part."),
    "repeats-mistake": ("Энэ нь яг засах ёстой алдаа.", "That is the very mistake to correct."),
    "unit-conversion": ("Эхлээд хоёр хэмжээг ижил нэгжтэй болгоно.", "Write both amounts in the same unit first."),
    "upside-down": ("Хүртвэр, хуваарийг сольжээ.", "Top and bottom are swapped."),
    "decimal-shift": ("Хувийг аравтын бутархай болгохдоо $100$-д хуваана.", "To write a percent as a decimal, divide by $100$."),
    "rest-not-part": ("Энэ нь үлдсэн хэсэг.", "That is the part that is left."),
    "part-not-rest": ("Энэ нь зөвхөн өөрчлөгдсөн хэмжээ.", "That is only the amount of the change."),
    "divided-instead": ("Хуваах, үржүүлэх үйлдлийг сольжээ.", "Multiplying and dividing were swapped."),
    "wrong-base": ("Хувийг буруу хэмжээнээс авчээ.", "The percent was taken of the wrong amount."),
    "over-new-value": ("Шинэ хэмжээнд биш, анхны хэмжээнд хуваана.", "Divide by the original amount, not by the new one."),
    "difference-as-percent": ("Энэ нь тоо хэмжээ, хувь биш.", "That is an amount, not a percent."),
    "added-percents": ("Эдгээр хувь өөр өөр хэмжээнээс авагдсан тул шууд нэмж, хасаж болохгүй.", "These percents are of different amounts, so they cannot simply be added."),
    "over-other-part": ("Нөгөө хэсэгт биш, бүхэлд хуваана.", "Divide by the whole, not by the other part."),
    "percent-as-number": ("Хувийг тоо мэт нэмж, хасаж болохгүй.", "A percent cannot be added or subtracted like a plain number."),
    "wrong-label": ("Аль тоо өгөгдсөн, аль нь асуусан болохыг дахин уншаарай.", "Read again which numbers are given and which is asked for."),
})


# --- helpers ---------------------------------------------------------------
def pc(v):
    t = D(v)
    return None if t is None else f"{t}\\%"


def PC(v):
    return f"${pc(v)}$" if Q(v) > 0 and pc(v) else None


def PP(mn, en, v, wrong, why, hint, check, fig=None):
    """A problem whose answer is a percent: numbers among the wrong options are percents too."""
    v = Q(v)
    ws = [(w[0] if isinstance(w[0], (str, tuple)) or w[0] is None else PC(w[0]), *w[1:]) for w in wrong]
    ws += [(PC(v + 5), "arith"), (PC(v - 5), "arith"), (PC(v + 10), "arith")]
    return P(mn, en, PC(v), ws, why, hint, check, fig)


def cells(cols, nrows, n, name=None, by_row=False):
    """A grid of equal squares, the first n of them shaded (column by column, or row by row)."""
    d = Draw(170 if nrows > 5 else 120)
    for i in range(n):
        x, y = (i % cols, i // cols) if by_row else (i // nrows, i % nrows)
        for _ in range(3):
            d.box(x, nrows - 1 - y, 1, 1, fill=True, color="blue") if _ == 0 else d.obj.append(d.obj[-1])
    for x in range(cols + 1):
        d.line(x, 0, x, nrows, color="#8a94a6")
    for y in range(nrows + 1):
        d.line(0, y, cols, y, color="#8a94a6")
    return d.fig()


def bar(n, k, top=None, bottom=None):
    """A strip of n equal parts, k shaded; top = text over the whole strip, bottom = text under the shaded part."""
    d = Draw(100)
    u = 10 / n
    for i in range(n):
        d.box(i * u, 0, u, 1.1, fill=i < k, color="blue")
        if i < k:
            d.obj.append(d.obj[-1])
    for t, a, y, e in ((top, n, 1.5, 1), (bottom, k, -0.4, -1)):
        if t:
            d.line(0, y, a * u, y, t)
            for x in (0, a * u):
                d.line(x, y - 0.15, x, y + 0.15)
    return d.fig()


def tg(v):
    return f"${big(v)}$"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хувь, бутархай, аравтын бутархай", "Percents, fractions and decimals"),
         ("Хувь гэдэг нь зуугаас хэд болохыг заана.", "A percent says how many out of a hundred."),
         ("Хувийг зургаас унших, бутархай болон аравтын бутархай болгож бичих.", "Read a percent from a picture and write it as a fraction or a decimal."),
         ("Хуваарийг $100$ болгоод хүртвэрийг уншина.", "Make the denominator $100$ and read the numerator."))


@A.kind("figure", 1, [37, 64, 85])
def _(n):
    return PP("Квадратыг $100$ тэнцүү нүдэнд хуваажээ. Хэдэн хувь нь будагдсан бэ?", "The square is cut into $100$ equal cells. What percent of it is shaded?",
              n, [(100 - n, "rest-not-part"), (n // 10 + n % 10, "misread", ("Бүтэн багана бүр $10$ нүдтэй.", "Each full column has $10$ cells.")), (n + 10, "misread", ("Дүүрэн баганыг илүү тоолжээ.", "One full column too many was counted.")), (n % 10 * 10 + n // 10, "misread", ("Арав ба нэгжийн тоог сольжээ.", "Tens and ones are swapped."))],
              (f"Бүтэн ${n // 10}$ багана, дээр нь ${n % 10}$ нүд: ${n // 10} \\cdot 10 + {n % 10} = {n}$. Энэ нь ${n}\\%$.", f"${n // 10}$ full columns and ${n % 10}$ more cells: ${n // 10} \\cdot 10 + {n % 10} = {n}$. That is ${n}\\%$."),
              ("Эхлээд бүтэн баганыг арваар тоолоорой.", "Count the full columns in tens first."), [f"Eq(({n // 10}*10 + {n % 10})*100/(10*10), {n})"], fig=cells(10, 10, n))


@A.kind("figure", 1, [(5, 4, 7), (5, 5, 8), (10, 5, 23)])
def _(c, r, n):
    t = c * r
    v = Q(n * 100, t)
    return PP("Тэгш өнцөгтийг тэнцүү нүдэнд хуваажээ. Хэдэн хувь нь будагдсан бэ?", "The rectangle is cut into equal cells. What percent of it is shaded?",
              v, [(n, "difference-as-percent", ("Энэ нь будсан нүдний тоо, хувь биш.", "That is the number of shaded cells, not a percent.")), (100 - v, "rest-not-part"), (Q(n * 100, t - n), "over-other-part"), (v * 2 if v < 50 else v - 10, "arith")],
              (f"Нийт ${t}$ нүдний ${n}$ нь будагдсан: ${F(n, t)} = {F(D(v), 100)} = {pc(v)}$.", f"${n}$ of the ${t}$ cells are shaded: ${F(n, t)} = {F(D(v), 100)} = {pc(v)}$."), ("Нийт хэдэн нүд байна вэ?", "How many cells are there in all?"), [f"Eq(Rational({n},{c}*{r})*100, {q(v)})"], fig=cells(c, r, n))


@A.kind("direct", 1, [45, 36, 8])
def _(p):
    v = Q(p, 100)
    f = lambda a, b: f"${F(a, b)}$"
    half = next(k for k in (2, 5) if p % k == 0 and 100 % k == 0)
    return P(f"${p}\\%$-ийг үл хураагдах бутархайгаар бичээрэй.", f"Write ${p}\\%$ as a fraction in simplest form.",
             f(v.p, v.q), [(f(p, 100), "not-simplest"), (f(p // half, 100 // half), "not-simplest"), (f(*(lambda z: (z.p, z.q))(Q(p, 10))) if Q(p, 10).q > 1 else None, "decimal-shift"), (f(v.q - v.p, v.q), "rest-not-part"), (f(1, p), "upside-down", ("Хувь нь зууны хэсэг тул хуваарь нь $100$ байна.", "A percent is a part of a hundred, so the denominator is $100$."))],
             (f"${p}\\% = {F(p, 100)}$. ${100 // v.q}$-д хураавал ${F(v.p, v.q)}$.".replace(f"${100 // v.q}$-д", W(100 // v.q, "dat")), f"${p}\\% = {F(p, 100)}$. Dividing both by ${100 // v.q}$ gives ${F(v.p, v.q)}$."), ("Эхлээд хуваарь нь $100$ байх бутархай бичээрэй.", "First write a fraction with denominator $100$."), [f"Eq(Rational({p},100), Rational({v.p},{v.q}))", f"Eq(gcd({v.p},{v.q}), 1)"])


@A.kind("direct", 1, ["0.07", "0.6", "1.25"])
def _(s):
    v = Q(s) * 100
    return PP(f"${s}$ тоог хувиар бичээрэй.", f"Write ${s}$ as a percent.",
              v, [(v * 10, "decimal-shift", ("Аравтын бутархайг хувь болгохдоо $100$-гаар үржүүлнэ.", "To write a decimal as a percent, multiply by $100$.")), (v / 10, "decimal-shift", ("Аравтын бутархайг хувь болгохдоо $100$-гаар үржүүлнэ.", "To write a decimal as a percent, multiply by $100$.")), (Q(s), "decimal-shift", ("Аравтын бутархайг хувь болгохдоо $100$-гаар үржүүлнэ.", "To write a decimal as a percent, multiply by $100$."))],
              f"${s} \\cdot 100 = {D(v)}$, ${s} = {pc(v)}$.", (f"${s}$ нь зууны хэдэн хэсэг вэ?", f"How many hundredths is ${s}$?"), [f"Eq({q(Q(s))}*100, {q(v)})"])


@A.kind("compare", 2, [(("\\frac{3}{5}", "58\\%", "0.565"), (60, 58, "56.5")), (("\\frac{3}{8}", "0.4", "38\\%"), ("37.5", 40, 38)), (("72\\%", "0.7", "\\frac{3}{4}"), (72, 70, 75))])
def _(ts, vs):
    vs = [Q(v) for v in vs]
    o = sorted(range(3), key=lambda i: -vs[i])
    s = ", ".join(f"${t}$" for t in ts)
    fr = next(i for i in range(3) if "frac" in ts[i])
    a, b = ts[fr][6], ts[fr][9]
    dc = next(i for i in range(3) if ts[i][0] == "0")
    again = ("Гурвууланг нь хувиар бичээд дахин жишээрэй. Үүнээс их нь бий.", "Write all three as percents and compare again. One is larger.")
    return PP(f"{s} тоонуудаас хамгийн ихийг нь олж, хувиар бичээрэй.", f"Find the largest of {s} and write it as a percent.",
              vs[o[0]], [(vs[o[1]], "wrong-choice", again), (vs[o[2]], "wrong-choice", again), (vs[o[0]] / 10, "decimal-shift", ("Хувь болгохдоо $100$-гаар үржүүлнэ.", "To get a percent, multiply by $100$."))],
              (f"${ts[fr]} = {pc(vs[fr])}$, ${ts[dc]} = {pc(vs[dc])}$. Хамгийн их нь ${pc(vs[o[0]])}$.", f"${ts[fr]} = {pc(vs[fr])}$ and ${ts[dc]} = {pc(vs[dc])}$. The largest is ${pc(vs[o[0]])}$."),
              ("Гурвууланг нь хувиар бичээд жишээрэй.", "Write all three as percents, then compare."), [f"Eq(Max(Rational({a},{b})*100, {q(vs[dc])}, {q(vs[3 - fr - dc])}), {q(vs[o[0]])})", f"Eq({q(Q(ts[dc]))}*100, {q(vs[dc])})"])


@A.kind("multi-step", 2, [(35, 2, 5), (40, 1, 4), (28, 3, 10)])
def _(p, a, b):
    u = Q(a * 100, b)
    v = 100 - p - u
    return PP(f"Талбайн ${p}\\%$-д төмс, ${F(a, b)}$-д лууван, үлдсэнд нь байцаа тарьжээ. Байцаа талбайн хэдэн хувийг эзлэх вэ?", f"${p}\\%$ of a field is potatoes, ${F(a, b)}$ of it is carrots and the rest is cabbage. What percent of the field is cabbage?",
              v, [(p + u, "rest-not-part", ("Энэ нь төмс, лууван хоёрын эзлэх хувь.", "That is potatoes and carrots together.")), (u, "one-step-only", ("Энэ нь луувангийн эзлэх хувь.", "That is the carrots.")), (100 - p, "one-step-only", ("Лууванг хасаагүй байна.", "The carrots were not taken away.")), (100 - p - 10 * a, "arith")],
              (f"${F(a, b)} = {pc(u)}$. $100\\% - {p}\\% - {pc(u)} = {pc(v)}$.",) * 2, ("Бутархайг хувь болгоорой. Бүх талбай $100\\%$.", "Turn the fraction into a percent. The whole field is $100\\%$."), [f"Eq(100 - {p} - Rational({a},{b})*100, {q(v)})"])


@A.kind("figure", 2, [(5, 4, 7, 60), (5, 5, 9, 80), (10, 4, 14, 45)])
def _(c, r, n, p):
    t = c * r
    g = t * p // 100
    v = g - n
    return P(f"Зургийн ${p}\\%$ нь будагдсан байхын тулд дахин хэдэн нүд будах вэ?", f"How many more cells must be shaded so that ${p}\\%$ of the picture is shaded?",
             v, [(g, "one-step-only", ("Энэ нь будагдсан байх бүх нүд. Аль хэдийн будсаныг хасна.", "That is all the cells that should be shaded. Take away those already shaded.")), (t - n, "rest-not-part"), (abs(p - n), "percent-as-number"), (t - g, "rest-not-part")],
             (f"${t}$ нүдний ${p}\\%$ нь ${D(Q(p, 100))} \\cdot {t} = {g}$. ${g} - {n} = {v}$.", f"${p}\\%$ of ${t}$ cells is ${D(Q(p, 100))} \\cdot {t} = {g}$. ${g} - {n} = {v}$."), (f"Нийт нүдний ${p}\\%$ хэд вэ?", f"How many cells are ${p}\\%$ of all?"), [f"Eq(Rational({n}+{v},{c}*{r})*100, {p})"], fig=cells(c, r, n))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тооны хувийг олох", "A percent of a number"),
         ("$10\\%$, $25\\%$, $50\\%$-ийг эхлээд цээжээр олж үзээрэй.", "Try finding $10\\%$, $25\\%$ or $50\\%$ in your head first."),
         ("Тооны хувийг бутархай, аравтын бутархай эсвэл жишиг хувиар олох.", "Find a percent of a number with a fraction, a decimal or a known percent."),
         ("Хувийг аравтын бутархай болгоод тоогоор үржүүлнэ.", "Write the percent as a decimal and multiply by the number."))


@B.kind("direct", 1, [(25, 84), (60, 35), (5, 180)])
def _(p, n):
    v = Q(p * n, 100)
    return P(f"{W(n, 'gen')} ${p}\\%$-ийг олоорой.", f"Find ${p}\\%$ of ${n}$.",
             v, [(n - v, "rest-not-part"), (v * 10, "decimal-shift"), (n - p, "percent-as-number"), (Q(n, p), "divided-instead"), (v * 2, "arith")],
             f"${p}\\% = {D(Q(p, 100))}$. ${D(Q(p, 100))} \\cdot {n} = {D(v)}$.", ("$10\\%$ эсвэл $25\\%$ нь хэд болохыг эхлээд бодоорой.", "First think what $10\\%$ or $25\\%$ is."), [f"Eq(Rational({p},100)*{n}, {q(v)})"])


@B.kind("reverse", 2, [(10, 8, 35), (20, 14, 70), (5, 6, 45)])
def _(a, x, b):
    v = Q(x * b, a)
    return P(f"Нэг тооны ${a}\\%$ нь ${x}$. Мөн тэр тооны ${b}\\%$ нь хэд вэ?", f"${a}\\%$ of a number is ${x}$. What is ${b}\\%$ of the same number?",
             v, [(x + b - a, "added-instead", ("Хувь хэд дахин ихэссэн бол утга мөн тэд дахин ихэснэ.", "The value grows as many times as the percent.")), (Q(x * 100, a), "one-step-only", ("Энэ нь тоо өөрөө, өөрөөр хэлбэл $100\\%$.", "That is the number itself, which is $100\\%$.")), (Q(x * b, 100), "wrong-base", (f"Хувийг {W(x, 'abl')} биш, тухайн тооноос авна.", f"The percent is of the number, not of ${x}$.")), (x * b, "forgot-to-divide")],
             (f"${b} \\div {a} = {D(Q(b, a))}$. ${x} \\cdot {D(Q(b, a))} = {D(v)}$.",) * 2, (f"${b}\\%$ нь ${a}\\%$-иас хэд дахин их вэ?", f"How many times ${a}\\%$ is ${b}\\%$?"), [f"Eq({q(Q(x * 100, a))}*Rational({a},100), {x})", f"Eq({q(Q(x * 100, a))}*Rational({b},100), {q(v)})"])


@B.kind("figure", 1, [(10, 3, 250, "кг", "kg"), (5, 4, 90, "м", "m"), (4, 3, 68, "л", "l")])
def _(n, k, t, u, ue):
    v = Q(t * k, n)
    return P(f"Зурвасыг тэнцүү хэсгүүдэд хуваажээ. Бүтэн зурвас ${t}$ {u} гэж үзвэл будсан хэсэг нь хэдэн {u} вэ?", f"The strip is cut into equal parts. The whole strip stands for ${t}$ {ue}. How many {ue} does the shaded part stand for?",
             v, [(t - v, "rest-not-part"), (Q(t, n), "one-part"), (Q(t, k), "over-other-part", ("Бүтэн зурвасын хэсгийн тоонд хуваана.", "Divide by the number of parts in the whole strip.")), (v * 2, "arith")],
             (f"Будсан нь ${F(k, n)} = {pc(Q(k * 100, n))}$. ${D(Q(k, n))} \\cdot {t} = {D(v)}$ {u}.", f"The shaded part is ${F(k, n)} = {pc(Q(k * 100, n))}$. ${D(Q(k, n))} \\cdot {t} = {D(v)}$ {ue}."), ("Нэг хэсэг нь хэд вэ?", "How much is one part?"), [f"Eq(Rational({k},{n})*{t}, {q(v)})"], fig=bar(n, k, top=f"{t} {u}") if u == ue else (bar(n, k, top=f"{t} {u}"), bar(n, k, top=f"{t} {ue}")))


@B.kind("explain", 2, [(36, 25), (84, 50), (48, 75)])
def _(p, n):
    v = Q(p * n, 100)
    return PP(f"{W(n, 'gen')} ${p}\\%$ нь {W(p, 'gen')} хэдэн хувьтай тэнцүү вэ?", f"${p}\\%$ of ${n}$ is equal to what percent of ${p}$?",
              n, [(100 - n if n != 50 else 40, "rest-not-part" if n != 50 else "arith"), (p, "wrong-base", (f"{W(p, 'gen')} ${p}\\%$ өөр тоо гарна.", f"${p}\\%$ of ${p}$ is a different number.")), (v, "difference-as-percent"), (n + p if n + p < 100 else n + 10, "arith")],
              (f"${F(p, 100)} \\cdot {n} = {F(n, 100)} \\cdot {p} = {D(v)}$. Үржигдэхүүний байр солигдоход үржвэр өөрчлөгдөхгүй.", f"${F(p, 100)} \\cdot {n} = {F(n, 100)} \\cdot {p} = {D(v)}$. Swapping the factors does not change the product."), ("Хувийг $100$ хуваарьтай бутархайгаар бичээд үржвэрийг хараарай.", "Write the percent over $100$ and look at the product."), [f"Eq(Rational({p},100)*{n}, Rational({n},100)*{p})"])


SPORT = [("Сагсан бөмбөг", "Basketball"), ("Хөл бөмбөг", "Football"), ("Волейбол", "Volleyball"), ("Теннис", "Tennis")]


@B.kind("figure", 2, [(80, (35, 30, 10)), (60, (25, 35, 20)), (120, (45, 15, 10))])
def _(n, ps):
    r = 100 - sum(ps)
    v = Q(n * r, 100)
    t = rows([("Спорт", "Sport"), ("Хувь", "Percent")], [[SPORT[i], f"${ps[i]}\\%$" if i < 3 else "$\\square$"] for i in range(4)])
    return P(f"${n}$ сурагч тус бүр дуртай нэг спортоо нэрлэв. Теннисийг хэдэн сурагч нэрлэсэн бэ?{t[0]}", f"Each of ${n}$ pupils named one favourite sport. How many named tennis?{t[1]}",
             v, [(r, "difference-as-percent", ("Энэ нь хувь, сурагчдын тоо биш.", "That is a percent, not a number of pupils.")), (n - v, "rest-not-part"), (Q(n * ps[2], 100), "misread", ("Энэ нь волейболыг нэрлэсэн сурагчид.", "That is the number for volleyball.")), (Q(n, 4), "arith", ("Дөрвөн бүлэг тэнцүү биш.", "The four groups are not equal."))],
             (f"$100\\% - {' - '.join(f'{p}{chr(92)}%' for p in ps)} = {r}\\%$. ${D(Q(r, 100))} \\cdot {n} = {D(v)}$ сурагч.", f"$100\\% - {' - '.join(f'{p}{chr(92)}%' for p in ps)} = {r}\\%$. ${D(Q(r, 100))} \\cdot {n} = {D(v)}$ pupils."), ("Бүх хувийн нийлбэр $100\\%$ байна.", "All the percents add up to $100\\%$."), [f"Eq(Rational(100 - {ps[0]} - {ps[1]} - {ps[2]}, 100)*{n}, {q(v)})"])


@B.kind("compare", 2, [(49, 812, 50, 800), (26, 397, 25, 400), (11, 5930, 10, 6000)])
def _(p, n, r, m):
    v = Q(r * m, 100)
    return P(f"{W(n, 'gen')} ${p}\\%$-ийг ойролцоогоор олохын тулд {W(m, 'gen')} ${r}\\%$-ийг бодож болно. Ойролцоо утгыг нь бичээрэй.", f"To estimate ${p}\\%$ of ${n}$, you can work out ${r}\\%$ of ${m}$. Write the estimate.",
             v, [(v * 10, "decimal-shift"), (v / 10, "decimal-shift"), (m - v if m != 2 * v else m - r, "rest-not-part" if m != 2 * v else "percent-as-number"), (m - r, "percent-as-number")],
             (f"${p}\\% \\approx {r}\\%$, ${n} \\approx {m}$. ${D(Q(r, 100))} \\cdot {m} = {D(v)}$.",) * 2, (f"${r}\\%$ нь бүхлийг хэдэд хуваасантай адил вэ?", f"Finding ${r}\\%$ is like dividing by which number?"), [f"Eq(Rational({r},100)*{m}, {q(v)})", f"Abs(Rational({p},100)*{n} - {q(v)}) < {q(v)}/10"])


@B.kind("compare", 2, [(40, 90, 60, 50), (15, 200, 75, 48), (30, 70, 12, 150)])
def _(p, a, r, b):
    u, v = Q(p * a, 100), Q(r * b, 100)
    g, l = ("A", "B") if u > v else ("B", "A")
    d = abs(u - v)
    o = lambda n, x: f"${n}$, ${D(x)}$"
    return P(f"$A$ тоо нь {W(a, 'gen')} ${p}\\%$, $B$ тоо нь {W(b, 'gen')} ${r}\\%$. Аль нь хэдээр их вэ? Үсэг, тоог таслалаар зааглаж бичээрэй.", f"$A$ is ${p}\\%$ of ${a}$ and $B$ is ${r}\\%$ of ${b}$. Which is larger, and by how much? Write the letter and the number with a comma between them.",
             o(g, d), [(o(l, d), "wrong-choice", ("Гарсан хоёр утгыг дахин жишээрэй. Их нь нөгөө нь.", "Compare the two results again. The other one is larger.")), (o("A" if p > r else "B", abs(p - r)), "percent-as-number", ("Хувиудыг биш, гарсан утгуудыг жишнэ.", "Compare the results, not the percents.")), (o(g, max(u, v)), "one-step-only", ("Энэ нь их тоо өөрөө. Ялгаврыг асуусан.", "That is the larger number itself. The difference was asked for.")), (o(g, d + 1), "arith")],
             (f"$A = {D(Q(p, 100))} \\cdot {a} = {D(u)}$, $B = {D(Q(r, 100))} \\cdot {b} = {D(v)}$. Ялгавар нь ${D(d)}$.", f"$A = {D(Q(p, 100))} \\cdot {a} = {D(u)}$ and $B = {D(Q(r, 100))} \\cdot {b} = {D(v)}$. The difference is ${D(d)}$."), ("Их хувь үргэлж их утга өгдөггүй.", "A larger percent does not always give a larger result."), [f"Eq(Abs(Rational({p},100)*{a} - Rational({r},100)*{b}), {q(d)})", f"{q(u)} {'>' if u > v else '<'} {q(v)}"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Хэдэн хувь вэ?", "What percent is it?"),
         ("Хэсгийг бүхэлд хуваагаад хувиар бичнэ.", "Divide the part by the whole and write it as a percent."),
         ("Нэг хэмжээ нөгөөгийнхөө хэдэн хувь болохыг олох.", "Find what percent one amount is of another."),
         ("Бутархай бичиж, хялбарчлаад, хуваарийг $100$ болгоно.", "Write a fraction, simplify it and make the denominator $100$."))


@C.kind("direct", 1, [("Харваач ${n}$ сум харваж, ${a}$ нь байг онов. Хэдэн хувь нь оносон бэ?", "An archer shot ${n}$ arrows and ${a}$ hit the target. What percent hit it?", 24, 18), ("${n}$ суудалтай автобусанд ${a}$ зорчигч сууж явна. Суудлын хэдэн хувь нь дүүрсэн бэ?", "A bus has ${n}$ seats and ${a}$ passengers are sitting. What percent of the seats are taken?", 45, 36), ("Сараа ${n}$ бодлогоос ${a}$ бодлого бодов. Хэдэн хувийг нь бодсон бэ?", "Saraa solved ${a}$ of ${n}$ problems. What percent is that?", 60, 21)])
def _(mn, en, n, a):
    v = Q(a * 100, n)
    r = Q(a, n)
    f = lambda s: s.replace("{n}", str(n)).replace("{a}", str(a))
    return PP(f(mn), f(en), v, [(100 - v, "rest-not-part"), (a, "difference-as-percent"), (Q(a * 100, n - a), "over-other-part"), (Q(n * 100, a), "upside-down")],
              f"${F(a, n)} = {F(r.p, r.q)} = {F(D(v), 100)} = {pc(v)}$.", ("Бутархайг эхлээд хялбарчлаарай.", "Simplify the fraction first."), [f"Eq(Rational({a},{n})*100, {q(v)})"])


BOOK = [("Үлгэр", "Tales"), ("Түүх", "History"), ("Шүлэг", "Poems"), ("Хошин", "Comics")]


@C.kind("figure", 2, [([14, 10, 7, 9], 0), ([6, 12, 3, 9], 3), ([20, 8, 10, 12], 1)])
def _(vs, i):
    n = sum(vs)
    v = Q(vs[i] * 100, n)
    f = tuple({"mode": "barChart", "barChart": {"categories": [{"label": BOOK[j][k], "value": vs[j]} for j in range(4)], "step": 5, "unit": ("ном", "books")[k]}} for k in (0, 1))
    return PP(f"Диаграмм ангийн номын тавиурт байгаа номын тоог харуулна. Нийт номын хэдэн хувь нь «{BOOK[i][0]}» төрлийнх вэ?", f"The chart shows the books on a class shelf. What percent of all the books are of the type “{BOOK[i][1]}”?",
              v, [(vs[i], "difference-as-percent", ("Энэ нь номын тоо, хувь биш.", "That is a number of books, not a percent.")), (Q(vs[i] * 100, n - vs[i]), "over-other-part"), (100 - v, "rest-not-part"), (25 if v != 25 else 20, "arith", ("Дөрвөн багана тэнцүү биш.", "The four bars are not equal."))],
              (f"Нийт ${' + '.join(map(str, vs))} = {n}$ ном. ${F(vs[i], n)} = {pc(v)}$.", f"There are ${' + '.join(map(str, vs))} = {n}$ books. ${F(vs[i], n)} = {pc(v)}$."), ("Бүх баганыг нэмбэл бүхэл гарна.", "Add all the bars to get the whole."), [f"Eq(Rational({vs[i]},{'+'.join(map(str, vs))})*100, {q(v)})"], fig=f)


@C.kind("figure", 2, [(10, 5, 4, 3), (8, 5, 5, 2), (10, 6, 6, 3)])
def _(w, h, a, b):
    v = Q(a * b * 100, w * h)
    return PP("Том тэгш өнцөгт нь цэцэрлэг, дотор талын жижиг нь цөөрөм. Цөөрөм цэцэрлэгийн талбайн хэдэн хувийг эзлэх вэ?", "The large rectangle is a garden and the small one inside is a pond. What percent of the garden's area is the pond?",
              v, [(a * b, "difference-as-percent", ("Энэ нь цөөрмийн нүдний тоо.", "That is the number of squares in the pond.")), (100 - v, "rest-not-part"), (Q(a * b * 100, w * h - a * b), "over-other-part"), (Q((a + b) * 100, w + h), "misread", ("Талуудыг нэмэхгүй, талбайг олно.", "Do not add the sides. Find the areas."))],
              (f"Цөөрөм ${a} \\cdot {b} = {a*b}$ нүд, цэцэрлэг ${w} \\cdot {h} = {w*h}$ нүд. ${F(a*b, w*h)} = {pc(v)}$.", f"The pond is ${a} \\cdot {b} = {a*b}$ squares and the garden ${w} \\cdot {h} = {w*h}$ squares. ${F(a*b, w*h)} = {pc(v)}$."), ("Хоёр тэгш өнцөгтийн талбайг нүдээр тоолоорой.", "Count both areas in squares."), [f"Eq(Rational({a}*{b},{w}*{h})*100, {q(v)})"],
              fig=plane(x=(0, w + 2), y=(0, h + 2), bare=True, paths=[[(1, 1), (1 + w, 1), (1 + w, 1 + h), (1, 1 + h), (1, 1)], [(2, 2), (2 + a, 2), (2 + a, 2 + b), (2, 2 + b), (2, 2)]]))


GONE = (("Энэ нь хасагдсан хэсгийн хувь.", "That is the percent of the part taken away."), ("Асуусан хэсэг нь хасагдсан хэсэг биш.", "The part asked about is not the part taken away."))
SEATS = (("Энэ нь сул суудлын хувь.", "That is the percent of empty seats."), ("Сул суудлыг биш, дүүрсэн суудлыг асуусан.", "The question is about the taken seats, not the empty ones."))


@C.kind("multi-step", 2, [(750, 300, GONE, "Саванд ${n}$ мл сүү байснаас ${a}$ мл-ийг уув. Сүүний хэдэн хувь нь үлдсэн бэ?", "A jug held ${n}$ ml of milk and ${a}$ ml was drunk. What percent of the milk is left?"), (40, 14, GONE, "Мужаан ${n}$ хадааснаас ${a}$ хадаасыг хэрэглэв. Хадаасны хэдэн хувь нь үлдсэн бэ?", "A carpenter had ${n}$ nails and used ${a}$. What percent of the nails are left?"), (250, 30, SEATS, "Кино театрын ${n}$ суудлын ${a}$ нь сул байв. Суудлын хэдэн хувь нь дүүрсэн бэ?", "${a}$ of the ${n}$ seats in a cinema were empty. What percent of the seats were taken?")])
def _(n, a, w, mn, en):
    v = Q((n - a) * 100, n)
    f = lambda s: s.replace("{n}", str(n)).replace("{a}", str(a))
    return PP(f(mn), f(en), v, [(100 - v, "one-step-only", w[0]), (Q(a * 100, n - a), "over-other-part"), (n - a if n - a < 100 else v - 10, "difference-as-percent" if n - a < 100 else "arith"), (v + 10, "arith")],
              f"${n} - {a} = {n-a}$. ${F(n-a, n)} = {pc(v)}$.", w[1], [f"Eq((1 - Rational({a},{n}))*100, {q(v)})"])


@C.kind("compare", 2, [((18, 25), (21, 30), (15, 20)), ((13, 20), (17, 25), (24, 40)), ((27, 30), (22, 25), (17, 20))])
def _(*ps):
    v = [Q(a * 100, b) for a, b in ps]
    s = sorted(v, reverse=True)
    again = ("Гурвууланг нь хувиар бичээд дахин жишээрэй. Үүнээс их нь бий.", "Write all three as percents and compare again. One is larger.")
    t = rows([("Хичээл", "Subject"), ("Авсан оноо", "Score"), ("Дээд оноо", "Full marks")], [[m, f"${a}$", f"${b}$"] for m, (a, b) in zip((("Математик", "Maths"), ("Монгол хэл", "Mongolian"), ("Түүх", "History")), ps)])
    return PP(f"Номины гурван шалгалтын оноог хувь болгоорой. Хамгийн өндөр нь хэдэн хувь вэ?{t[0]}", f"Turn Nomin's three test scores into percents. What is the highest percent?{t[1]}",
              s[0], [(s[1], "wrong-choice", again), (s[2], "wrong-choice", again), (max(a for a, b in ps), "difference-as-percent", ("Энэ нь оноо, хувь биш.", "That is a score, not a percent."))],
              (", ".join(f"${F(a, b)} = {pc(x)}$" for (a, b), x in zip(ps, v)) + ".",) * 2, ("Оноо бүрийг өөрийнх нь дээд оноонд хуваана.", "Divide each score by its own full marks."), [f"Eq(Max({', '.join(f'Rational({a},{b})' for a, b in ps)})*100, {q(s[0])})"])


@C.kind("recall", 2, [(36, "минут", "minutes", 1, "цагийн", "hour", 60), (450, "грамм", "grams", 3, "килограммын", "kilograms", 1000), (80, "сантиметр", "centimetres", 2, "метрийн", "metres", 100)])
def _(a, u, ue, b, w, we, k):
    v = Q(a * 100, b * k)
    return PP(f"${a}$ {u} нь ${b}$ {w} хэдэн хувь вэ?", f"What percent of ${b}$ {we} is ${a}$ {ue}?",
              v, [(a, "unit-conversion"), (100 - v, "rest-not-part"), (Q(a, b), "unit-conversion"), (Q(a * 100, b * 1000) if k != 1000 else Q(a * 100, b * 100), "unit-conversion"), (v * 2, "arith")],
              (f"Нэгжийг ижил болговол бүхэл нь ${b*k}$. " + f"${F(a, b*k)} = {pc(v)}$.", f"In the same unit the whole is ${b*k}$. ${F(a, b*k)} = {pc(v)}$."), ("Эхлээд хоёр хэмжээг ижил нэгжээр бичээрэй.", "Write both amounts in the same unit first."), [f"Eq(Rational({a},{b}*{k})*100, {q(v)})"])


@C.kind("reverse", 3, [(40, 22, 75), (60, 33, 80), (25, 9, 60)])
def _(n, a, p):
    g = n * p // 100
    v = g - a
    return P(f"Тестэд ${n}$ асуулт бий. Бат ${p}\\%$ авах хэрэгтэй. Тэр ${a}$ асуултад зөв хариулсан бол дахин хэдэн асуултад зөв хариулах ёстой вэ?", f"A test has ${n}$ questions and Bat needs ${p}\\%$. He already has ${a}$ right answers. How many more does he need?",
             v, [(g, "one-step-only", ("Энэ нь нийт зөв хариултын тоо.", "That is the total number of right answers.")), (p - a, "percent-as-number"), (n - a, "rest-not-part"), (n - g, "rest-not-part")],
             (f"${n}$-ийн ${p}\\%$ нь ".replace(f"${n}$-ийн", W(n, "gen")) + f"${D(Q(p, 100))} \\cdot {n} = {g}$. ${g} - {a} = {v}$.", f"${p}\\%$ of ${n}$ is ${D(Q(p, 100))} \\cdot {n} = {g}$. ${g} - {a} = {v}$."), ("Нийт хэдэн зөв хариулт хэрэгтэй вэ?", "How many right answers are needed in all?"), [f"Eq(Rational({a}+{v},{n})*100, {p})"])


# ---------------------------------------------------------------- D
D_ = Part("D", 1, ("Дасгал: юу нь бүхэл вэ?", "Drill: what is the whole?"),
          ("Асуусан алхмыг л хийнэ. Бүтэн бодох хэрэггүй.", "Do only the step asked for. Do not solve the whole problem."),
          ("Бүхэл, хэсэг, хувийг ялгаж, эхний алхмыг зөв хийх.", "Tell the whole, the part and the percent apart and get the first step right."),
          ("«Хувь» гэсэн үгийн өмнө «юуны?» гэж асууна.", "At every percent ask: of what?"))
PART, WHOLE, PERC = ("хэсэг", "part"), ("бүхэл", "whole"), ("хувь", "percent")


@D_.kind("stripped-drill", 1, [("Ангийн $40\\%$ буюу $12$ сурагч нүдний шилтэй. Ангид хэдэн сурагч байна вэ?", "$40\\%$ of a class, which is $12$ pupils, wear glasses. How many pupils are in the class?", WHOLE, "Eq(12/Rational(40,100), 30)", ("$40\\%$ нь хувь, $12$ нь хэсэг. Анги бүхэлдээ үл мэдэгдэнэ.", "$40\\%$ is the percent and $12$ is the part. The whole class is unknown.")),
                               ("$50$ кг гурилын $15$ кг-ийг хэрэглэв. Хэдэн хувийг нь хэрэглэсэн бэ?", "$15$ kg of $50$ kg of flour was used. What percent was used?", PERC, "Eq(Rational(15,50)*100, 30)", ("$50$ нь бүхэл, $15$ нь хэсэг. Хувь үл мэдэгдэнэ.", "$50$ is the whole and $15$ is the part. The percent is unknown.")),
                               ("$160$ хонины $25\\%$ нь хар. Хэдэн хар хонь байна вэ?", "$25\\%$ of $160$ sheep are black. How many sheep are black?", PART, "Eq(Rational(25,100)*160, 40)", ("$160$ нь бүхэл, $25\\%$ нь хувь. Хар хонины тоо буюу хэсэг үл мэдэгдэнэ.", "$160$ is the whole and $25\\%$ is the percent. The black sheep, the part, are unknown."))])
def _(mn, en, good, ck, why):
    return P(f"{mn} Бодох хэрэггүй. Хэсэг, бүхэл, хувь гурвын аль нь үл мэдэгдэх вэ?", f"{en} Do not solve it. Which is unknown: the part, the whole or the percent?",
             good, [(t, "wrong-label") for t in (PART, WHOLE, PERC) if t != good] + [(("гурвуулаа мэдэгдэнэ", "all three are known"), "wrong-label")], why, ("Өгөгдсөн хоёр тоо юу болохыг нэрлээрэй.", "Name the two numbers that are given."), [ck])


@D_.kind("stripped-drill", 1, [("Ном $16\\,000$ төгрөг байснаа $20\\,000$ төгрөг болов. Үнэ хэдэн хувиар өссөн бэ?", "A book cost $16\\,000$ tugriks and now costs $20\\,000$. By what percent did the price rise?", 16000, 20000, 4000, "Eq(Rational(20000-16000,16000)*100, 25)", ("Өөрчлөлтийг анхны үнэтэй жишнэ.", "A change is compared with the original price.")),
                               ("Хорооллын $300$ айлын $120$ нь нохойтой. Хэдэн хувь нь нохойтой вэ?", "$120$ of the $300$ families in a district have a dog. What percent have a dog?", 300, 120, 180, "Eq(Rational(120,300)*100, 40)", ("Хувийг бүх айлаас авна.", "The percent is of all the families.")),
                               ("$45$ минутын хичээлийн $9$ минутыг тоглоход зарцуулав. Энэ нь хичээлийн хэдэн хувь вэ?", "$9$ minutes of a $45$ minute lesson went on a game. What percent of the lesson is that?", 45, 9, 36, "Eq(Rational(9,45)*100, 20)", ("Хувийг бүтэн хичээлээс авна.", "The percent is of the whole lesson."))])
def _(mn, en, v, a, b, ck, why):
    return P(f"{mn} Бодох хэрэггүй. $100\\%$ болох тоог л бичээрэй.", f"{en} Do not solve it. Write only the number that stands for $100\\%$.",
             v, [(a, "wrong-base"), (b, "wrong-base"), (v + a, "wrong-base")], (f"{why[0]} $100\\%$ нь ${big(v)}$.", f"{why[1]} $100\\%$ is ${big(v)}$."), ("Хувийг юунаас авах вэ?", "The percent is of what?"), [ck])


@D_.kind("stripped-drill", 2, [(-30,), (10,), (-5,)])
def _(p):
    m = 1 + Q(p, 100)
    return P(f"Үнэ ${abs(p)}\\%$-иар {'өсөв' if p > 0 else 'хямдрав'}. Шинэ үнийг олохын тулд хуучин үнийг ямар аравтын бутархайгаар үржүүлэх вэ?", f"A price {'rises' if p > 0 else 'is cut'} by ${abs(p)}\\%$. By which decimal is the old price multiplied to get the new one?",
             m, [(Q(abs(p), 100), "part-not-rest"), (2 - m, "arith", ("Өссөн, буурсныг андуурчээ.", "Up and down were mixed up.")), (1 + Q(p, 10) if abs(p) < 10 else Q(abs(p), 10), "decimal-shift"), (m / 10, "decimal-shift")],
             f"$100\\% {'+' if p > 0 else '-'} {abs(p)}\\% = {100+p}\\% = {D(m)}$.", ("Шинэ үнэ хуучин үнийн хэдэн хувь болох вэ?", "What percent of the old price is the new one?"), [f"Eq((100 + ({p}))/Integer(100), {q(m)})"])


@D_.kind("stripped-drill", 1, [2500, 360, 80])
def _(n):
    v = Q(n, 100)
    return P(f"{W(n, 'gen')} $1\\%$ нь хэд вэ?", f"What is $1\\%$ of ${n}$?", v,
             [(v * 10, "decimal-shift", ("Энэ нь $10\\%$.", "That is $10\\%$.")), (v / 10, "decimal-shift"), (n - 1, "percent-as-number"), (n * 100, "divided-instead")],
             f"${n} \\div 100 = {D(v)}$.", ("$1\\%$ нь бүхлийг $100$ хуваасны нэг.", "$1\\%$ is one of $100$ equal parts."), [f"Eq({q(v)}*100, {n})"])


@D_.kind("stripped-drill", 2, [(12, 8, "алим", "лийр", "apples", "pears"), (15, 25, "дэвтэр", "ном", "notebooks", "books"), (18, 12, "аяга", "таваг", "cups", "plates")])
def _(a, b, x, y, xe, ye):
    n = a + b
    return P(f"Хайрцагт ${a}$ {x}, ${b}$ {y} байна. {y.capitalize()} нь нийтийн хэдэн хувь болохыг олоход хэрэглэх бутархайг бичээрэй. Хялбарчлах хэрэггүй.", f"A box holds ${a}$ {xe} and ${b}$ {ye}. Write the fraction you need to find what percent are {ye}. Do not simplify it.",
             f"${F(b, n)}$", [(f"${F(b, a)}$", "over-other-part"), (f"${F(a, n)}$", "other-part"), (f"${F(n, b)}$", "upside-down")],
             (f"Нийт ${a} + {b} = {n}$, хэсэг нь ${b}$: ${F(b, n)}$.", f"In all ${a} + {b} = {n}$, and the part is ${b}$: ${F(b, n)}$."), ("Хуваарьт хайрцагт байгаа бүх зүйлийн тоо орно.", "Everything in the box goes in the denominator."), [f"Eq({a} + {b}, {n})", f"Eq(Rational({b},{n}) + Rational({a},{n}), 1)"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хямдрал, нэмэгдэл, өдөр тутмын хувь", "Discounts, charges and everyday percents"),
         ("Хямдралыг хасаж, нэмэгдлийг нэмнэ.", "Take a discount away and add a charge."),
         ("Хувийг үнэ, жин, суудлын бодлогод хэрэглэх.", "Use percents in problems about prices, masses and seats."),
         ("$20\\%$ хямдарсан бол үнийн $80\\%$-ийг төлнө.", "With $20\\%$ off you pay $80\\%$ of the price."))
SHOP = [("Цамц", "Shirt"), ("Малгай", "Hat"), ("Бээлий", "Gloves")]


@E.kind("modelling", 1, [(50000, 8, "Хүргэлт", "delivery"), (36000, 10, "Үйлчилгээ", "service"), (24000, 5, "Савлагаа", "packing")])
def _(c, p, s, se):
    f = Q(c * p, 100)
    v = c + f
    return P(f"Захиалгын үнэ ${big(c)}$ төгрөг. {s} үнэ дээр ${p}\\%$ нэмнэ. Нийт хэдэн төгрөг төлөх вэ?".replace(f"{s} үнэ дээр", f"{s}ний хөлс нь үүний" if s != "Хүргэлт" else "Хүргэлтийн хөлс нь үүний").replace(f"${p}\\%$ нэмнэ", f"${p}\\%$").replace("Савлагааний", "Савлагааны"), f"An order costs ${big(c)}$ tugriks. The {se} charge is ${p}\\%$ of that. How many tugriks do you pay in all?",
             v, [(f, "one-step-only", ("Энэ нь зөвхөн нэмэлт хөлс.", "That is only the charge.")), (c - f, "arith", ("Хөлсийг нэмнэ, хасахгүй.", "The charge is added, not taken off.")), (c + f * 10 if p < 10 else None, "decimal-shift"), (c + p, "percent-as-number")],
             (f"${D(Q(p, 100))} \\cdot {big(c)} = {big(f)}$. ${big(c)} + {big(f)} = {big(v)}$ төгрөг.", f"${D(Q(p, 100))} \\cdot {big(c)} = {big(f)}$. ${big(c)} + {big(f)} = {big(v)}$ tugriks."), ("Нэмэлт хөлсийг эхлээд төгрөгөөр олоорой.", "Find the charge in tugriks first."), [f"Eq({c}*Rational(100+{p},100), {v})"])


@E.kind("figure", 2, [((40000, 15000, 10000), (25, 20, 10), 0, 1), ((60000, 24000, 12000), (30, 25, 50), 1, 2), ((55000, 30000, 8000), (20, 40, 25), 0, 2)])
def _(ps, ds, i, j):
    ns = [p * (100 - d) // 100 for p, d in zip(ps, ds)]
    v = ns[i] + ns[j]
    t = rows([("Бараа", "Item"), ("Үнэ (төгрөг)", "Price (tugriks)"), ("Хямдрал", "Discount")], [[s, tg(p), f"${d}\\%$"] for s, p, d in zip(SHOP, ps, ds)])
    return P(f"{SHOP[i][0]}, {SHOP[j][0].lower()} хоёрыг хямдралтай үнээр авбал нийт хэдэн төгрөг төлөх вэ?{t[0]}", f"You buy the {SHOP[i][1].lower()} and the {SHOP[j][1].lower()} at the reduced prices. How many tugriks do you pay in all?{t[1]}",
             v, [(ps[i] + ps[j], "one-step-only", ("Хямдралыг тооцоогүй байна.", "The discounts were left out.")), (ps[i] + ps[j] - v, "part-not-rest", ("Энэ нь хэмнэсэн мөнгө.", "That is the money saved.")), (Q((ps[i] + ps[j]) * (100 - ds[i] - ds[j]), 100), "added-percents"), (sum(ns), "misread", ("Зөвхөн хоёр барааг авна.", "Only two items are bought."))],
             (f"${D(Q(100-ds[i], 100))} \\cdot {big(ps[i])} = {big(ns[i])}$, ${D(Q(100-ds[j], 100))} \\cdot {big(ps[j])} = {big(ns[j])}$. Нийт ${big(v)}$ төгрөг.", f"${D(Q(100-ds[i], 100))} \\cdot {big(ps[i])} = {big(ns[i])}$, ${D(Q(100-ds[j], 100))} \\cdot {big(ps[j])} = {big(ns[j])}$. In all ${big(v)}$ tugriks."), ("Бараа бүрийн хямдарсан үнийг тусад нь олоорой.", "Find the reduced price of each item."), [f"Eq({ps[i]} - {ps[i]}*Rational({ds[i]},100) + {ps[j]} - {ps[j]}*Rational({ds[j]},100), {v})"])


@E.kind("compare", 2, [(60000, 20, 15000), (80000, 30, 20000), (45000, 20, 7000)])
def _(c, p, f):
    a, b = c - c * p // 100, c - f
    g, l = ("A", "B") if a < b else ("B", "A")
    d = abs(a - b)
    o = lambda n, x: f"${n}$, ${big(x)}$"
    other = ("Хоёр хямдралыг төгрөгөөр жишээрэй. Нөгөө дэлгүүрт илүү хямд.", "Compare the two discounts in tugriks. The other shop is cheaper.")
    return P(f"Гутал хоёр дэлгүүрт ижил ${big(c)}$ төгрөгийн үнэтэй. $A$ дэлгүүр ${p}\\%$, $B$ дэлгүүр ${big(f)}$ төгрөг хямдруулав. Аль дэлгүүрт хэдэн төгрөгөөр хямд вэ? Үсэг, тоог таслалаар зааглаж бичээрэй.", f"The same shoes cost ${big(c)}$ tugriks in two shops. Shop $A$ takes ${p}\\%$ off and shop $B$ takes ${big(f)}$ tugriks off. Where are they cheaper, and by how many tugriks? Write the letter and the number with a comma between them.",
             o(g, d), [(o(l, d), "wrong-choice", other), (o(g, min(a, b)), "one-step-only", ("Энэ нь төлөх үнэ, ялгавар биш.", "That is the price to pay, not the difference.")), (o(g, max(c - a, f)), "part-not-rest", ("Энэ нь хямдралын хэмжээ, ялгавар биш.", "That is the discount, not the difference.")), (o(l, max(a, b)), "wrong-choice", other)],
             (f"$A$: ${D(Q(p, 100))} \\cdot {big(c)} = {big(c-a)}$ төгрөг хямдарна. $B$: ${big(f)}$ төгрөг. Ялгавар ${big(max(c-a, f))} - {big(min(c-a, f))} = {big(d)}$.", f"$A$ takes off ${D(Q(p, 100))} \\cdot {big(c)} = {big(c-a)}$ tugriks and $B$ takes off ${big(f)}$. The difference is ${big(max(c-a, f))} - {big(min(c-a, f))} = {big(d)}$."), (f"${big(c)}$ төгрөгийн ${p}\\%$ хэдэн төгрөг вэ?", f"How many tugriks is ${p}\\%$ of ${big(c)}$?"), [f"Eq(Abs({c}*Rational({p},100) - {f}), {d})", f"{c-a} {'>' if a < b else '<'} {f}"])


@E.kind("multi-step", 2, [(48000, 20, 40000), (35000, 10, 35000), (64000, 25, 50000)])
def _(c, p, m):
    s = c * (100 - p) // 100
    v = m - s
    return P(f"${big(c)}$ төгрөгийн цүнх ${p}\\%$ хямдарчээ. Туяа ${big(m)}$ төгрөгтэй. Цүнхээ авсны дараа түүнд хэдэн төгрөг үлдэх вэ?", f"A bag that costs ${big(c)}$ tugriks is ${p}\\%$ off. Tuya has ${big(m)}$ tugriks. How many tugriks are left after she buys it?",
             v, [(s, "one-step-only", ("Энэ нь цүнхний хямдарсан үнэ.", "That is the reduced price of the bag.")), (m - (c - s), "part-not-rest", ("Хямдралыг биш, хямдарсан үнийг хасна.", "Take away the reduced price, not the discount.")), (c - s, "one-step-only", ("Энэ нь хямдралын хэмжээ.", "That is the discount.")), (v + 1000, "arith")],
             (f"Хямдарсан үнэ: ${D(Q(100-p, 100))} \\cdot {big(c)} = {big(s)}$. ${big(m)} - {big(s)} = {big(v)}$ төгрөг.", f"Reduced price: ${D(Q(100-p, 100))} \\cdot {big(c)} = {big(s)}$. ${big(m)} - {big(s)} = {big(v)}$ tugriks."), ("Цүнхний үнийн хэдэн хувийг төлөх вэ?", "What percent of the price does she pay?"), [f"Eq({m} - ({c} - {c}*Rational({p},100)), {v})"])


@E.kind("modelling", 1, [("3.2", 500, "тараг", "yoghurt"), ("2.5", 400, "сүү", "milk"), ("12", 250, "зөөхий", "sour cream")])
def _(p, m, s, se):
    v = Q(p) * m / 100
    return P(f"{s.capitalize()}ны тослог ${p}\\%$. ${m}$ г {s}нд хэдэн грамм тос байна вэ?".replace("Тарагны", "Таргийн").replace("тарагнд", "тарагт").replace("Сүүны", "Сүүний").replace("сүүнд", "сүүнд").replace("Зөөхийны", "Зөөхийн").replace("зөөхийнд", "зөөхийд"), f"The {se} is ${p}\\%$ fat. How many grams of fat are in ${m}$ g of {se}?",
             v, [(v * 10, "decimal-shift"), (Q(p), "percent-as-number", ("Энэ нь хувь, грамм биш.", "That is the percent, not grams.")), (v / 10, "decimal-shift"), (m - v, "rest-not-part")],
             (f"${p}\\% = {D(Q(p)/100)}$. ${D(Q(p)/100)} \\cdot {m} = {D(v)}$ г.", f"${p}\\% = {D(Q(p)/100)}$. ${D(Q(p)/100)} \\cdot {m} = {D(v)}$ g."), (f"$100$ г-д хэдэн грамм тос байх вэ?", "How many grams of fat are there in $100$ g?"), [f"Eq({q(Q(p))}/100*{m}, {q(v)})"])


@E.kind("multi-step", 3, [(12000, 3, 50), (9000, 4, 20), (15000, 2, 40)])
def _(c, n, p):
    last = c * (100 - p) // 100
    v = c * (n - 1) + last
    return P(f"Нэг тасалбар ${big(c)}$ төгрөг. ${n}$ тасалбар авбал сүүлчийнх нь ${p}\\%$ хямдарна. ${n}$ тасалбарт нийт хэдэн төгрөг төлөх вэ?", f"A ticket costs ${big(c)}$ tugriks. If you buy ${n}$, the last one is ${p}\\%$ off. How many tugriks do ${n}$ tickets cost?",
             v, [(Q(c * n * (100 - p), 100), "wrong-base", ("Хямдрал зөвхөн нэг тасалбарт хамаарна.", "The discount is on one ticket only.")), (c * n, "one-step-only", ("Хямдралыг тооцоогүй байна.", "The discount was left out.")), (last, "one-step-only", ("Энэ нь зөвхөн сүүлчийн тасалбарын үнэ.", "That is only the last ticket.")), (c * (n - 1), "one-step-only", ("Сүүлчийн тасалбар үнэгүй биш.", "The last ticket is not free."))],
             (f"Сүүлчийнх нь ${D(Q(100-p, 100))} \\cdot {big(c)} = {big(last)}$. {"Бусад нь" if n > 2 else "Нөгөө нь"} ${big(c*(n-1))}$. Нийт ${big(c*(n-1))} + {big(last)} = {big(v)}$ төгрөг.", f"The last one is ${D(Q(100-p, 100))} \\cdot {big(c)} = {big(last)}$. {"The others are" if n > 2 else "The other one is"} ${big(c*(n-1))}$. In all ${big(c*(n-1))} + {big(last)} = {big(v)}$ tugriks."), ("Аль тасалбарууд бүтэн үнэтэй вэ?", "Which tickets are at full price?"), [f"Eq({n}*{c} - {c}*Rational({p},100), {v})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Хувиар өсөх, буурах", "Percent increase and decrease"),
          ("Өөрчлөлтийг анхны хэмжээнд хуваана.", "Divide the change by the original amount."),
          ("Өсөлт, бууралтыг хувиар илэрхийлж, шинэ хэмжээг олох.", "Write an increase or a decrease as a percent and find the new amount."),
          ("Хэдээр өөрчлөгдсөнийг олоод, анхны хэмжээнд хуваагаад, хувиар бичнэ.", "Find the change, divide it by the original and write a percent."))


@G_.kind("direct", 1, [("Дугуйлангийн сурагч ${a}$ байснаа ${b}$ болов. Сурагчийн тоо хэдэн хувиар өссөн бэ?", "A club had ${a}$ pupils and now has ${b}$. By what percent did the number grow?", 20, 26), ("Хонины сүрэг ${a}$ байснаа ${b}$ болов. Сүрэг хэдэн хувиар цөөрсөн бэ?", "A flock of ${a}$ sheep went down to ${b}$. By what percent did it shrink?", 150, 120), ("Мод ${a}$ см өндөр байснаа ${b}$ см болов. Өндөр нь хэдэн хувиар нэмэгдсэн бэ?", "A tree was ${a}$ cm tall and is now ${b}$ cm. By what percent did its height grow?", 80, 92)])
def _(mn, en, a, b):
    d = abs(b - a)
    v = Q(d * 100, a)
    f = lambda s: s.replace("{a}", str(a)).replace("{b}", str(b))
    return PP(f(mn), f(en), v, [(Q(d * 100, b), "over-new-value"), (d, "difference-as-percent"), (Q(b * 100, a), "part-not-rest", ("Энэ нь шинэ хэмжээ анхныхаа хэдэн хувь болохыг харуулж байна.", "That is the new amount as a percent of the original.")), (v * 2, "arith")],
              (f"Өөрчлөлт ${max(a, b)} - {min(a, b)} = {d}$. ${F(d, a)} = {pc(v)}$.", f"The change is ${max(a, b)} - {min(a, b)} = {d}$. ${F(d, a)} = {pc(v)}$."), ("Анхны хэмжээ аль нь вэ?", "Which amount is the original?"), [f"Eq(Abs(Rational({b}-{a},{a}))*100, {q(v)})"])


MON = [("1-р сар", "Jan"), ("2-р сар", "Feb"), ("3-р сар", "Mar"), ("4-р сар", "Apr")]
MONE = ["January", "February", "March", "April"]


@G_.kind("figure", 2, [((40, 50, 30, 45), 1, 2), ((20, 30, 24, 36), 0, 1), ((60, 45, 50, 27), 0, 1)])
def _(vs, i, j):
    a, b = vs[i], vs[j]
    d = abs(b - a)
    v = Q(d * 100, a)
    f = tuple({"mode": "lineGraph", "lineGraph": {"points": [{"label": MON[m][k], "value": vs[m]} for m in range(4)], "step": 10, "unit": ("ном", "books")[k]}} for k in (0, 1))
    up = b > a
    return PP(f"График номын сангаас сар бүр авсан номын тоог харуулна. ${i+1}$-р сараас ${j+1}$-р сар хүртэл номын тоо хэдэн хувиар {'өссөн' if up else 'буурсан'} бэ?", f"The graph shows how many books were borrowed each month. By what percent did the number {'rise' if up else 'fall'} from month ${i+1}$ to month ${j+1}$?",
              v, [(Q(d * 100, b), "over-new-value"), (d, "difference-as-percent"), (Q(b * 100, a), "part-not-rest", ("Энэ нь шинэ тоо анхныхаа хэдэн хувь болохыг харуулж байна.", "That is the new number as a percent of the original.")), (v / 2, "arith")],
              (f"{W(a, 'abl')} ${b}$ болов. ${F(d, a)} = {pc(v)}$.", f"It went from ${a}$ to ${b}$. ${F(d, a)} = {pc(v)}$."), ("Хоёр сарын тоог уншаад, эхний сарынхад хуваана.", "Read the two months and divide by the earlier one."), [f"Eq(Abs(Rational({b}-{a},{a}))*100, {q(v)})"], fig=f)


@G_.kind("compare", 2, [((20, 28), (50, 60)), ((40, 50), (25, 35)), ((30, 36), (40, 50))])
def _(x, y):
    u, v = Q((x[1] - x[0]) * 100, x[0]), Q((y[1] - y[0]) * 100, y[0])
    g, l = ("A", "B") if u > v else ("B", "A")
    o = lambda n, z: f"${n}$, ${pc(z)}$"
    other = ("Нөгөө суулгац илүү их хувиар ургасан.", "The other seedling grew by the larger percent.")
    t = rows([("Суулгац", "Seedling"), ("Анх (см)", "At first (cm)"), ("Сарын дараа (см)", "A month later (cm)")], [["$A$", f"${x[0]}$", f"${x[1]}$"], ["$B$", f"${y[0]}$", f"${y[1]}$"]])
    return P(f"Аль суулгац илүү их хувиар ургасан бэ? Хэдэн хувиар ургасныг нь хамт бичээрэй. Үсэг, хувийг таслалаар зааглаарай.{t[0]}", f"Which seedling grew by the larger percent? Write that percent too, with a comma after the letter.{t[1]}",
             o(g, max(u, v)), [(o(l, min(u, v)), "wrong-choice", other), (o(l, max(u, v)), "wrong-choice", other), (o("A" if x[1] - x[0] > y[1] - y[0] else "B", max(x[1] - x[0], y[1] - y[0])), "difference-as-percent", ("Энэ нь сантиметрээр ургасан хэмжээ.", "That is the growth in centimetres.")), (o(g, max(u, v) + 10), "arith")],
             (f"$A$: ${F(x[1]-x[0], x[0])} = {pc(u)}$. $B$: ${F(y[1]-y[0], y[0])} = {pc(v)}$.",) * 2, ("Өсөлт бүрийг өөрийнх нь анхны өндөрт хуваана.", "Divide each growth by its own first height."), [f"Eq(Max(Rational({x[1]-x[0]},{x[0]}), Rational({y[1]-y[0]},{y[0]}))*100, {q(max(u, v))})", f"{q(u)} {'>' if u > v else '<'} {q(v)}"])


@G_.kind("explain", 3, [(200, 20), (400, 50), (300, 10)])
def _(n, p):
    a = n * (100 + p) // 100
    v = a * (100 - p) // 100
    return P(f"${n}$ тоог ${p}\\%$-иар ихэсгэв. Гарсан тоог ${p}\\%$-иар багасгав. Эцэст нь ямар тоо гарах вэ?", f"The number ${n}$ is increased by ${p}\\%$. The result is then decreased by ${p}\\%$. What is the final number?",
             v, [(n, "added-percents", ("Хоёр дахь хувь илүү их тооноос авагдсан тул анхны тоо гарахгүй.", "The second percent is of a larger number, so the first number does not come back.")), (a, "one-step-only"), (n * (100 - p) // 100, "one-step-only", ("Эхлээд ихэсгэх алхмыг орхижээ.", "The increase, which comes first, was left out.")), (a - p, "percent-as-number")],
             (f"${n} + {n*p//100} = {a}$. {W(a, 'gen')} ${p}\\%$ нь ${a-v}$. ${a} - {a-v} = {v}$.".replace(W(a, "gen"), f"${a}$ тооны"), f"${n} + {n*p//100} = {a}$. ${p}\\%$ of ${a}$ is ${a-v}$. ${a} - {a-v} = {v}$."), ("Хоёр дахь хувийг аль тооноос авах вэ?", "The second percent is of which number?"), [f"Eq({n}*Rational(100+{p},100)*Rational(100-{p},100), {v})"])


@G_.kind("reverse", 3, [(40, 50), (20, 40), (25, 40)])
def _(a, b):
    u, v = Q((b - a) * 100, a), Q((b - a) * 100, b)
    return PP(f"${a}$ тоог ${pc(u)}$-иар ихэсгэвэл ${b}$ болно. ${b}$ тоог хэдэн хувиар багасгавал буцаад ${a}$ болох вэ?", f"Increasing ${a}$ by ${pc(u)}$ gives ${b}$. By what percent must ${b}$ be decreased to get back to ${a}$?",
              v, [(u, "added-percents", ("Одоо хувийг илүү их тооноос авна.", "Now the percent is of the larger number.")), (b - a, "difference-as-percent"), (100 - v, "part-not-rest", (f"Энэ нь ${a}$ тоо ${b}$ тооны хэдэн хувь болохыг харуулж байна.", f"That is ${a}$ as a percent of ${b}$.")), (100 - u, "arith")],
              (f"${b} - {a} = {b-a}$. Одоо анхны тоо нь ${b}$: ${F(b-a, b)} = {pc(v)}$.", f"${b} - {a} = {b-a}$. Now the starting number is ${b}$: ${F(b-a, b)} = {pc(v)}$."), (f"Одоо өөрчлөлтийг аль тоонд хуваах вэ?", "Which number is the change divided by now?"), [f"Eq({b}*(1 - {q(v/100)}), {a})", f"Eq({a}*(1 + {q(u/100)}), {b})"])


@G_.kind("figure", 2, [((5, 2), (5, 3)), ((4, 2), (5, 2)), ((5, 4), (4, 3))])
def _(x, y):
    a, b = x[0] * x[1], y[0] * y[1]
    d = abs(a - b)
    v = Q(d * 100, a)
    up = b > a
    X = x[0] + 2
    box = lambda x0, w, h: [(x0, 1), (x0 + w, 1), (x0 + w, 1 + h), (x0, 1 + h), (x0, 1)]
    return PP(f"Зүүн талын тэгш өнцөгтийг баруун талынх шиг болгож өөрчлөв. Талбай нь хэдэн хувиар {'ихэссэн' if up else 'багассан'} бэ?", f"The rectangle on the left is changed into the one on the right. By what percent did its area {'increase' if up else 'decrease'}?",
              v, [(Q(d * 100, b), "over-new-value"), (d, "difference-as-percent", ("Энэ нь нүдний тоо, хувь биш.", "That is a number of squares, not a percent.")), (Q(b * 100, a), "part-not-rest", ("Энэ нь шинэ талбай анхныхаа хэдэн хувь болохыг харуулж байна.", "That is the new area as a percent of the original.")), (v + 10, "arith")],
              (f"Талбай ${a}$ нүднээс ${b}$ нүд болов. ${F(d, a)} = {pc(v)}$.", f"The area went from ${a}$ to ${b}$ squares. ${F(d, a)} = {pc(v)}$."), ("Хоёр талбайг нүдээр тоолоорой.", "Count both areas in squares."), [f"Eq(Abs(Rational({y[0]}*{y[1]} - {x[0]}*{x[1]}, {x[0]}*{x[1]}))*100, {q(v)})"],
              fig=plane(x=(0, X + y[0] + 1), y=(0, max(x[1], y[1]) + 2), bare=True, paths=[box(1, *x), box(X, *y)]))


@G_.kind("explain", 2, [("$3$ дахин ихсэв", "becomes $3$ times as large", 3), ("хагас болов", "becomes half as large", Q(1, 2)), ("$2.5$ дахин ихсэв", "becomes $2.5$ times as large", Q(5, 2))])
def _(mn, en, m):
    v = abs(m - 1) * 100
    up = m > 1
    return PP(f"Нэг хэмжигдэхүүн {mn}. Энэ нь хэдэн хувиар {'өссөн' if up else 'буурсан'} гэсэн үг вэ?".replace("хагас болов", "хоёр дахин багасав"), f"A quantity {en}. By what percent did it {'increase' if up else 'decrease'}?",
              v, [(m * 100 if up else 200, "part-not-rest" if up else "arith", ("Энэ нь шинэ хэмжээ анхныхаа хэдэн хувь болохыг харуулж байна.", "That is the new amount as a percent of the original.") if up else ("$100\\%$-иас илүү хувиар буурах боломжгүй.", "Nothing can fall by more than $100\\%$.")), (m * 10 if up else 2, "decimal-shift"), (v / 10, "decimal-shift"), (v / 2, "arith")],
              (f"Анхных нь $100\\%$, шинэ нь ${pc(m*100)}$. Ялгавар нь ${pc(v)}$.", f"The original is $100\\%$ and the new amount is ${pc(m*100)}$. The difference is ${pc(v)}$."), ("Анхны хэмжээг $100$ гэж аваад үзээрэй.", "Try $100$ as the original amount."), [f"Eq(Abs(100*{q(m)} - 100), {q(v)})"])


# ---------------------------------------------------------------- G
W_ = Part("G", 2, ("Бүхлийг олох", "Finding the whole"),
          ("Мэдэгдэж байгаа хэсгээс $1\\%$ эсвэл $10\\%$-ийг олж болно.", "From the known part you can find $1\\%$ or $10\\%$."),
          ("Хэсэг ба түүний хувиас бүхлийг олох.", "Find the whole from a part and its percent."),
          ("Хэсгийг хувийн тоонд хувааж $1\\%$-ийг олоод, $100$-гаар үржүүлнэ.", "Divide the part by its percent to get $1\\%$, then multiply by $100$."))


@W_.kind("direct", 1, [(25, 16), (20, 13), (50, 37)])
def _(p, a):
    v = Q(a * 100, p)
    return P(f"Ямар тооны ${p}\\%$ нь ${a}$ вэ?", f"${p}\\%$ of which number is ${a}$?",
             v, [(Q(a * p, 100), "wrong-base", (f"${a}$ нь өөрөө үл мэдэгдэх тооны ${p}\\%$ юм.", f"${a}$ is itself ${p}\\%$ of the unknown number.")), (v - a, "rest-not-part"), (a + p, "percent-as-number"), (v / 10, "decimal-shift")],
             (f"$100\\%$ нь ${p}\\%$-иас ${100 // p}$ дахин их: ${a} \\cdot {100 // p} = {D(v)}$.", f"$100\\%$ is ${100 // p}$ times ${p}\\%$: ${a} \\cdot {100 // p} = {D(v)}$."), (f"$100\\%$ нь ${p}\\%$-иас хэд дахин их вэ?", f"How many times ${p}\\%$ is $100\\%$?"), [f"Eq(Rational({p},100)*{q(v)}, {a})"])


@W_.kind("figure", 1, [(5, 2, 24, "л", "l"), (4, 3, 54, "км", "km"), (10, 7, 42, "кг", "kg")])
def _(n, k, a, u, ue):
    one = Q(a, k)
    v = one * n
    return P(f"Зурвасыг тэнцүү хэсгүүдэд хуваажээ. Будсан хэсэг нь ${a}$ {u} бол бүтэн зурвас хэдэн {u} вэ?", f"The strip is cut into equal parts. The shaded part stands for ${a}$ {ue}. How many {ue} does the whole strip stand for?",
             v, [(one, "one-part"), (Q(a * k, n), "wrong-base", (f"${a}$ нь бүтэн зурвас биш, зөвхөн будсан хэсэг.", f"${a}$ is only the shaded part, not the whole strip.")), (a * n, "forgot-to-divide"), (v - a, "rest-not-part")],
             (f"Нэг хэсэг ${a} \\div {k} = {D(one)}$ {u}. ${D(one)} \\cdot {n} = {D(v)}$ {u}.", f"One part is ${a} \\div {k} = {D(one)}$ {ue}. ${D(one)} \\cdot {n} = {D(v)}$ {ue}."), ("Будсан нэг хэсэг хэд вэ?", "How much is one shaded part?"), [f"Eq(Rational({k},{n})*{q(v)}, {a})"], fig=(bar(n, k, bottom=f"{a} {u}"), bar(n, k, bottom=f"{a} {ue}")))


@W_.kind("reverse", 2, [(7, 21), (12, 60), (15, 9)])
def _(p, a):
    o = Q(a, p)
    v = o * 100
    return P(f"Хуримтлалынхаа ${p}\\%$ буюу ${a}$ мянган төгрөгөөр Дорж ном авав. Тэр хэдэн мянган төгрөг хуримтлуулсан байсан бэ?", f"Dorj spent ${p}\\%$ of his savings, which was ${a}$ thousand tugriks, on books. How many thousand tugriks had he saved?",
             v, [(v - a, "rest-not-part"), (Q(a * p, 100), "wrong-base", ("Хуримтлал зарцуулсан мөнгөнөөс их байх ёстой.", "The savings must be more than the money spent.")), (v / 10, "decimal-shift"), (a + 100 - p, "percent-as-number")],
             (f"$1\\%$ нь ${a} \\div {p} = {D(o)}$. $100\\%$ нь ${D(o)} \\cdot 100 = {D(v)}$ мянган төгрөг.", f"$1\\%$ is ${a} \\div {p} = {D(o)}$. $100\\%$ is ${D(o)} \\cdot 100 = {D(v)}$ thousand tugriks."), ("$1\\%$ нь хэдэн мянган төгрөг вэ?", "How many thousand tugriks is $1\\%$?"), [f"Eq(Rational({p},100)*{q(v)}, {a})"])


@W_.kind("multi-step", 2, [(60, 48), (75, 40), (35, 130)])
def _(p, r):
    v = Q(r * 100, 100 - p)
    return P(f"Ануу номынхоо ${p}\\%$-ийг уншсан бөгөөд ${r}$ хуудас үлджээ. Ном нийт хэдэн хуудастай вэ?", f"Anu has read ${p}\\%$ of her book and has ${r}$ pages left. How many pages does the book have?",
             v, [(Q(r * 100, p), "wrong-base", (f"${r}$ хуудас нь уншсан биш, үлдсэн хэсэг.", f"The ${r}$ pages are the part left, not the part read.")), (v - r, "rest-not-part", ("Энэ нь уншсан хуудасны тоо.", "That is the number of pages read.")), (Q(r * (100 + p), 100), "wrong-base"), (r + p, "percent-as-number")],
             (f"Үлдсэн нь $100\\% - {p}\\% = {100-p}\\%$. $1\\%$ нь ${r} \\div {100-p} = {D(Q(r, 100-p))}$, нийт ${D(Q(r, 100-p))} \\cdot 100 = {D(v)}$ хуудас.", f"The part left is $100\\% - {p}\\% = {100-p}\\%$. $1\\%$ is ${r} \\div {100-p} = {D(Q(r, 100-p))}$, so in all there are ${D(Q(r, 100-p))} \\cdot 100 = {D(v)}$ pages."), (f"${r}$ хуудас нь номын хэдэн хувь вэ?", f"What percent of the book is ${r}$ pages?"), [f"Eq({q(v)} - {q(v)}*Rational({p},100), {r})"])


@W_.kind("reverse", 3, [(20, 36000), (25, 45000), (40, 24000)])
def _(p, s):
    v = Q(s * 100, 100 - p)
    return P(f"Хүрэм ${p}\\%$ хямдраад ${big(s)}$ төгрөг болжээ. Хямдрахаас өмнө хэдэн төгрөг байсан бэ?", f"After ${p}\\%$ off, a jacket costs ${big(s)}$ tugriks. How many tugriks did it cost before?",
             v, [(Q(s * (100 + p), 100), "wrong-base", ("Хувь нь хямдарсан үнээс биш, анхны үнээс авагдсан.", "The percent was of the original price, not of the reduced one.")), (Q(s * (100 - p), 100), "wrong-base", ("Анхны үнэ нь илүү өндөр байх ёстой.", "The original price must be higher.")), (Q(s * 100, p), "rest-not-part", (f"${big(s)}$ төгрөг нь анхны үнийн ${100-p}\\%$.", f"${big(s)}$ tugriks is ${100-p}\\%$ of the original price.")), (v - s, "part-not-rest")],
             (f"${big(s)}$ нь анхны үнийн ${100-p}\\%$. $1\\%$ нь ${big(s)} \\div {100-p} = {big(Q(s, 100-p))}$, анхны үнэ ${big(v)}$ төгрөг.", f"${big(s)}$ is ${100-p}\\%$ of the original price. $1\\%$ is ${big(s)} \\div {100-p} = {big(Q(s, 100-p))}$, so the original price was ${big(v)}$ tugriks."), ("Төлсөн үнэ анхны үнийн хэдэн хувь вэ?", "What percent of the original price was paid?"), [f"Eq({v}*(1 - Rational({p},100)), {s})"])


@W_.kind("compare", 3, [(20, 14, 35, 21), (40, 32, 25, 24), (30, 27, 60, 48)])
def _(p, a, r, b):
    u, v = Q(a * 100, p), Q(b * 100, r)
    g, l = ("A", "B") if u > v else ("B", "A")
    d = abs(u - v)
    o = lambda n, x: f"${n}$, ${D(x)}$"
    return P(f"$A$ тооны ${p}\\%$ нь ${a}$, $B$ тооны ${r}\\%$ нь ${b}$. $A$, $B$ хоёрын аль нь хэдээр их вэ? Үсэг, тоог таслалаар зааглаж бичээрэй.", f"${p}\\%$ of $A$ is ${a}$ and ${r}\\%$ of $B$ is ${b}$. Which of $A$ and $B$ is larger, and by how much? Write the letter and the number with a comma between them.",
             o(g, d), [(o(l, d), "wrong-choice", ("Гарсан хоёр утгыг дахин жишээрэй. Их нь нөгөө нь.", "Compare the two results again. The other one is larger.")), (o("A" if a > b else "B", abs(a - b)), "one-step-only", ("Хэсгүүдийг биш, бүхлийг нь жишнэ.", "Compare the wholes, not the parts.")), (o(g, max(u, v)), "one-step-only", ("Энэ нь их тоо өөрөө. Ялгаврыг асуусан.", "That is the larger number itself. The difference was asked for.")), (o(g, d + 10), "arith")],
             (f"$A = {a} \\div {D(Q(p, 100))} = {D(u)}$, $B = {b} \\div {D(Q(r, 100))} = {D(v)}$. Ялгавар нь ${D(d)}$.", f"$A = {a} \\div {D(Q(p, 100))} = {D(u)}$ and $B = {b} \\div {D(Q(r, 100))} = {D(v)}$. The difference is ${D(d)}$."), ("$A$ ба $B$-г тус тусад нь олоорой.", "Find $A$ and $B$ separately."), [f"Eq(Rational({p},100)*{q(u)}, {a})", f"Eq(Rational({r},100)*{q(v)}, {b})", f"Eq(Abs({q(u)} - {q(v)}), {q(d)})"])


@W_.kind("modelling", 2, [(35, 14, "охид", "girls"), (45, 27, "хөвгүүд", "boys"), (52, 13, "охид", "girls")])
def _(p, a, s, se):
    v = Q(a * 100, p)
    if v.q != 1:
        p, a = 65, 26
        v = Q(40)
    o = ("хөвгүүн", "boys") if s == "охид" else ("охин", "girls")
    return P(f"Ангийн ${p}\\%$ буюу ${a}$ сурагч нь {s}. Ангид хэдэн {o[0]} байна вэ?", f"${p}\\%$ of a class, which is ${a}$ pupils, are {se}. How many {o[1]} are there?",
             v - a, [(v, "one-step-only", ("Энэ нь ангийн нийт сурагч.", "That is the whole class.")), (100 - p, "difference-as-percent", ("Энэ нь хувь, сурагчийн тоо биш.", "That is a percent, not a number of pupils.")), (abs(v - 2 * a), "arith"), (100 - a, "percent-as-number")],
             (f"$1\\%$ нь ${a} \\div {p} = {D(Q(a, p))}$, нийт ${D(v)}$ сурагч. ${D(v)} - {a} = {D(v-a)}$.", f"$1\\%$ is ${a} \\div {p} = {D(Q(a, p))}$, so the class has ${D(v)}$ pupils. ${D(v)} - {a} = {D(v-a)}$."), ("Эхлээд ангид нийт хэдэн сурагч байгааг олоорой.", "First find how many pupils are in the class."), [f"Eq(Rational({a},{a}+{q(v-a)})*100, {p})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдаа олох ба олон алхамтай бодлого", "Mistakes and problems with several steps"),
         ("Хувь бүр аль хэмжээнээс авагдсаныг шалгана.", "Check which amount each percent is taken of."),
         ("Хувийн түгээмэл алдааг засаж, олон алхамтай бодлого бодох.", "Correct the usual mistakes with percents and solve problems with several steps."),
         ("Юу нь $100\\%$ болохыг алхам бүрт бичнэ.", "At every step write down what is $100\\%$."))


@H.kind("find-the-mistake", 1, [(5, 60000), (8, 25000), (3, 40000)])
def _(p, n):
    w, v = n * Q(p, 10), n * Q(p, 100)
    return P(f"Билгүүн ${big(n)}$ төгрөгийн ${p}\\%$-ийг ${D(Q(p, 10))} \\cdot {big(n)} = {big(w)}$ гэж бодов. Алдааг нь засаад зөв хариуг төгрөгөөр бичээрэй.", f"Bilguun worked out ${p}\\%$ of ${big(n)}$ tugriks as ${D(Q(p, 10))} \\cdot {big(n)} = {big(w)}$. Correct the mistake and write the right answer in tugriks.",
             v, [(w, "repeats-mistake"), (v / 10, "decimal-shift"), (n - v, "rest-not-part"), (n - p, "percent-as-number")],
             (f"${p}\\%$ нь ${D(Q(p, 10))}$ биш, ${D(Q(p, 100))}$. ${D(Q(p, 100))} \\cdot {big(n)} = {big(v)}$ төгрөг.", f"${p}\\%$ is not ${D(Q(p, 10))}$ but ${D(Q(p, 100))}$. ${D(Q(p, 100))} \\cdot {big(n)} = {big(v)}$ tugriks."), (f"$10\\%$ нь ${big(Q(n, 10))}$ төгрөг. ${p}\\%$ үүнээс их байж болох уу?", f"$10\\%$ is ${big(Q(n, 10))}$ tugriks. Can ${p}\\%$ be more than that?"), [f"Eq(Rational({p},100)*{n}, {v})", f"Ne({q(w)}, {q(v)})"])


@H.kind("find-the-mistake", 1, [(12, 18, 40), (6, 24, 20), (9, 11, 45)])
def _(a, b, v):
    n = a + b
    w = Q(a * 100, b)
    return PP(f"Багт ${a}$ хөвгүүн, ${b}$ охин бий. Сүхээ «${F(a, b)}$-ийг хувь болговол хөвгүүдийн эзлэх хувь гарна» гэв. Түүний алдааг засаж, хөвгүүдийн эзлэх хувийг олоорой.".replace(f"${F(a, b)}$-ийг", f"${F(a, b)}$ бутархайг"), f"A team has ${a}$ boys and ${b}$ girls. Sukhee says: “Turn ${F(a, b)}$ into a percent and you get the percent of boys.” Correct him and find the percent of boys.",
              v, [(w, "repeats-mistake"), (100 - v, "rest-not-part"), (a, "difference-as-percent"), (b - a, "difference-as-percent")],
              (f"Хөвгүүдийг охидод биш, нийт ${a} + {b} = {n}$ сурагчид хуваана: ${F(a, n)} = {v}\\%$.", f"Divide by all ${a} + {b} = {n}$ pupils, not by the girls: ${F(a, n)} = {v}\\%$."), ("Бүхэл нь хэд вэ?", "What is the whole?"), [f"Eq(Rational({a},{a}+{b})*100, {v})", f"Ne(Rational({a},{b})*100, {v})"])


@H.kind("find-the-mistake", 2, [(40, 50, 20), (50, 80, "37.5"), (20, 40, 50)])
def _(a, b, w):
    d = b - a
    v = Q(d * 100, a)
    return PP(f"Анги ${a}$ ном цуглуулахаар төлөвлөөд ${b}$ ном цуглуулжээ. Номин «төлөвлөснөөс ${F(d, b)} = {w}\\%$-иар илүү» гэв. Зөв хувийг бичээрэй.", f"A class planned to collect ${a}$ books and collected ${b}$. Nomin says: “That is ${F(d, b)} = {w}\\%$ more than planned.” Write the right percent.",
              v, [(Q(w), "repeats-mistake"), (d, "difference-as-percent"), (Q(b * 100, a), "part-not-rest", ("Энэ нь цуглуулсан ном төлөвлөснийхөө хэдэн хувь болохыг харуулж байна.", "That is the number collected as a percent of the plan.")), (v / 2, "arith")],
              (f"Төлөвлөсөн тоотой жишиж байгаа тул {W(a, 'dat')} хуваана: ${F(d, a)} = {pc(v)}$.", f"It is compared with the plan, so divide by ${a}$: ${F(d, a)} = {pc(v)}$."), ("«Төлөвлөснөөс» гэдэг үг юуг $100\\%$ гэж авахыг заана.", "The words “than planned” say what is $100\\%$."), [f"Eq(Rational({b}-{a},{a})*100, {q(v)})", f"Eq(Rational({b}-{a},{b})*100, {q(Q(w))})"])


@H.kind("find-the-mistake", 2, [(25, 12), (20, 30), (40, 18)])
def _(p, a):
    v = Q(a * 100, p)
    w = Q(a * p, 100)
    return P(f"«Замын ${p}\\%$ нь ${a}$ км. Бүх зам хэдэн километр вэ?» гэсэн бодлогыг Марал ${D(Q(p, 100))} \\cdot {a} = {D(w)}$ гэж бодов. Зөв хариуг бичээрэй.", f"“${p}\\%$ of a road is ${a}$ km. How many kilometres is the whole road?” Maral answered ${D(Q(p, 100))} \\cdot {a} = {D(w)}$. Write the right answer.",
             v, [(w, "repeats-mistake"), (v - a, "rest-not-part"), (a + w, "wrong-base"), (v / 10, "decimal-shift")],
             (f"Бүх зам ${a}$ км-ээс урт байх ёстой. ${a}$ нь хэсэг тул хувьд хуваана: ${a} \\div {D(Q(p, 100))} = {D(v)}$ км.", f"The whole road must be longer than ${a}$ km. ${a}$ is the part, so divide by the percent: ${a} \\div {D(Q(p, 100))} = {D(v)}$ km."), (f"Бүх зам ${a}$ км-ээс богино байж болох уу?", f"Can the whole road be shorter than ${a}$ km?"), [f"Eq(Rational({p},100)*{q(v)}, {a})", f"{q(w)} < {a}"])


EXP = [("Хоол", "Food"), ("Түлээ", "Firewood"), ("Хувцас", "Clothes"), ("Бусад", "Other")]


@H.kind("figure", 3, [((45, 20, 25, 15), 2), ((40, 15, 30, 25), 0), ((50, 20, 15, 20), 1)])
def _(ps, i):
    ex = sum(ps) - 100
    v = ps[i] - ex
    t = rows([("Зардал", "Expense"), ("Хувь", "Percent")], [[EXP[j], f"${ps[j]}\\%$"] for j in range(4)])
    return PP(f"Айл сарын бүх зардлаа хувиар бичжээ. «{EXP[i][0]}» мөрийн хувь буруу, нөгөө гурван мөр нь зөв. Тэнд ямар хувь байх ёстой вэ?{t[0]}", f"A family wrote all its monthly expenses in percents. The percent for “{EXP[i][1]}” is wrong and the other three rows are right. What percent should be there?{t[1]}",
              v, [(ps[i], "repeats-mistake", ("Энэ нь хүснэгтэд байгаа буруу хувь.", "That is the wrong percent in the table.")), (ps[i] + ex, "arith", ("Нийлбэр $100\\%$-иас их байгаа тул багасгана.", "The sum is over $100\\%$, so it must get smaller.")), (ex, "one-step-only", ("Энэ нь илүү гарсан хэсэг.", "That is only the extra.")), (100 - v, "rest-not-part")],
              (f"Үлдсэн гурван мөрийн нийлбэр ${' + '.join(str(p) for j, p in enumerate(ps) if j != i)} = {sum(ps) - ps[i]}$. $100\\% - {sum(ps) - ps[i]}\\% = {v}\\%$.", f"The other three rows make ${' + '.join(str(p) for j, p in enumerate(ps) if j != i)} = {sum(ps) - ps[i]}$. $100\\% - {sum(ps) - ps[i]}\\% = {v}\\%$."), ("Бүх зардал нийлээд хэдэн хувь байх ёстой вэ?", "What percent must all the expenses make together?"), [f"Eq({v} + {'+'.join(str(p) for j, p in enumerate(ps) if j != i)}, 100)"])


@H.kind("multi-step", 3, [(120, 45, 50), (200, 60, 15), (80, 55, 25)])
def _(n, p, r):
    g = Q(n * p, 100)
    v = Q(g * r, 100)
    if v.q != 1:
        r = 25 if g % 4 == 0 else 50
        v = Q(g * r, 100)
    return P(f"Зуслангийн ${n}$ хүүхдийн ${p}\\%$ нь охид. Охидын ${r}\\%$ нь сэлж чадна. Хэдэн охин сэлж чадах вэ?", f"${p}\\%$ of the ${n}$ children at a camp are girls. ${r}\\%$ of the girls can swim. How many girls can swim?",
             v, [(Q(n * r, 100), "wrong-base", (f"${r}\\%$-ийг бүх хүүхдээс биш, охидоос авна.", f"Take ${r}\\%$ of the girls, not of all the children.")), (g, "one-step-only", ("Энэ нь бүх охидын тоо.", "That is the number of all the girls.")), (g - v, "rest-not-part"), (Q(n * abs(p - r), 100), "added-percents")],
             (f"Охид: ${D(Q(p, 100))} \\cdot {n} = {D(g)}$. Сэлж чаддаг нь: ${D(Q(r, 100))} \\cdot {D(g)} = {D(v)}$.", f"Girls: ${D(Q(p, 100))} \\cdot {n} = {D(g)}$. Those who swim: ${D(Q(r, 100))} \\cdot {D(g)} = {D(v)}$."), (f"${r}\\%$ нь аль тооны хувь вэ?", f"${r}\\%$ of which number?"), [f"Eq({n}*Rational({p},100)*Rational({r},100), {q(v)})"])


@H.kind("find-the-mistake", 3, [(20, 50, 30, 20), (10, 60, 40, 10), (25, 80, 25, 40)])
def _(a, p, b, r):
    x, y = Q(a * p, 100), Q(b * r, 100)
    v = (x + y) * 100 / (a + b)
    return PP(f"${a}$ сурагчтай $A$ ангийн ${p}\\%$, ${b}$ сурагчтай $B$ ангийн ${r}\\%$ нь нохойтой. Ганаа «хоёр ангийн нийт сурагчдын ${p}\\% + {r}\\% = {p+r}\\%$ нь нохойтой» гэв. Зөв хувийг олоорой.", f"${p}\\%$ of class $A$, which has ${a}$ pupils, and ${r}\\%$ of class $B$, which has ${b}$ pupils, own a dog. Ganaa says: “${p}\\% + {r}\\% = {p+r}\\%$ of all the pupils in the two classes own a dog.” Find the right percent.",
              v, [(p + r, "repeats-mistake"), (Q(p + r, 2) if Q(p + r, 2) != v else p, "added-percents", ("Хоёр ангийн сурагчийн тоо өөр тул хувиудын дундаж тохирохгүй.", "The classes differ in size, so the average of the percents does not work.") if a != b else ("Энэ нь зөвхөн $A$ ангийн хувь.", "That is only class $A$.")), (x + y, "difference-as-percent", ("Энэ нь нохойтой сурагчдын тоо.", "That is the number of pupils with a dog.")), (abs(p - r), "added-percents")],
              (f"$A$: ${D(x)}$ сурагч, $B$: ${D(y)}$ сурагч. ${F(D(x+y), a+b)} = {pc(v)}$. Хувиуд өөр өөр бүхлээс авагдсан тул нэмж болохгүй.", f"$A$: ${D(x)}$ pupils, $B$: ${D(y)}$ pupils. ${F(D(x+y), a+b)} = {pc(v)}$. The percents are of different wholes, so they cannot be added."), ("Анги бүрт хэдэн сурагч нохойтойг эхлээд олоорой.", "First find how many pupils own a dog in each class."), [f"Eq(({a}*Rational({p},100) + {b}*Rational({r},100))/({a}+{b})*100, {q(v)})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Зураг зурж, хэсэг бүрийн хувийг бичээрэй.", "Draw a picture and write the percent of each part."),
         ("Хувийн тухай бүх мэдлэгээ нэгтгэн хэрэглэх.", "Use everything about percents together."),
         ("Мэдэгдэж байгаа тоо хэдэн хувьд харгалзахыг олно.", "Find which percent the known number stands for."))


@X.kind("multi-step", 4, [(60, 6), (45, 6), (35, 12)])
def _(p, d):
    o = 100 - p
    g = abs(p - o)
    v = Q(d * 100, g)
    boys = v * p / 100
    more, less = (("хөвгүүд", "охидоос", "boys", "girls") if p > o else ("охид", "хөвгүүдээс", "girls", "boys"))[:2], None
    me = ("boys", "girls") if p > o else ("girls", "boys")
    return P(f"Уралдаанд оролцогчдын ${p}\\%$ нь хөвгүүд, бусад нь охид. {more[0].capitalize()} {more[1]} ${d}$-аар олон. Нийт хэдэн хүүхэд оролцсон бэ?".replace(f"${d}$-аар", W(d, "ins")), f"${p}\\%$ of the children in a race are boys and the rest are girls. There are ${d}$ more {me[0]} than {me[1]}. How many children are in the race?",
             v, [(Q(d * 100, p), "wrong-base", (f"${d}$ нь хөвгүүдийн тоо биш, ялгавар.", f"${d}$ is the difference, not the number of boys.")), (Q(d * 100, o), "wrong-base", (f"${d}$ нь охидын тоо биш, ялгавар.", f"${d}$ is the difference, not the number of girls.")), (boys, "one-step-only", ("Энэ нь зөвхөн хөвгүүдийн тоо.", "That is only the number of boys.")), (v - boys, "one-step-only", ("Энэ нь зөвхөн охидын тоо.", "That is only the number of girls.")), (v / 2, "arith")],
             (f"Охид ${o}\\%$. Ялгавар ${max(p, o)}\\% - {min(p, o)}\\% = {g}\\%$, энэ нь ${d}$ хүүхэд. $1\\%$ нь ${d} \\div {g} = {D(Q(d, g))}$, нийт ${D(v)}$.", f"Girls are ${o}\\%$. The difference is ${max(p, o)}\\% - {min(p, o)}\\% = {g}\\%$, which is ${d}$ children. $1\\%$ is ${d} \\div {g} = {D(Q(d, g))}$, so there are ${D(v)}$ in all."), ("Хөвгүүд, охидын хувийн ялгавар хэд вэ?", "What is the difference between the percents of boys and girls?"), [f"Eq(Abs({q(v)}*Rational({p},100) - {q(v)}*Rational(100-{p},100)), {d})", f"Eq(Mod({q(v)}*{p}, 100), 0)"])


@X.kind("reverse", 5, [(25, 40, 90), (40, 50, 36), (20, 75, 30)])
def _(p, r, m):
    k = Q((100 - p) * (100 - r), 100)
    v = m * 100 / k
    return P(f"Аялагч эхний өдөр замын ${p}\\%$-ийг, хоёр дахь өдөр үлдсэн замын ${r}\\%$-ийг туулжээ. Одоо ${m}$ км үлдсэн. Бүх зам хэдэн километр вэ?", f"On the first day a traveller covers ${p}\\%$ of the way, and on the second day ${r}\\%$ of what is left. Now ${m}$ km remain. How many kilometres is the whole way?",
             v, [(Q(m * 100, 100 - p - r) if p + r < 100 else m * 2, "added-percents", (f"${r}\\%$ нь бүх замын биш, үлдсэн замын хувь.", f"${r}\\%$ is of what is left, not of the whole way.")), (Q(m * 100, 100 - r), "one-step-only", ("Энэ нь эхний өдрийн дараа үлдсэн зам.", "That is what was left after the first day.")), (v - m, "rest-not-part", ("Энэ нь туулсан зам.", "That is the distance covered.")), (Q(m * 100, r), "wrong-base")],
             (f"Хоёр дахь өдрийн эхэнд ${m} \\div {D(Q(100-r, 100))} = {D(Q(m*100, 100-r))}$ км байсан. Энэ нь бүх замын ${100-p}\\%$: ${D(Q(m*100, 100-r))} \\div {D(Q(100-p, 100))} = {D(v)}$ км.", f"At the start of the second day there were ${m} \\div {D(Q(100-r, 100))} = {D(Q(m*100, 100-r))}$ km left. That is ${100-p}\\%$ of the way: ${D(Q(m*100, 100-r))} \\div {D(Q(100-p, 100))} = {D(v)}$ km."), ("Сүүлээс нь буцааж бодоорой.", "Work backwards from the end."), [f"Eq({q(v)}*(1 - Rational({p},100))*(1 - Rational({r},100)), {m})"])


@X.kind("explain", 4, [80, 50, 40])
def _(p):
    v = Q(10000, p)
    return PP(f"$A$ тоо нь $B$ тооны ${p}\\%$. Тэгвэл $B$ тоо нь $A$ тооны хэдэн хувь вэ?", f"The number $A$ is ${p}\\%$ of the number $B$. What percent of $A$ is $B$?",
              v, [(200 - p, "added-percents", ("Хоёр хувь өөр өөр тооноос авагдсан.", "The two percents are of different numbers.")), (100 - p if p != 50 else 100, "rest-not-part" if p != 50 else "arith"), (p, "wrong-base"), (100 + p, "added-percents")],
              (f"$B = 100$ гэвэл $A = {p}$. ${F(100, p)} = {D(v/100)} = {pc(v)}$.", f"Take $B = 100$, then $A = {p}$. ${F(100, p)} = {D(v/100)} = {pc(v)}$."), ("$B$-г $100$ гэж аваарай.", "Take $100$ for $B$."), [f"Eq(Rational({p},100)*{q(v/100)}, 1)"])


PARTS = [A, B, C, D_, E, G_, W_, H, X]
