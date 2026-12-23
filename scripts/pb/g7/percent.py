# -*- coding: utf-8 -*-
"""Grade 7 · Percent applications.

Skill: tell which of part, whole and percent is missing, turn a percent change
into a multiplier, and use both for prices, tax, simple interest and error.
What goes wrong: 5% written as 0.5, change divided by the new value, percents
of different wholes added, a change undone with the same percent, months used
as years, error divided by the measured value.
Can do it: follow a price through several changes forwards and backwards, and
say what each percent is a percent of.
"""
from bank_kit import WHY, F, Part, W, big, plane, rat, table
from bank_kit import P as _P
from sympy import Rational as Q

UNIT, PREFIX = "percent-applications", "g7-pc"
TITLE = ("Хувь ба түүний хэрэглээ", "Percent Applications")
BLURB = ("Хэсэг, бүхэл, хувийг олох, хувийн өөрчлөлт ба үржүүлэгч, дараалсан өөрчлөлт, хямдрал ба татвар, энгийн хүү, хувийн алдаа.",
         "Finding a part, a whole or a percent, percent change and multipliers, repeated changes, discount and tax, simple interest and percent error.")
MASTERY = {
    "skill": ("Хэсэг, бүхэл, хувийн аль нь үл мэдэгдэхийг таньж олно. Хувийн өөрчлөлтийг үржүүлэгчээр илэрхийлж үнэ, татвар, хүү, алдааны бодлогод ашиглана.",
              "Tell which of part, whole and percent is missing and find it, and use multipliers for price changes, tax, interest and error."),
    "mistakes": [
        ("$5\\%$-ийг $0.5$ гэж бичих.", "Writing $5\\%$ as $0.5$."),
        ("Өөрчлөлтийг анхны утгад биш, шинэ утгад хуваах.", "Dividing a change by the new value instead of the original."),
        ("Дараалсан хувиудыг шууд нэмэх.", "Adding percents that follow one another."),
        ("Буурсан үнийг ижил хувиар өсгөхөд анхны үнэ гарна гэж бодох.", "Thinking that the same percent up undoes the percent down."),
        ("Энгийн хүүд сарын тоог жилээр авах.", "Using months as if they were years in simple interest."),
    ],
    "canDo": ("Үнийг хэд хэдэн өөрчлөлтөөр урагш, буцааж тооцоолж, хувь бүр аль дүнгээс авсныг тайлбарлана.",
              "Follow a price through several changes in both directions and say what each percent is taken of."),
}
WHY.update({
    "decimal-shift": ("Хувийг аравтын бутархай болгохдоо $100$-д хуваана.", "To write a percent as a decimal, divide by $100$."),
    "rest-not-part": ("Энэ нь үлдсэн хэсэг.", "That is the part that is left."),
    "part-not-rest": ("Энэ нь зөвхөн өөрчлөлтийн хэмжээ.", "That is only the amount of the change."),
    "divided-instead": ("Хуваах, үржүүлэх үйлдлийг сольжээ.", "Multiplying and dividing were swapped."),
    "wrong-base": ("Хувийг буруу дүнгээс авчээ.", "The percent was taken of the wrong amount."),
    "over-new-value": ("Өөрчлөлтийг шинэ утгад хуваажээ. Анхны утгад хуваана.", "The change was divided by the new value. Divide by the original."),
    "difference-as-percent": ("Энэ нь хоёр тооны ялгавар, хувь биш.", "That is the difference of the numbers, not a percent."),
    "added-percents": ("Хувиудыг шууд нэмж, хасаж болохгүй: тэдгээр нь өөр өөр дүнгээс авагдсан.", "The percents cannot simply be added: they are taken of different amounts."),
    "same-percent-back": ("Ижил хувь буцаахад хүрэхгүй: суурь дүн нь өөрчлөгдсөн.", "The same percent does not undo the change: the base is different."),
    "direction": ("Өссөн, буурсныг андуурчээ.", "Up and down were mixed up."),
    "one-step-only": ("Бодолт дутуу байна. Дараагийн алхмыг хийгээрэй.", "The work stops too early. One more step is needed."),
    "forgot-principal": ("Хүүг олжээ. Үндсэн дүнг нэмнэ.", "That is the interest. Add the principal."),
    "months-as-years": ("Хугацааг жилээр илэрхийлэх ёстой.", "The time must be in years."),
    "ignored-time": ("Хугацааг тооцоогүй байна.", "The time was left out."),
    "over-measured": ("Алдааг бодит утгад хуваана, хэмжсэн утгад биш.", "Divide the error by the true value, not the measured one."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-choice": ("Хоёр утгыг тус тусад нь бодоод жишээрэй.", "Work out both values, then compare."),
    "wrong-label": ("Аль тоо өгөгдсөн, аль нь асуусан болохыг дахин уншаарай.", "Read again which numbers are given and which is asked for."),
    "wrong-reason": ("Энэ нь энд гарсан алдаа биш.", "That is not the mistake made here."),
})


# --- helpers ---------------------------------------------------------------
def P(mn, en, ans, wrong, why, hint, check, fig=None):
    return _P(mn, en, ans, [w for w in wrong if w[0] is not None], why, hint, check, fig)


def D(v):
    """An exact number: whole, short decimal, or a fraction when the decimal never ends."""
    v = Q(v)
    if v.q == 1:
        return big(v)
    d = v.q
    for p in (2, 5):
        while d % p == 0:
            d //= p
    if d != 1:
        return rat(v)
    return ("-" if v < 0 else "") + f"{float(abs(v)):.6f}".rstrip("0")


def q(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def U(v, mn, en):
    return (f"${D(v)}$ {mn}", f"${D(v)}$ {en}")


def whole(v, mn, en):
    return U(v, mn, en) if Q(v).q == 1 and v > 0 else None


def T(v):
    """Money: whole tugriks only."""
    return whole(Q(v), "төгрөг", "tugriks")


def pc(v):
    return f"{D(v)}\\%"


def PC(v):
    return f"${pc(v)}$" if v > 0 and "frac" not in D(v) else None


def chg(v):
    """A percent change as a phrase: +15 -> «$15\\%$-иар өссөн»."""
    return (f"${pc(abs(v))}$-иар {'өссөн' if v > 0 else 'буурсан'}", f"{'up' if v > 0 else 'down'} ${pc(abs(v))}$")


def mul(p):
    return 1 + Q(p) / 100


def trow(x, y, xs, ys):
    return tuple(table([x[k], *xs], [[y[k], *ys]]) for k in (0, 1))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хэсэг, бүхэл, хувь", "Part, whole and percent"),
         ("Хэсэг нь хувийг бүхлээр үржүүлсэнтэй тэнцүү. Аль нь үл мэдэгдэж байгааг эхлээд тогтооно.", "Part equals percent times whole. Decide first which of them is missing."),
         ("Хэсэг, бүхэл, хувийн аль нэгийг нөгөө хоёроор нь олох.", "Find any one of part, whole and percent from the other two."),
         ("Хувийг аравтын бутархай болгоод хэсэг $=$ хувь $\\cdot$ бүхэл тэгшитгэлд орлуулна.", "Write the percent as a decimal and put it into part $=$ percent $\\cdot$ whole."))


@A.kind("direct", 1, [("35", 240), ("12", 350), ("7.5", 400)])
def _(p, n):
    v = Q(p) * n / 100
    return P(f"{W(n, 'gen')} ${p}\\%$-ийг олоорой.", f"Find ${p}\\%$ of ${n}$.",
             f"${D(v)}$", [(f"${D(v*10)}$", "decimal-shift"), (f"${D(n-v)}$", "rest-not-part"), (f"${D(v/10)}$", "decimal-shift")],
             (f"${p}\\% = {D(Q(p)/100)}$. ${D(Q(p)/100)} \\cdot {n} = {D(v)}$.",) * 2, ("Хувийг $100$-д хувааж аравтын бутархай болгоорой.", "Divide the percent by $100$ to get a decimal."), [f"Eq({q(p)}/100*{n}, {q(v)})"])


@A.kind("reverse", 2, [(24, 18), (35, 42), (150, 96)])
def _(p, a):
    v = Q(a * 100, p)
    return P(f"Нэг тооны ${p}\\%$ нь ${a}$. Тэр тоог олоорой.", f"${p}\\%$ of a number is ${a}$. Find the number.",
             f"${D(v)}$", [(f"${D(Q(a*p, 100))}$", "divided-instead"), (f"${D(v/10)}$", "decimal-shift"), (f"${D(a*mul(p))}$", "wrong-base")],
             (f"Тоог $n$ гэвэл ${D(Q(p, 100))}n = {a}$, $n = {a} \\div {D(Q(p, 100))} = {D(v)}$.", f"Call the number $n$: ${D(Q(p, 100))}n = {a}$, so $n = {a} \\div {D(Q(p, 100))} = {D(v)}$."),
             (f"Тоо {W(a, 'abl')} их байх уу, бага байх уу?", f"Is the number larger or smaller than ${a}$?"), [f"Eq(Rational({p},100)*{q(v)}, {a})"])


@A.kind("direct", 1, [(60, 21), (40, 18), (72, 54)])
def _(n, a):
    v = Q(a * 100, n)
    return P(f"Анужин ${n}$ бодлогоос ${a}$ бодлогыг зөв бодов. Хэдэн хувийг нь зөв бодсон бэ?", f"Anujin solved ${a}$ of ${n}$ problems correctly. What percent is that?",
             PC(v), [(PC(100 - v), "rest-not-part"), (PC(a), "difference-as-percent", ("Энэ нь бодлогын тоо, хувь биш.", "That is the number of problems, not a percent.")), (PC(Q(a * 100, n - a)), "wrong-base", ("Нийт бодлогын тоонд хуваана.", "Divide by the number of all problems.")), (PC(n - a), "difference-as-percent")],
             (f"${F(a, n)} = {D(v/100)} = {pc(v)}$.",) * 2, ("Хэсгийг бүхэлд хуваана.", "Divide the part by the whole."), [f"Eq(Rational({a},{n})*100, {q(v)})"])


CLUB = [("Шатар", "Chess"), ("Бөх", "Wrestling"), ("Дуу", "Singing"), ("Зураг", "Art")]


@A.kind("figure", 2, [([12, 9, 6, 3], 1), ([14, 8, 10, 18], 0), ([7, 5, 4, 9], 3)])
def _(vs, i):
    n = sum(vs)
    v = Q(vs[i] * 100, n)
    f = tuple({"mode": "barChart", "barChart": {"categories": [{"label": CLUB[j][k], "value": vs[j]} for j in range(4)], "step": 5 if max(vs) > 9 else 2, "unit": ("сурагч", "students")[k]}} for k in (0, 1))
    return P(f"Диаграмм дугуйлан тус бүрийн сурагчдын тоог харуулна. Нийт сурагчдын хэдэн хувь нь «{CLUB[i][0]}» дугуйланд явдаг вэ?", f"The chart shows the number of students in each club. What percent of all the students are in the {CLUB[i][1]} club?",
             PC(v), [(PC(vs[i]), "difference-as-percent", ("Энэ нь сурагчдын тоо, хувь биш.", "That is the number of students, not a percent.")), (PC(Q(vs[i] * 100, n - vs[i])), "wrong-base", ("Нийт сурагчийн тоонд хуваана.", "Divide by the number of all the students.")), (PC(100 - v), "rest-not-part"), (PC(25), "wrong-base", ("Дөрвөн дугуйлан ижил олон сурагчтай биш.", "The four clubs are not the same size."))],
             (f"Нийт: ${' + '.join(map(str, vs))} = {n}$. ${F(vs[i], n)} = {pc(v)}$.", f"In total: ${' + '.join(map(str, vs))} = {n}$. ${F(vs[i], n)} = {pc(v)}$."), ("Эхлээд нийт хэдэн сурагч байгааг олоорой.", "First find how many students there are in total."), [f"Eq({vs[i]}*100/({'+'.join(map(str, vs))}), {q(v)})"], fig=f)


@A.kind("compare", 2, [(36, 75, 75, 36), (60, 35, 35, 64), (8, 450, 15, 220)])
def _(p, a, r, b):
    u, v = Q(p * a, 100), Q(r * b, 100)
    d = abs(u - v)
    eq = ("тэнцүү", "they are equal")
    o1, o2 = (f"эхнийх нь их, ялгавар ${D(d or 39)}$", f"the first is larger, by ${D(d or 39)}$"), (f"хоёр дахь нь их, ялгавар ${D(d or 39)}$", f"the second is larger, by ${D(d or 39)}$")
    good = eq if u == v else o1 if u > v else o2
    by = abs(r - p)  # the wrong comparison: the percents themselves
    pcs = (f"хоёр дахь нь их, ялгавар ${by}$", f"the second is larger, by ${by}$") if r > p else (f"эхнийх нь их, ялгавар ${by}$", f"the first is larger, by ${by}$")
    if u == v:
        o2 = (f"хоёр дахь нь их, ялгавар ${D(abs(b - v))}$", f"the second is larger, by ${D(abs(b - v))}$")
    return P(f"{W(a, 'gen')} ${p}\\%$ ба {W(b, 'gen')} ${r}\\%$-ийг жишээрэй. Тэнцүү биш бол ялгаврыг нь олоорой.", f"Compare ${p}\\%$ of ${a}$ with ${r}\\%$ of ${b}$. If they are not equal, find the difference.",
             good, [(t, "wrong-choice") for t in (eq, o1, o2) if t != good] + [(pcs, "difference-as-percent", ("Хувиудыг биш, гарсан утгуудыг жишнэ.", "Compare the results, not the percents."))],
             (f"${D(Q(p, 100))} \\cdot {a} = {D(u)}$, ${D(Q(r, 100))} \\cdot {b} = {D(v)}$. " + ("Хоёул адил." if u == v else f"Ялгавар нь ${D(d)}$."), f"${D(Q(p, 100))} \\cdot {a} = {D(u)}$ and ${D(Q(r, 100))} \\cdot {b} = {D(v)}$. " + ("They are the same." if u == v else f"The difference is ${D(d)}$.")),
             ("Их хувь үргэлж их утга өгөхгүй. Хоёуланг нь бодоорой.", "A larger percent does not always give a larger result. Work out both."), [f"Eq(Abs(Rational({p*a},100) - Rational({r*b},100)), {q(d)})"])


@A.kind("modelling", 2, [(60, 84), (80, 92), (250, 235)])
def _(n, a):
    v = Q(a * 100, n)
    return P(f"Мужааны цех сард ${n}$ ширээ хийхээр төлөвлөөд ${a}$ ширээ хийжээ. Төлөвлөгөө хэдэн хувиар биелсэн бэ?", f"A workshop planned to make ${n}$ tables in a month and made ${a}$. What percent of the plan was completed?",
             PC(v), [(PC(abs(v - 100)), "part-not-rest", ("Энэ нь төлөвлөгөөнөөс зөрсөн хувь.", "That is only the percent above or below the plan.")), (PC(Q(n * 100, a)), "divided-instead", ("Төлөвлөсөн тоонд хуваана.", "Divide by the planned number.")), (PC(abs(a - n)), "difference-as-percent"), (PC(200 - v), "direction")],
             (f"${F(a, n)} = {D(v/100)} = {pc(v)}$. " + ("Төлөвлөснөөс их тул $100\\%$-иас давна." if v > 100 else "Төлөвлөснөөс бага тул $100\\%$-д хүрэхгүй."), f"${F(a, n)} = {D(v/100)} = {pc(v)}$. " + ("More than planned, so it is above $100\\%$." if v > 100 else "Less than planned, so it is below $100\\%$.")),
             ("Энд бүхэл нь төлөвлөсөн тоо.", "Here the whole is the planned number."), [f"Eq(Rational({a},{n})*100, {q(v)})"])


@A.kind("multi-step", 3, [(600, 45, 20), (800, 55, 15), (500, 48, 25)])
def _(n, p, r):
    g = Q(n * p, 100)
    v = g * r / 100
    return P(f"Сургууль ${n}$ сурагчтай, ${p}\\%$ нь охид. Охидын ${r}\\%$ нь шатар тоглодог. Хэдэн охин шатар тоглодог вэ?", f"A school has ${n}$ students and ${p}\\%$ of them are girls. ${r}\\%$ of the girls play chess. How many girls play chess?",
             whole(v, "охин", "girls"), [(whole(Q(n * r, 100), "охин", "girls"), "wrong-base", (f"${r}\\%$-ийг бүх сурагчаас биш, охидоос авна.", f"Take ${r}\\%$ of the girls, not of all the students.")), (whole(Q(n * (p - r), 100), "охин", "girls"), "added-percents"), (whole(g, "охин", "girls"), "one-step-only", ("Энэ нь бүх охидын тоо.", "That is the number of all the girls.")), (whole(Q(n * (p + r), 100), "охин", "girls"), "added-percents")],
             (f"Охид: ${D(Q(p, 100))} \\cdot {n} = {g}$. Шатарчид: ${D(Q(r, 100))} \\cdot {g} = {v}$.", f"Girls: ${D(Q(p, 100))} \\cdot {n} = {g}$. Chess players: ${D(Q(r, 100))} \\cdot {g} = {v}$."), (f"${r}\\%$ нь аль тооны хувь вэ?", f"${r}\\%$ of which number?"), [f"Eq({n}*Rational({p},100)*Rational({r},100), {v})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дасгал: зохиох алхам", "Drill: setting up"),
         ("Зөвхөн асуусан алхмыг хийнэ. Бүтэн бодох хэрэггүй.", "Do only the step asked for. Do not solve the whole problem."),
         ("Үл мэдэгдэх хэмжигдэхүүн, үржүүлэгч, хуваарийг зөв сонгох.", "Choose the right unknown, multiplier and denominator."),
         ("Хувь бүрийн ард «юуны хувь вэ?» гэж асуугаарай.", "After every percent ask: percent of what?"))
PART, WHOLE, PERC = ("хэсэг", "the part"), ("бүхэл", "the whole"), ("хувь", "the percent")


@B.kind("stripped-drill", 1, [("Ангийн $40\\%$ буюу $12$ сурагч нь охид. Ангид нийт хэдэн сурагч байна вэ?", "$40\\%$ of a class, which is $12$ students, are girls. How many students are in the class?", WHOLE, "Eq(12/Rational(40,100), 30)", ("$40\\%$ нь хувь, $12$ нь хэсэг. Нийт сурагч буюу бүхэл нь үл мэдэгдэнэ.", "$40\\%$ is the percent and $12$ is the part. The whole class is unknown.")),
                               ("$25$ сурагчийн $9$ нь нүдний шилтэй. Хэдэн хувь нь нүдний шилтэй вэ?", "$9$ of $25$ students wear glasses. What percent wear glasses?", PERC, "Eq(Rational(9,25)*100, 36)", ("$25$ нь бүхэл, $9$ нь хэсэг. Хувь нь үл мэдэгдэнэ.", "$25$ is the whole and $9$ is the part. The percent is unknown.")),
                               ("$80$ кг төмсний $15\\%$ нь муудсан. Хэдэн кг нь муудсан бэ?", "$15\\%$ of $80$ kg of potatoes went bad. How many kilograms went bad?", PART, "Eq(Rational(15,100)*80, 12)", ("$80$ кг нь бүхэл, $15\\%$ нь хувь. Муудсан төмс буюу хэсэг нь үл мэдэгдэнэ.", "$80$ kg is the whole and $15\\%$ is the percent. The bad potatoes, the part, are unknown."))])
def _(mn, en, good, ck, why):
    return P(f"{mn} Хэсэг, бүхэл, хувь гурвын аль нь үл мэдэгдэх вэ? Бодох хэрэггүй.", f"{en} Which is unknown: the part, the whole or the percent? Do not solve it.",
             good, [(t, "wrong-label") for t in (PART, WHOLE, PERC) if t != good] + [(("хэсэг ба хувь", "the part and the percent"), "wrong-label")], why, ("Өгөгдсөн хоёр тоог эхлээд нэрлээрэй.", "Name the two given numbers first."), [ck])


@B.kind("stripped-drill", 1, [("7",), ("0.4",), ("135",)])
def _(p):
    v = Q(p) / 100
    return P(f"${p}\\%$-ийг аравтын бутархайгаар бичээрэй.", f"Write ${p}\\%$ as a decimal.",
             f"${D(v)}$", [(f"${D(v*10)}$", "decimal-shift"), (f"${D(v*100)}$", "decimal-shift"), (f"${D(v/10)}$", "decimal-shift")],
             (f"${p} \\div 100 = {D(v)}$.",) * 2, ("Таслалыг хоёр орон зүүн тийш шилжүүлнэ.".replace("Таслалыг", "Аравтын цэгийг"), "Move the decimal point two places to the left."), [f"Eq({q(p)}/100, {q(v)})"])


@B.kind("stripped-drill", 1, [(-35,), (8,), (-4,)])
def _(p):
    m = mul(p)
    return P(f"Үнэ ${abs(p)}\\%$-иар {'өсөв' if p > 0 else 'буурав'}. Шинэ үнийг нэг үйлдлээр олохын тулд хуучин үнийг ямар тоогоор үржүүлэх вэ?", f"A price {'rises' if p > 0 else 'falls'} by ${abs(p)}\\%$. By what single number is the old price multiplied to get the new one?",
             f"${D(m)}$", [(f"${D(Q(abs(p), 100))}$", "part-not-rest"), (f"${D(2-m)}$", "direction"), (f"${D(1 + Q(p, 10)) if abs(p) < 10 else D(Q(abs(p), 10))}$", "decimal-shift")],
             (f"$100\\% {'+' if p > 0 else '-'} {abs(p)}\\% = {100+p}\\% = {D(m)}$.",) * 2, ("Шинэ үнэ нь хуучин үнийн хэдэн хувь вэ?", "What percent of the old price is the new one?"), [f"Eq((100 + ({p}))/Integer(100), {q(m)})"])


@B.kind("stripped-drill", 2, [("1.15",), ("0.82",), ("1.6",)])
def _(m):
    p = (Q(m) - 1) * 100
    return P(f"Хуучин үнэ $c$, шинэ үнэ $n$ бөгөөд $n = {m}c$. Үнэ хэдэн хувиар өссөн, эсвэл буурсан бэ?", f"The old price is $c$, the new price is $n$, and $n = {m}c$. By what percent did the price go up or down?",
             chg(p), [(chg(-p), "direction"), (chg(Q(m) * 100 * (1 if p > 0 else -1)), "part-not-rest", ("Энэ нь шинэ үнэ хуучин үнийн хэдэн хувь болохыг харуулна. Өөрчлөлт нь $100\\%$-иас зөрсөн хэсэг.", "That is the new price as a percent of the old. The change is the distance from $100\\%$.")), (chg(p / 10), "decimal-shift")],
             (f"${m} = {pc(Q(m)*100)}$. $100\\%$-иас ${pc(abs(p))}$-иар {'их' if p > 0 else 'бага'}.", f"${m} = {pc(Q(m)*100)}$, which is ${pc(abs(p))}$ {'above' if p > 0 else 'below'} $100\\%$."), (f"${m}$ нь $1$-ээс их үү, бага уу?", f"Is ${m}$ more or less than $1$?"), [f"Eq(({q(m)} - 1)*100, {q(p)})"])


@B.kind("stripped-drill", 2, [(80, 60), (45, 54), (120, 90)])
def _(a, b):
    d = abs(b - a)
    return P(f"Утга {W(a, 'abl')} ${b}$ болж {'өсөв' if b > a else 'буурав'}. Хувийн өөрчлөлтийг олоход ашиглах бутархайг бичээрэй. Хялбарчлах хэрэггүй.", f"A value goes {'up' if b > a else 'down'} from ${a}$ to ${b}$. Write the fraction used to find the percent change. Do not simplify it.",
             f"${F(d, a)}$", [(f"${F(d, b)}$", "over-new-value"), (f"${F(b, a)}$", "part-not-rest", ("Хүртвэрт өөрчлөлтийн хэмжээ орно.", "The amount of the change goes on top.")), (f"${F(a, d)}$", "divided-instead", ("Хүртвэр, хуваарийг сольжээ.", "The numerator and the denominator were swapped."))],
             (f"Өөрчлөлт нь ${max(a, b)} - {min(a, b)} = {d}$. Анхны утга ${a}$ хуваарьт орно: ${F(d, a)}$.", f"The change is ${max(a, b)} - {min(a, b)} = {d}$. The original value ${a}$ goes below: ${F(d, a)}$."), ("Аль утга анхных нь вэ?", "Which value is the original?"), [f"Eq({a}*(1 {'+' if b > a else '-'} Rational({d},{a})), {b})"])


@B.kind("stripped-drill", 2, [("Нэг тооны $15\\%$ нь $42$.", "$15\\%$ of a number is $42$.", Q(15, 100), 42), ("Нэг тоог $20\\%$-иар ихэсгэхэд $96$ гарна.", "A number is increased by $20\\%$ and the result is $96$.", Q(6, 5), 96), ("Нэг тоог $30\\%$-иар багасгахад $56$ гарна.", "A number is decreased by $30\\%$ and the result is $56$.", Q(7, 10), 56)])
def _(mn, en, m, a):
    o = {Q(15, 100): (Q(3, 2), Q(85, 100)), Q(6, 5): (Q(1, 5), Q(4, 5)), Q(7, 10): (Q(3, 10), Q(13, 10))}[m]
    tag = {Q(15, 100): ("decimal-shift", "rest-not-part"), Q(6, 5): ("part-not-rest", "direction"), Q(7, 10): ("part-not-rest", "direction")}[m]
    return P(f"{mn} Тоог $n$ гэж тэмдэглээд, хувийг аравтын бутархайгаар бичиж тэгшитгэл зохиогоорой. Бодох хэрэггүй.", f"{en} Call the number $n$ and write an equation with the percent as a decimal. Do not solve it.",
             f"${D(m)}n = {a}$", [(f"${D(o[0])}n = {a}$", tag[0]), (f"${D(o[1])}n = {a}$", tag[1]), (f"$n = {D(m)} \\cdot {a}$", "wrong-base", ("Хувь нь мэдэгдэхгүй тооноос авагдсан.", "The percent is of the unknown number."))],
             (f"Мэдэгдэж байгаа ${a}$ нь $n$-ийн ${pc(m*100)}$: ${D(m)}n = {a}$.", f"The known number ${a}$ is ${pc(m*100)}$ of $n$: ${D(m)}n = {a}$."), (f"${a}$ нь $n$-ийн хэдэн хувь вэ?", f"What percent of $n$ is ${a}$?"), [f"Eq({q(m)}*{q(a/m)}, {a})", f"Eq({q(a/m)}, {int(a/m)})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Хувийн өөрчлөлт", "Percent change"),
         ("Өөрчлөлтийг анхны утгад хуваана.", "Divide the change by the original value."),
         ("Өсөлт, бууралтыг хувиар олж, анхны утгыг буцааж тооцоолох.", "Find an increase or decrease as a percent, and work back to the original."),
         ("Буцааж бодохдоо шинэ утгыг үржүүлэгчид хуваана.", "To go backwards, divide the new value by the multiplier."))


@C.kind("direct", 1, [("Музейн өдрийн үзэгч", "The daily number of museum visitors", 240, 300), ("Тасалбарын үнэ (төгрөг)", "The price of a ticket (in tugriks)", 8000, 6000), ("Ангийн сурагчийн тоо", "The number of students in a class", 50, 47)])
def _(s, e, a, b):
    v = Q((b - a) * 100, a)
    return P(f"{s} {W(a, 'abl')} ${b}$ болов. Хэдэн хувиар өссөн, эсвэл буурсан бэ?", f"{e} changed from ${a}$ to ${b}$. By what percent did it go up or down?",
             chg(v), [(chg(-v), "direction"), (chg(Q((b - a) * 100, b)) if Q((b - a) * 100, b).q == 1 else chg(b - a if abs(b - a) != abs(v) else 2 * v), "over-new-value" if Q((b - a) * 100, b).q == 1 else "difference-as-percent"), (chg(Q(b * 100, a) if b > a else -Q(b * 100, a)), "part-not-rest", ("Энэ нь шинэ утга анхныхаа хэдэн хувь болохыг харуулна.", "That is the new value as a percent of the old."))],
             (f"${F(abs(b-a), a)} = {D(abs(v)/100)} = {pc(abs(v))}$, {'өссөн' if v > 0 else 'буурсан'}.", f"${F(abs(b-a), a)} = {D(abs(v)/100)} = {pc(abs(v))}$, {'up' if v > 0 else 'down'}."), ("Хэдээр өөрчлөгдсөнийг олоод анхны утгад хуваана.", "Find how much it changed, then divide by the original."), [f"Eq(Rational({b}-{a}, {a})*100, {q(v)})"])


@C.kind("figure", 2, [((200, 250, 300, 345),), ((400, 480, 600, 660),), ((500, 600, 660, 825),)])
def _(vs):
    r = [Q((b - a) * 100, a) for a, b in zip(vs, vs[1:])]
    i = r.index(max(r))
    ys = [2022, 2023, 2024, 2025]
    t = trow(("Он", "Year"), ("Сурагч", "Students"), [f"${y}$" for y in ys], [f"${v}$" for v in vs])
    o = lambda j, p: (f"${ys[j+1]}$ онд, ${pc(p)}$", f"in ${ys[j+1]}$, by ${pc(p)}$")
    rest = [j for j in range(3) if j != i]
    return P(f"Хүснэгтэд сургуулийн сурагчийн тоог өгөв. Аль онд өмнөх оныхоосоо хамгийн их хувиар өссөн бэ? Тэр хувийг бичээрэй.{t[0]}", f"The table shows the number of students in a school. In which year was the percent growth over the year before the largest? Give that percent.{t[1]}",
             o(i, r[i]), [(o(j, r[j]), "wrong-choice", ("Гурван өсөлтийг бүгдийг нь бодоод жишээрэй.", "Work out all three increases, then compare.")) for j in rest] + [(o(i, r[i] + 5), "arith")],
             ("; ".join(f"${b-a} \\div {a} = {pc(p)}$" for a, b, p in zip(vs, vs[1:], r)) + f". Хамгийн их нь ${pc(r[i])}$.", "; ".join(f"${b-a} \\div {a} = {pc(p)}$" for a, b, p in zip(vs, vs[1:], r)) + f". The largest is ${pc(r[i])}$."),
             ("Өсөлт бүрийг өмнөх оны тоонд хуваана.", "Divide each increase by the number of the year before."), [f"Eq(Max({', '.join(f'Rational({(b-a)*100},{a})' for a, b in zip(vs, vs[1:]))}), {q(r[i])})"])


@C.kind("figure", 2, [((40, 50, 30, 45), 1, 2), ((20, 32, 24, 30), 0, 1), ((60, 45, 54, 27), 1, 2)])
def _(vs, i, j):
    a, b = vs[i], vs[j]
    v = Q((b - a) * 100, a)
    f = tuple({"mode": "barChart", "barChart": {"categories": [{"label": (f"{m+1}-р сар", f"Month {m+1}")[k], "value": vs[m]} for m in range(4)], "step": 10, "unit": ("ном", "books")[k]}} for k in (0, 1))
    alt = Q((b - a) * 100, b)
    return P(f"Диаграмм номын сангаас сар бүр авсан номын тоог харуулна. ${j+1}$-р сард өмнөх сараасаа хэдэн хувиар өссөн, эсвэл буурсан бэ?", f"The chart shows how many books were borrowed from a library each month. By what percent did the number go up or down in month ${j+1}$ compared with the month before?",
             chg(v), [(chg(-v), "direction"), (chg(b - a), "difference-as-percent"), (chg(alt), "over-new-value"), (chg(v / 2), "arith")],
             (f"{W(a, 'abl')} ${b}$ болов: ${F(abs(b-a), a)} = {pc(abs(v))}$.", f"From ${a}$ to ${b}$: ${F(abs(b-a), a)} = {pc(abs(v))}$."), ("Хоёр баганын өндрийг уншаад, өмнөх сарын тоонд хуваана.", "Read both bars and divide by the earlier month."), [f"Eq(Rational({b}-{a},{a})*100, {q(v)})"], fig=f)


@C.kind("compare", 2, [(40, 50, 80, 92), (50, 65, 60, 81), (25, 30, 40, 46)])
def _(a, b, c, d):
    u, v = Q((b - a) * 100, a), Q((d - c) * 100, c)
    n, s = ("Номин", "Nomin"), ("Сүхээ", "Sukhee")
    hi, lo = (n, s) if u > v else (s, n)
    o = lambda w, p: (f"{w[0]}, ${pc(p)}$", f"{w[1]}, ${pc(p)}$")
    t = tuple(table([("Сурагч", "Student")[k], ("Эхний оноо", "First score")[k], ("Дараагийн оноо", "Second score")[k]], [[n[k], f"${a}$", f"${b}$"], [s[k], f"${c}$", f"${d}$"]]) for k in (0, 1))
    return P(f"Хэний оноо илүү их хувиар өссөн бэ? Тэр хүний өсөлтийг хувиар бичээрэй.{t[0]}", f"Whose score grew by the larger percent? Give that person's growth as a percent.{t[1]}",
             o(hi, max(u, v)), [(o(lo, min(u, v)), "wrong-choice"), (o(s if d - c > b - a else n, max(d - c, b - a)), "difference-as-percent"), (o(lo, max(u, v)), "wrong-choice"), (o(hi, max(u, v) + 10), "arith")],
             (f"Номин: ${b-a} \\div {a} = {pc(u)}$. Сүхээ: ${d-c} \\div {c} = {pc(v)}$.", f"Nomin: ${b-a} \\div {a} = {pc(u)}$. Sukhee: ${d-c} \\div {c} = {pc(v)}$."), ("Олон оноо нэмсэн нь хувиар ч их өссөн гэсэн үг биш.", "More points gained does not mean a larger percent."), [f"Eq(Max(Rational({b-a},{a}), Rational({d-c},{c}))*100, {q(max(u, v))})"])


@C.kind("reverse", 3, [(25, 150), (-20, 144), (12, 560)])
def _(p, b):
    m = mul(p)
    v = b / m
    w = lambda z: whole(Q(z), "хонь", "sheep")
    return P(f"Малчны хонины тоо өнгөрсөн жилийнхээс ${abs(p)}\\%$-иар {'өсөж' if p > 0 else 'цөөрч'} ${b}$ болжээ. Өнгөрсөн жил хэдэн хонь байсан бэ?", f"A herder's flock {'grew' if p > 0 else 'shrank'} by ${abs(p)}\\%$ since last year and now has ${b}$ sheep. How many sheep were there last year?",
             w(v), [(w(b * m), "divided-instead"), (w(b - v if p > 0 else v - b), "part-not-rest"), (w(b - p), "difference-as-percent", ("Хувийг хонины тоо мэт хасаж, нэмж болохгүй.", "A percent cannot be added or subtracted like a number of sheep.")), (w(v + 10), "arith")],
             (f"Шинэ тоо нь анхныхаа ${100+p}\\%$: ${b} \\div {D(m)} = {v}$.", f"The new number is ${100+p}\\%$ of the old: ${b} \\div {D(m)} = {v}$."), (f"${b}$ нь өнгөрсөн жилийн тооны хэдэн хувь вэ?", f"What percent of last year's number is ${b}$?"), [f"Eq({v}*{q(m)}, {b})"])


@C.kind("explain", 2, [("3a", Q(3)), ("\\frac{a}{4}", Q(1, 4)), ("2.5a", Q(5, 2))])
def _(s, m):
    v = (m - 1) * 100
    return P(f"Эерэг $a$ тоо ${s}$ болж өөрчлөгдөв. Энэ нь хэдэн хувийн өсөлт, эсвэл бууралт вэ?", f"A positive number $a$ changes to ${s}$. What percent increase or decrease is that?",
             chg(v), [(chg(m * 100 * (1 if v > 0 else -1)), "part-not-rest", ("Энэ нь шинэ тоо анхныхаа хэдэн хувь болохыг харуулна.", "That is the new number as a percent of the old.")), (chg(-v), "direction"), (chg(v / 10), "decimal-shift")],
             (f"Анхны тоо $100\\%$, шинэ тоо ${pc(m*100)}$. Ялгавар нь ${pc(abs(v))}$.", f"The original is $100\\%$ and the new number is ${pc(m*100)}$. The difference is ${pc(abs(v))}$."), ("$a = 100$ гэж аваад үзээрэй.", "Try $a = 100$."), [f"Eq(({q(m)}*100 - 100)/100*100, {q(v)})"])


# ---------------------------------------------------------------- D
D_ = Part("D", 2, ("Дараалсан өөрчлөлт", "Changes one after another"),
          ("Өөрчлөлт бүрийг үржүүлэгчээр бичээд үржүүлнэ. Хувиудыг нэмэхгүй.", "Write each change as a multiplier and multiply. Do not add the percents."),
          ("Хоёр ба түүнээс олон хувийн өөрчлөлтийг нэгтгэх.", "Combine two or more percent changes."),
          ("Хоёр дахь хувь нь анхны утгаас биш, эхний өөрчлөлтийн дараах утгаас авагдана.", "The second percent is taken of the value after the first change, not of the original."))
UP = lambda p: "өсөөд" if p > 0 else "буураад"
UPD = lambda p: "өсөв" if p > 0 else "буурав"
RISE = lambda p: "rises" if p > 0 else "falls"


@D_.kind("multi-step", 1, [(50000, 20, -20), (80000, 25, -30), (60000, -10, 10)])
def _(c, a, b):
    v = c * mul(a) * mul(b)
    return P(f"${big(c)}$ төгрөгийн барааны үнэ эхлээд ${abs(a)}\\%$-иар {UP(a)}, дараа нь ${abs(b)}\\%$-иар {UPD(b)}. Эцсийн үнэ нь хэдэн төгрөг вэ?", f"The price of an item is ${big(c)}$ tugriks. It {RISE(a)} by ${abs(a)}\\%$ and then {RISE(b)} by ${abs(b)}\\%$. What is the final price?",
             T(v), [(T(c * mul(a + b)), "added-percents"), (T(c * mul(a)), "one-step-only"), (T(c * mul(a) - (v - c * mul(a))), "direction"), (T(c * mul(b)), "one-step-only")],
             (f"${big(c)} \\cdot {D(mul(a))} = {big(c*mul(a))}$, ${big(c*mul(a))} \\cdot {D(mul(b))} = {big(v)}$ төгрөг.", f"${big(c)} \\cdot {D(mul(a))} = {big(c*mul(a))}$, then ${big(c*mul(a))} \\cdot {D(mul(b))} = {big(v)}$ tugriks."), ("Хоёр дахь хувийг аль үнээс авах вэ?", "The second percent is taken of which price?"), [f"Eq({c}*{q(mul(a))}*{q(mul(b))}, {v})"])


@D_.kind("multi-step", 2, [(10, 30), (-20, -10), (40, -25)])
def _(a, b):
    m = mul(a) * mul(b)
    v = (m - 1) * 100
    return P(f"Үнэ эхлээд ${abs(a)}\\%$-иар {UP(a)}, дараа нь ${abs(b)}\\%$-иар {UPD(b)}. Нийтдээ хэдэн хувиар өссөн, эсвэл буурсан бэ?", f"A price {RISE(a)} by ${abs(a)}\\%$ and then {RISE(b)} by ${abs(b)}\\%$. By what percent did it go up or down altogether?",
             chg(v), [(chg(a + b), "added-percents"), (chg(m * 100 * (1 if v > 0 else -1)), "part-not-rest", ("Энэ нь шинэ үнэ хуучныхаа хэдэн хувь болохыг харуулна.", "That is the new price as a percent of the old.")), (chg(-v), "direction"), (chg(Q(a * b, 100)), "arith")],
             (f"${D(mul(a))} \\cdot {D(mul(b))} = {D(m)} = {pc(m*100)}$. Өөрчлөлт нь ${pc(abs(v))}$.", f"${D(mul(a))} \\cdot {D(mul(b))} = {D(m)} = {pc(m*100)}$. The change is ${pc(abs(v))}$."), ("Анхны үнийг $100$ гэж аваад үзээрэй.", "Take $100$ as the starting price."), [f"Eq(({q(mul(a))}*{q(mul(b))} - 1)*100, {q(v)})"])


@D_.kind("explain", 3, [(40000, 20), (30000, 15), (60000, 25)])
def _(c, d):
    v = c * mul(-d) * mul(10)
    return P(f"${big(c)}$ төгрөгийн бараанд ${d}\\%$ хямдрал, $10\\%$ татвар үйлчилнэ. Эхлээд хямдруулах нь хямд гарах уу, эхлээд татвар нэмэх нь хямд гарах уу, эсвэл ижил үү? Тооцоогоор үндэслээрэй.", f"An item costs ${big(c)}$ tugriks. A ${d}\\%$ discount and a $10\\%$ tax both apply. Is it cheaper to take the discount first, to add the tax first, or is it the same? Show it with a calculation.",
             (f"ижил, хоёул ${big(v)}$ төгрөг", f"the same, both ${big(v)}$ tugriks"), [((f"эхлээд хямдруулах нь, ${big(v)}$ төгрөг", f"discount first, ${big(v)}$ tugriks"), "wrong-choice"), ((f"эхлээд татвар нэмэх нь, ${big(v)}$ төгрөг", f"tax first, ${big(v)}$ tugriks"), "wrong-choice"), ((f"ижил, хоёул ${big(c*mul(10-d))}$ төгрөг", f"the same, both ${big(c*mul(10-d))}$ tugriks"), "added-percents")],
             (f"${big(c)} \\cdot {D(mul(-d))} \\cdot 1.1 = {big(v)}$ ба ${big(c)} \\cdot 1.1 \\cdot {D(mul(-d))} = {big(v)}$. Үржих дараалал үржвэрт нөлөөлөхгүй.", f"${big(c)} \\cdot {D(mul(-d))} \\cdot 1.1 = {big(v)}$ and ${big(c)} \\cdot 1.1 \\cdot {D(mul(-d))} = {big(v)}$. The order of the factors does not change the product."), ("Хоёр тохиолдлыг үржүүлэгчээр бичээрэй.", "Write both cases with multipliers."), [f"Eq(({c}*{q(mul(-d))})*{q(mul(10))}, {v})", f"Eq({c}*{q(mul(10))} - {c}*{q(mul(10))}*Rational({d},100), {v})"])


@D_.kind("reverse", 3, [(-20,), (25,), (-50,)])
def _(p):
    m = mul(p)
    v = (1 / m - 1) * 100
    return P(f"Үнэ ${abs(p)}\\%$-иар {UPD(p)}. Анхны үнэд нь эргүүлэн хүргэхийн тулд шинэ үнийг хэдэн хувиар {'бууруулах' if p > 0 else 'өсгөх'} вэ?", f"A price {RISE(p)} by ${abs(p)}\\%$. By what percent must the new price be {'lowered' if p > 0 else 'raised'} to bring it back to the original?",
             PC(abs(v)), [(PC(abs(p)), "same-percent-back"), (PC(100 * m), "part-not-rest", ("Энэ нь шинэ үнэ анхныхаа хэдэн хувь болохыг харуулна.", "That is the new price as a percent of the original.")), (PC(100 - abs(p)), "rest-not-part"), (PC(abs(p) * 3), "arith"), (PC(100 / m if p < 0 else 100 / m + 10), "arith")],
             (f"Анхны үнийг $100$ гэвэл шинэ үнэ ${D(100*m)}$. Буцаахад ${D(abs(100-100*m))}$ хэрэгтэй: ${F(D(abs(100-100*m)), D(100*m))} = {pc(abs(v))}$.", f"If the original is $100$, the new price is ${D(100*m)}$. Going back takes ${D(abs(100-100*m))}$: ${F(D(abs(100-100*m)), D(100*m))} = {pc(abs(v))}$."), ("Анхны үнийг $100$ гэж аваарай. Хувь одоо шинэ үнээс авагдана.", "Take $100$ as the original. The percent is now of the new price."), [f"Eq({q(m)}*(1 + ({q(v/100)})), 1)"])


@D_.kind("compare", 3, [(30, 20, 45), (20, 25, 38), (10, 40, 45)])
def _(a, b, c):
    t = 100 - 100 * mul(-a) * mul(-b)
    two, one = (f"дараалсан хоёр хямдрал, нийт ${pc(t)}$", f"the two discounts, ${pc(t)}$ in all"), (f"ганц ${c}\\%$ хямдрал, нөгөөх нь нийт ${pc(t)}$", f"the single ${c}\\%$, the other is ${pc(t)}$ in all")
    good, bad = (two, one) if t > c else (one, two)
    return P(f"Нэг дэлгүүр үнийг ${a}\\%$ хямдруулаад, хямдарсан үнийг дахин ${b}\\%$ хямдруулна. Нөгөө дэлгүүр ижил барааг нэг удаа ${c}\\%$ хямдруулна. Аль нь хямд вэ? Дараалсан хямдрал нийт хэдэн хувь болохыг бичээрэй.", f"One shop takes ${a}\\%$ off a price and then another ${b}\\%$ off the reduced price. Another shop takes ${c}\\%$ off the same item once. Which is cheaper? Say what percent the two discounts make in all.",
             good, [(bad, "wrong-choice"), ((f"дараалсан хоёр хямдрал, нийт ${a+b}\\%$", f"the two discounts, ${a+b}\\%$ in all"), "added-percents"), ((f"ганц ${c}\\%$ хямдрал, нөгөөх нь нийт ${Q(a*b, 100)}\\%$", f"the single ${c}\\%$, the other is ${Q(a*b, 100)}\\%$ in all"), "arith")],
             (f"${D(mul(-a))} \\cdot {D(mul(-b))} = {D(1-t/100)}$ тул нийт хямдрал ${pc(t)}$. Үүнийг ${c}\\%$-тай жишнэ.", f"${D(mul(-a))} \\cdot {D(mul(-b))} = {D(1-t/100)}$, so the total discount is ${pc(t)}$. Compare it with ${c}\\%$."), ("Анхны үнийг $100$ гэж аваарай.", "Take $100$ as the original price."), [f"Eq(100 - 100*{q(mul(-a))}*{q(mul(-b))}, {q(t)})", f"{q(t)} {'>' if t > c else '<'} {c}"])


@D_.kind("figure", 2, [(50000, 10, -20, 25), (40000, -25, 20, 10), (80000, 5, -50, 20)])
def _(c, *ps):
    v = Q(c)
    for p in ps:
        v *= mul(p)
    t = trow(("Сар", "Month"), ("Өөрчлөлт", "Change"), ["$1$", "$2$", "$3$"], [f"${'+' if p > 0 else ''}{p}\\%$" for p in ps])
    x = c * mul(ps[0])
    y = x * mul(ps[1])
    return P(f"Барааны үнэ ${big(c)}$ төгрөг байв. Хүснэгтэд үнийн өөрчлөлтийг өмнөх сартай нь харьцуулж өгөв. Гурван сарын дараа үнэ хэдэн төгрөг болсон бэ?{t[0]}", f"An item cost ${big(c)}$ tugriks. The table shows how the price changed each month compared with the month before. What was the price after the three months?{t[1]}",
             T(v), [(T(c * mul(sum(ps))), "added-percents"), (T(y), "one-step-only"), (T(x), "one-step-only"), (T(v + 1000), "arith")],
             (f"${big(c)} \\cdot " + " \\cdot ".join(D(mul(p)) for p in ps) + f" = {big(v)}$ төгрөг.", f"${big(c)} \\cdot " + " \\cdot ".join(D(mul(p)) for p in ps) + f" = {big(v)}$ tugriks."), ("Сар бүрийн үржүүлэгчийг бичээрэй.", "Write the multiplier of each month."), [f"Eq({c}*{'*'.join(q(mul(p)) for p in ps)}, {v})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Үнэ, хямдрал, татвар", "Prices, discount and tax"),
         ("Хувь бүр аль үнээс авагдаж байгааг эхлээд тогтооно. НӨАТ $10\\%$.", "Decide first which price each percent is taken of. VAT is $10\\%$."),
         ("Нэмэгдэл, хямдрал, татвартай үнийг олж, анхны дүнг буцааж гаргах.", "Work with markup, discount and tax, forwards and backwards."),
         ("Хямдрал ба татварыг үржүүлэгчээр бичнэ. Буцааж бодохдоо хуваана.", "Write discount and tax as multipliers. Divide to go backwards."))


@E.kind("modelling", 1, [(3, 15000), (2, 28000), (5, 6400)])
def _(n, p):
    s = n * p
    v = s * mul(10)
    return P(f"Нэг номын үнэ НӨАТ ороогүй ${big(p)}$ төгрөг. НӨАТ $10\\%$ бол ${n}$ ном авахад нийт хэдэн төгрөг төлөх вэ?", f"A book costs ${big(p)}$ tugriks before VAT. VAT is $10\\%$. How much do you pay for ${n}$ books in all?",
             T(v), [(T(s), "one-step-only", ("НӨАТ нэмээгүй байна.", "VAT was not added.")), (T(p * mul(10)), "one-step-only", ("Энэ нь нэг номын үнэ.", "That is for one book.")), (T(s * mul(-10)), "direction", ("Татварыг хасахгүй, нэмнэ.", "Tax is added, not taken off.")), (T(s / 10), "part-not-rest")],
             (f"${n} \\cdot {big(p)} = {big(s)}$. ${big(s)} \\cdot 1.1 = {big(v)}$ төгрөг.", f"${n} \\cdot {big(p)} = {big(s)}$. ${big(s)} \\cdot 1.1 = {big(v)}$ tugriks."), ("Татвартай үнэ нь татваргүй үнийн $110\\%$.", "The price with tax is $110\\%$ of the price without it."), [f"Eq({n}*{p}*Rational(110,100), {v})"])


@E.kind("reverse", 3, [(55000,), (38500,), (132000,)])
def _(s):
    b = Q(s) / mul(10)
    v = s - b
    return P(f"Баримтад нийт дүн ${big(s)}$ төгрөг гэжээ. Үүнд $10\\%$-ийн НӨАТ багтсан. НӨАТ нь хэдэн төгрөг вэ?", f"A receipt shows a total of ${big(s)}$ tugriks, which includes $10\\%$ VAT. How many tugriks is the VAT?",
             T(v), [(T(Q(s, 10)), "wrong-base", ("НӨАТ-ыг нийт дүнгээс биш, татваргүй үнээс бодно.", "VAT is worked out from the price before tax, not from the total.")), (T(b), "one-step-only", ("Энэ нь татваргүй үнэ.", "That is the price before tax.")), (T(s * mul(10)), "direction", ("Нийт дүнд татвар аль хэдийн орсон.", "The total already includes the tax.")), (T(v * 2), "arith")],
             (f"Нийт дүн нь татваргүй үнийн $110\\%$: ${big(s)} \\div 1.1 = {big(b)}$. НӨАТ: ${big(s)} - {big(b)} = {big(v)}$ төгрөг.", f"The total is $110\\%$ of the price before tax: ${big(s)} \\div 1.1 = {big(b)}$. VAT: ${big(s)} - {big(b)} = {big(v)}$ tugriks."), ("Эхлээд татваргүй үнийг олоорой.", "First find the price before tax."), [f"Eq(({s} - {v})*Rational(110,100), {s})"])


@E.kind("direct", 2, [(20000, 36000), (25000, 32000), (40000, 46000)])
def _(c, s):
    v = Q((s - c) * 100, c)
    alt = Q((s - c) * 100, s)
    return P(f"Худалдаачин цүнхийг ${big(c)}$ төгрөгөөр авч, ${big(s)}$ төгрөгөөр зарав. Авсан үнэ дээрээ хэдэн хувийн нэмэгдэл тавьсан бэ?", f"A trader buys a bag for ${big(c)}$ tugriks and sells it for ${big(s)}$. What percent markup was put on the buying price?",
             PC(v), [(PC(Q(s * 100, c)), "part-not-rest", ("Энэ нь зарсан үнэ авсан үнийн хэдэн хувь болохыг харуулна.", "That is the selling price as a percent of the buying price.")), (PC(alt) if alt.q == 1 or D(alt)[0] != "\\" else None, "over-new-value"), (PC(100 - v), "rest-not-part"), (PC(Q(s - c, 1000)), "difference-as-percent")],
             (f"${big(s)} - {big(c)} = {big(s-c)}$. ${F(big(s-c), big(c))} = {pc(v)}$.",) * 2, ("Нэмэгдлийг авсан үнэд хуваана.", "Divide the markup by the buying price."), [f"Eq({c}*(1 + {q(v/100)}), {s})"])


SHOP = [("Цамц", "Shirt"), ("Малгай", "Hat"), ("Бээлий", "Gloves")]


@E.kind("figure", 2, [((40000, 15000, 10000), (25, 20, 10)), ((60000, 24000, 12000), (30, 25, 50)), ((55000, 30000, 8000), (20, 40, 25))])
def _(ps, ds):
    ns = [p * mul(-d) for p, d in zip(ps, ds)]
    v = sum(ns)
    t = tuple(table([("Бараа", "Item")[k], ("Үнэ (төгрөг)", "Price (tugriks)")[k], ("Хямдрал", "Discount")[k]], [[n[k], f"${big(p)}$", f"${d}\\%$"] for n, p, d in zip(SHOP, ps, ds)]) for k in (0, 1))
    return P(f"Гурван барааг тус бүр нэгийг авбал нийт хэдэн төгрөг төлөх вэ?{t[0]}", f"You buy one of each of the three items. How much do you pay in all?{t[1]}",
             T(v), [(T(sum(ps)), "one-step-only", ("Хямдралыг тооцоогүй байна.", "The discounts were left out.")), (T(sum(ps) - v), "part-not-rest", ("Энэ нь хэмнэсэн мөнгө.", "That is the money saved.")), (T(sum(ps) * mul(-Q(sum(ds), 3))), "added-percents"), (T(v + 1000), "arith")],
             (" , ".join(f"${big(p)} \\cdot {D(mul(-d))} = {big(n)}$" for p, d, n in zip(ps, ds, ns)).replace(" ,", ",") + f". Нийт ${big(v)}$ төгрөг.", ", ".join(f"${big(p)} \\cdot {D(mul(-d))} = {big(n)}$" for p, d, n in zip(ps, ds, ns)) + f". In all ${big(v)}$ tugriks."), ("Бараа бүрийн хямдарсан үнийг тусад нь олоорой.", "Find the reduced price of each item."), [f"Eq({' + '.join(f'{p}*{q(mul(-d))}' for p, d in zip(ps, ds))}, {v})"])


@E.kind("compare", 3, [(150000, 25, 20000, 10), (80000, 20, 10000, 15), (200000, 30, 50000, 10)])
def _(c, p, f, r):
    a, b = c * mul(-p), (c - f) * mul(-r)
    d = abs(a - b)
    o = lambda n, z: (f"${n}$ купон, ${big(z)}$ төгрөгөөр", f"coupon ${n}$, by ${big(z)}$ tugriks")
    g, l = ("A", "B") if a < b else ("B", "A")
    n1 = abs((c - f) - a)
    return P(f"Гутлын үнэ ${big(c)}$ төгрөг. $A$ купон ${p}\\%$ хямдруулна. $B$ купон эхлээд ${big(f)}$ төгрөг хасаад, үлдсэн үнийг ${r}\\%$ хямдруулна. Аль купон хэдэн төгрөгөөр илүү ашигтай вэ?", f"A pair of shoes costs ${big(c)}$ tugriks. Coupon $A$ takes ${p}\\%$ off. Coupon $B$ first takes off ${big(f)}$ tugriks and then ${r}\\%$ of what is left. Which coupon saves more, and by how much?",
             o(g, d), [(o(l, d), "wrong-choice"), (o(g, min(a, b)), "one-step-only", ("Энэ нь төлөх үнэ, ялгавар биш.", "That is the price to pay, not the difference.")), (o("A" if c * Q(p, 100) > f else "B", abs(c * Q(p, 100) - f)), "one-step-only", (f"$B$ купоны хоёр дахь хямдралыг тооцоогүй.", f"The second part of coupon $B$ was left out."))],
             (f"$A$: ${big(c)} \\cdot {D(mul(-p))} = {big(a)}$. $B$: ${big(c-f)} \\cdot {D(mul(-r))} = {big(b)}$. Ялгавар нь ${big(d)}$ төгрөг.", f"$A$: ${big(c)} \\cdot {D(mul(-p))} = {big(a)}$. $B$: ${big(c-f)} \\cdot {D(mul(-r))} = {big(b)}$. The difference is ${big(d)}$ tugriks."), ("Купон тус бүрээр төлөх үнийг олоорой.", "Find the price with each coupon."), [f"Eq(Abs({c}*{q(mul(-p))} - ({c}-{f})*{q(mul(-r))}), {d})", f"{c}*{q(mul(-p))} {'<' if a < b else '>'} ({c}-{f})*{q(mul(-r))}"])


@E.kind("reverse", 2, [(30, 27000), (15, 9000), (40, 32000)])
def _(p, s):
    c = Q(s * 100, p)
    v = c - s
    return P(f"Сараа ${p}\\%$ хямдралтай хувцас авч ${big(s)}$ төгрөг хэмнэв. Тэр хэдэн төгрөг төлсөн бэ?", f"Saraa bought clothes at ${p}\\%$ off and saved ${big(s)}$ tugriks. How much did she pay?",
             T(v), [(T(c), "one-step-only", ("Энэ нь хямдрахаас өмнөх үнэ.", "That is the price before the discount.")), (T(s * mul(-p)), "wrong-base", ("Хувь нь хэмнэсэн мөнгөнөөс биш, анхны үнээс авагдсан.", "The percent is of the original price, not of the saving.")), (T(s * mul(p)), "wrong-base", ("Хувь нь хэмнэсэн мөнгөнөөс биш, анхны үнээс авагдсан.", "The percent is of the original price, not of the saving.")), (T(c + s), "direction")],
             (f"Анхны үнэ: ${big(s)} \\div {D(Q(p, 100))} = {big(c)}$. Төлсөн: ${big(c)} - {big(s)} = {big(v)}$ төгрөг.", f"Original price: ${big(s)} \\div {D(Q(p, 100))} = {big(c)}$. Paid: ${big(c)} - {big(s)} = {big(v)}$ tugriks."), (f"${big(s)}$ төгрөг нь анхны үнийн хэдэн хувь вэ?", f"What percent of the original price is ${big(s)}$ tugriks?"), [f"Eq(({v}+{s})*Rational({p},100), {s})"])


@E.kind("modelling", 2, [(3, 1), (4, 1), (3, 2)])
def _(a, b):
    v = Q(b * 100, a + b)
    return P(f"Дэлгүүр «${a}$ шоколад авбал {W(b, "acc")} үнэгүй нэмж өгнө» гэж зарлав. Энэ нь нэг шоколад хэдэн хувиар хямдарсантай адил вэ?", f"A shop offers: “Buy ${a}$ chocolate bars and get ${b}$ more free.” What percent off each bar is this equal to?",
             PC(v), [(PC(Q(b * 100, a)) if Q(b * 100, a).q in (1, 2) else None, "wrong-base", (f"Гар дээр ирэх шоколад нийт ${a+b}$.", f"You take home ${a+b}$ bars in all.")), (PC(100 - v), "rest-not-part"), (PC(b * 10), "difference-as-percent", ("Тоо ширхэг хувь биш.", "A number of bars is not a percent.")), (PC(50), "arith"), (PC(v / 2), "arith")],
             (f"Нийт ${a} + {b} = {a+b}$ шоколадын ${b}$ нь үнэгүй: ${F(b, a+b)} = {pc(v)}$.", f"Out of ${a} + {b} = {a+b}$ bars, ${b}$ {'is' if b == 1 else 'are'} free: ${F(b, a+b)} = {pc(v)}$."), (f"Хэдийн мөнгө төлж, хэдийг авах вэ?", "How many do you pay for and how many do you get?"), [f"Eq(1 - Rational({a},{a}+{b}), {q(v/100)})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Энгийн хүү", "Simple interest"),
          ("$I = Prt$: $P$ үндсэн дүн, $r$ жилийн хүү аравтын бутархайгаар, $t$ хугацаа жилээр.", "$I = Prt$: $P$ is the principal, $r$ the yearly rate as a decimal, $t$ the time in years."),
          ("Энгийн хүү, хүүгийн хувь, хугацааг томьёогоор олох.", "Find simple interest, the rate or the time from the formula."),
          ("Сараар өгсөн хугацааг $12$-т хувааж жил болгоно.", "Turn months into years by dividing by $12$."))


@G_.kind("direct", 1, [(500000, "6", 3), (800000, "9", 2), (1200000, "7.5", 4)])
def _(p, r, t):
    y = p * Q(r) / 100
    v = y * t
    return P(f"${big(p)}$ төгрөгийг жилийн ${r}\\%$-ийн энгийн хүүтэйгээр ${t}$ жил хадгалуулав. Хэдэн төгрөгийн хүү бодогдох вэ?", f"${big(p)}$ tugriks are saved for ${t}$ years at ${r}\\%$ simple interest a year. How much interest is earned?",
             T(v), [(T(y), "ignored-time", ("Энэ нь нэг жилийн хүү.", "That is the interest for one year.")), (T(p + v), "wrong-label", ("Энэ нь хүү ба үндсэн дүнгийн нийлбэр.", "That is the interest together with the principal.")), (T(v * 10), "decimal-shift")],
             (f"$I = {big(p)} \\cdot {D(Q(r)/100)} \\cdot {t} = {big(v)}$ төгрөг.", f"$I = {big(p)} \\cdot {D(Q(r)/100)} \\cdot {t} = {big(v)}$ tugriks."), ("Нэг жилийн хүүг олоод жилийн тоогоор үржүүлнэ.", "Find one year's interest and multiply by the number of years."), [f"Eq({p}*{q(Q(r)/100)}*{t}, {v})"])


@G_.kind("multi-step", 2, [(1000000, 12, 9), (600000, 10, 6), (1500000, 8, 3)])
def _(p, r, m):
    i = Q(p * r * m, 1200)
    v = p + i
    return P(f"Дорж ${big(p)}$ төгрөгийг жилийн ${r}\\%$-ийн энгийн хүүтэй зээлэв. ${m}$ сарын дараа зээлээ хүүтэй нь бүрэн төлбөл нийт хэдэн төгрөг төлөх вэ?", f"Dorj borrows ${big(p)}$ tugriks at ${r}\\%$ simple interest a year. After ${m}$ months the loan is paid back with interest. How much is paid in all?",
             T(v), [(T(p + Q(p * r * m, 100)), "months-as-years"), (T(i), "forgot-principal"), (T(p + Q(p * r, 100)), "ignored-time", ("Энэ нь бүтэн жилийн дүн.", "That is the amount for a full year."))],
             (f"$t = {F(m, 12)} = {D(Q(m, 12))}$ жил. Хүү: ${big(p)} \\cdot {D(Q(r, 100))} \\cdot {D(Q(m, 12))} = {big(i)}$. Нийт: ${big(p)} + {big(i)} = {big(v)}$ төгрөг.", f"$t = {F(m, 12)} = {D(Q(m, 12))}$ year. Interest: ${big(p)} \\cdot {D(Q(r, 100))} \\cdot {D(Q(m, 12))} = {big(i)}$. In all: ${big(p)} + {big(i)} = {big(v)}$ tugriks."), (f"${m}$ сар нь жилийн хэдий хэсэг вэ?", f"What part of a year is ${m}$ months?"), [f"Eq({p} + {p}*Rational({r},100)*Rational({m},12), {v})"])


@G_.kind("reverse", 2, [(800000, 2, 920000), (500000, 3, 590000), (400000, 2, 480000)])
def _(p, t, a):
    i = a - p
    v = Q(i * 100, p * t)
    return P(f"Энгийн хүүтэй хадгаламжид хийсэн ${big(p)}$ төгрөг ${t}$ жилийн дараа ${big(a)}$ төгрөг болжээ. Жилийн хүү хэдэн хувь байсан бэ?", f"${big(p)}$ tugriks in a simple interest account became ${big(a)}$ tugriks after ${t}$ years. What was the yearly rate in percent?",
             PC(v), [(PC(v * t), "ignored-time", (f"Энэ нь ${t}$ жилийн нийт хувь. Нэг жилд ногдохыг олно.", f"That is the percent for all ${t}$ years. Find it for one.")), (PC(Q(a * 100, p * t)), "wrong-label", ("Нийт дүнг биш, хүүг үндсэн дүнд хуваана.", "Divide the interest, not the final amount, by the principal.")), (PC(v / 10), "decimal-shift"), (PC(v + 2), "arith")],
             (f"Хүү: ${big(a)} - {big(p)} = {big(i)}$. Нэг жилд ${big(i)} \\div {t} = {big(Q(i, t))}$. ${big(Q(i, t))} \\div {big(p)} = {D(v/100)} = {pc(v)}$.", f"Interest: ${big(a)} - {big(p)} = {big(i)}$. For one year ${big(i)} \\div {t} = {big(Q(i, t))}$. ${big(Q(i, t))} \\div {big(p)} = {D(v/100)} = {pc(v)}$."), ("Эхлээд нэг жилийн хүүг төгрөгөөр олоорой.", "First find one year's interest in tugriks."), [f"Eq({p}*(1 + {q(v/100)}*{t}), {a})"])


@G_.kind("reverse", 2, [(600000, 5, 120000), (900000, 8, 216000), (2000000, 6, 180000)])
def _(p, r, i):
    y = Q(p * r, 100)
    v = i / y
    Y = lambda z: U(z, "жил", "years")
    return P(f"${big(p)}$ төгрөг жилийн ${r}\\%$-ийн энгийн хүүтэй хадгалагдана. Хүү нь ${big(i)}$ төгрөгт хүрэхэд хэдэн жил шаардлагатай вэ?", f"${big(p)}$ tugriks are saved at ${r}\\%$ simple interest a year. How many years does it take for the interest to reach ${big(i)}$ tugriks?",
             Y(v), [(Y(Q(p, i)), "divided-instead", ("Хүүг нэг жилийн хүүд хуваана.", "Divide the interest by one year's interest.")), (Y(v * 10), "decimal-shift"), (Y((p + i) / y), "wrong-label", ("Үндсэн дүнг нэмэх шаардлагагүй: зөвхөн хүүг асуусан.", "The principal is not needed: only the interest was asked about.")), (Y(v + 1), "arith")],
             (f"Нэг жилд ${big(p)} \\cdot {D(Q(r, 100))} = {big(y)}$ төгрөгийн хүү. ${big(i)} \\div {big(y)} = {D(v)}$ жил.", f"One year gives ${big(p)} \\cdot {D(Q(r, 100))} = {big(y)}$ tugriks. ${big(i)} \\div {big(y)} = {D(v)}$ years."), ("Нэг жилд хэдэн төгрөгийн хүү бодогдох вэ?", "How much interest does one year give?"), [f"Eq({p}*Rational({r},100)*{q(v)}, {i})"])


@G_.kind("compare", 3, [(1000000, 10, 3, 14, 2), (500000, 12, 2, 9, 3), (2000000, 8, 3, 11, 2)])
def _(p, r, s, u, w):
    a, b = Q(p * r * s, 100), Q(p * u * w, 100)
    d = abs(a - b)
    g, l = ("A", "B") if a < b else ("B", "A")
    o = lambda n, z: (f"${n}$ банк, ${big(z)}$ төгрөгөөр", f"bank ${n}$, by ${big(z)}$ tugriks")
    return P(f"${big(p)}$ төгрөгийг энгийн хүүтэй зээлнэ. $A$ банк жилийн ${r}\\%$-иар ${s}$ жил, $B$ банк жилийн ${u}\\%$-иар ${w}$ жил зээлдүүлнэ. Аль банкны нийт хүү хэдэн төгрөгөөр бага вэ?", f"You borrow ${big(p)}$ tugriks at simple interest. Bank $A$ lends at ${r}\\%$ a year for ${s}$ years, bank $B$ at ${u}\\%$ a year for ${w}$ years. Which bank charges less interest in total, and by how much?",
             o(g, d), [(o(l, d), "wrong-choice"), (o("A" if r < u else "B", Q(p * abs(r - u), 100)), "ignored-time"), (o(g, min(a, b)), "one-step-only", ("Энэ нь нийт хүү, ялгавар биш.", "That is the interest itself, not the difference.")), (o(g, d * 2), "arith")],
             (f"$A$: ${big(p)} \\cdot {D(Q(r, 100))} \\cdot {s} = {big(a)}$. $B$: ${big(p)} \\cdot {D(Q(u, 100))} \\cdot {w} = {big(b)}$. Ялгавар нь ${big(d)}$ төгрөг.", f"$A$: ${big(p)} \\cdot {D(Q(r, 100))} \\cdot {s} = {big(a)}$. $B$: ${big(p)} \\cdot {D(Q(u, 100))} \\cdot {w} = {big(b)}$. The difference is ${big(d)}$ tugriks."), ("Бага хувьтай зээл үргэлж бага хүүтэй биш. Хугацааг нь тооцоорой.", "A lower rate does not always mean less interest. Use the time too."), [f"Eq(Abs({p}*Rational({r},100)*{s} - {p}*Rational({u},100)*{w}), {d})", f"Rational({r*s},100) {'<' if a < b else '>'} Rational({u*w},100)"])


@G_.kind("figure", 3, [(500000, 8), (400000, 10), (250000, 12)])
def _(p, r):
    y = Q(p * r, 100)
    vs = [p + y * k for k in (1, 2, 3)]
    t = trow(("Жилийн эцэст", "End of year"), ("Дүн (төгрөг)", "Balance (tugriks)"), ["$1$", "$2$", "$3$"], [f"${big(v)}$" for v in vs])
    return P(f"Энгийн хүүтэй хадгаламжийн дүн жил бүр ижил хэмжээгээр өсөв. Анх хэдэн төгрөг хийсэн бэ? Жилийн хүү хэдэн хувь вэ?{t[0]}", f"A simple interest account grows by the same amount every year. How much was put in at the start, and what is the yearly rate?{t[1]}",
             (f"${big(p)}$ төгрөг, ${r}\\%$", f"${big(p)}$ tugriks, ${r}\\%$"), [((f"${big(vs[0])}$ төгрөг, ${r}\\%$", f"${big(vs[0])}$ tugriks, ${r}\\%$"), "wrong-base", ("Эхний жилийн эцэст хүү аль хэдийн нэмэгдсэн.", "One year's interest was already added by the end of the first year.")), ((f"${big(p)}$ төгрөг, ${3*r}\\%$", f"${big(p)}$ tugriks, ${3*r}\\%$"), "ignored-time"), ((f"${big(p)}$ төгрөг, ${100+r}\\%$", f"${big(p)}$ tugriks, ${100+r}\\%$"), "part-not-rest", ("Энэ нь эхний жилийн эцсийн дүн анхны дүнгийн хэдэн хувь болохыг харуулна.", "That is the balance after one year as a percent of the starting amount."))],
             (f"Жилд ${big(vs[1])} - {big(vs[0])} = {big(y)}$ төгрөг нэмэгдэнэ. Анхны дүн ${big(vs[0])} - {big(y)} = {big(p)}$. ${big(y)} \\div {big(p)} = {r}\\%$.", f"Each year adds ${big(vs[1])} - {big(vs[0])} = {big(y)}$ tugriks. At the start: ${big(vs[0])} - {big(y)} = {big(p)}$. ${big(y)} \\div {big(p)} = {r}\\%$."), ("Жил бүр хэдэн төгрөг нэмэгдэж байна вэ?", "How many tugriks are added each year?"), [f"Eq({p}*(1 + Rational({r},100)*{k}), {v})" for k, v in zip((1, 2, 3), vs)])


@G_.kind("figure", 3, [(100, 10, 180), (80, 8, 128), (120, 6, 168)])
def _(p, y, a):
    v = Q(a - p, y)
    f = tuple(plane(x=(0, 5), y=(0, 200), data=True, xStep=1, yStep=20 if y == 10 else 10, xLabel=("Хугацаа (жил)", "Time (years)")[k], yLabel=("Дүн (мянган төгрөг)", "Balance (thousand tugriks)")[k], lines=[(y, p)]) for k in (0, 1))
    Y = lambda z: U(z, "жил", "years")
    return P(f"График энгийн хүүтэй хадгаламжийн дүнг харуулна. Дүн нь ${a}$ мянган төгрөгт хүрэхэд анх хийснээс хойш хэдэн жил өнгөрөх вэ?", f"The graph shows the balance of a simple interest account. How many years after the start does the balance reach ${a}$ thousand tugriks?",
             Y(v), [(Y(Q(a, y)), "wrong-base", ("Анхны дүнг хасаагүй байна.", "The starting amount was not subtracted.")), (Y(v + 1), "arith"), (Y(Q(a * 5, p + 5 * y)), "wrong-base", ("Дүн нь хугацаатай пропорционал биш: анхны дүн бий.", "The balance is not proportional to time: there is a starting amount."))],
             (f"Анхны дүн ${p}$, $5$ жилийн дараа ${p+5*y}$ мянга. Жилд ${p+5*y} - {p} = {5*y}$, ${5*y} \\div 5 = {y}$ мянга нэмэгдэнэ. $({a} - {p}) \\div {y} = {v}$ жил.", f"It starts at ${p}$ and is ${p+5*y}$ thousand after $5$ years. ${p+5*y} - {p} = {5*y}$, so each year adds ${5*y} \\div 5 = {y}$ thousand. $({a} - {p}) \\div {y} = {v}$ years."), ("$0$ ба $5$ жилийн утгыг графикаас уншаарай.", "Read the graph at $0$ and at $5$ years."), [f"Eq({p} + Rational({p+5*y}-{p},5)*{v}, {a})"], fig=f)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдааг нэг өгүүлбэрээр нэрлээд зөв хариуг бичнэ.", "Name the mistake in one sentence, then give the right answer."),
         ("Хувийн бодлогын түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with percents."),
         ("Хувь бүр аль дүнгээс авагдсаныг шалгана.", "Check which amount each percent was taken of."))
SAFE = ("Хариуг анхны өгөгдөлд буцааж шалгаарай.", "Check the answer against what was given.")


def noerr(x):
    return ((f"алдаагүй, {x[0]}", f"no mistake, {x[1]}"), "wrong-reason", SAFE)


def tg(v):
    return (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks")


@G.kind("find-the-mistake", 1, [(5, 60000), (8, 25000), (3, 40000)])
def _(p, n):
    w, v = n * Q(p, 10), n * Q(p, 100)
    return P(f"Билгүүн ${big(n)}$ төгрөгийн ${p}\\%$-ийг ${D(Q(p, 10))} \\cdot {big(n)} = {big(w)}$ гэж бодов. Алдааг нь засаарай.", f"Bilguun worked out ${p}\\%$ of ${big(n)}$ tugriks as ${D(Q(p, 10))} \\cdot {big(n)} = {big(w)}$. Correct the mistake.",
             (f"${p}\\% = {D(Q(p, 100))}$ байх ёстой, {tg(v)[0]}", f"it should be ${p}\\% = {D(Q(p, 100))}$, {tg(v)[1]}"), [noerr(tg(w)), ((f"${p}\\% = {p}$ байх ёстой, {tg(p*n)[0]}", f"it should be ${p}\\% = {p}$, {tg(p*n)[1]}"), "decimal-shift"), ((f"${big(n)}$-аас хасах ёстой байсан, {tg(n-w)[0]}".replace(f"${big(n)}$-аас", W(n, "abl")), f"it should be taken from ${big(n)}$, {tg(n-w)[1]}"), "wrong-reason")],
             (f"${p} \\div 100 = {D(Q(p, 100))}$. ${D(Q(p, 100))} \\cdot {big(n)} = {big(v)}$ төгрөг.", f"${p} \\div 100 = {D(Q(p, 100))}$. ${D(Q(p, 100))} \\cdot {big(n)} = {big(v)}$ tugriks."), (f"$10\\%$ нь ${big(Q(n, 10))}$ төгрөг. ${p}\\%$ үүнээс их байж болох уу?", f"$10\\%$ is ${big(Q(n, 10))}$ tugriks. Can ${p}\\%$ be more than that?"), [f"Eq(Rational({p},100)*{n}, {v})", f"Ne({q(w)}, {q(v)})"])


@G.kind("find-the-mistake", 1, [(40, 50), (50, 40), (20, 50)])
def _(a, b):
    d = abs(b - a)
    w, v = Q(d * 100, b), Q(d * 100, a)
    up = b > a
    V = "өссөн" if up else "буурсан"
    return P(f"Утга {W(a, 'abl')} ${b}$ болов. Номин хувийн өөрчлөлтийг ${F(d, b)} = {pc(w)}$ гэж олжээ. Алдааг нь засаарай.", f"A value changed from ${a}$ to ${b}$. Nomin found the percent change as ${F(d, b)} = {pc(w)}$. Correct the mistake.",
             (f"анхны утгад хуваана, ${pc(v)}$-иар {V}", f"divide by the original, {'up' if up else 'down'} ${pc(v)}$"), [noerr(chg(w if up else -w)), ((f"хүртвэрт шинэ утга орно, ${pc(Q(b*100, a))}$-иар {V}", f"the new value goes on top, {'up' if up else 'down'} ${pc(Q(b*100, a))}$"), "part-not-rest", ("Хүртвэрт шинэ утга биш, өөрчлөлтийн хэмжээ орно.", "The amount of the change goes on top, not the new value.")), ((f"хувь биш, ялгаврыг бичнэ, ${pc(d)}$-иар {V}", f"the difference is the percent, {'up' if up else 'down'} ${pc(d)}$"), "difference-as-percent")],
             (f"Өөрчлөлт ${d}$, анхны утга ${a}$: ${F(d, a)} = {pc(v)}$.", f"The change is ${d}$ and the original is ${a}$: ${F(d, a)} = {pc(v)}$."), ("Хуваарьт аль утга байх ёстой вэ?", "Which value belongs in the denominator?"), [f"Eq(Rational({d},{a})*100, {q(v)})", f"Ne({q(w)}, {q(v)})"])


@G.kind("find-the-mistake", 3, [(20, 48000), (25, 60000), (10, 45000)])
def _(p, s):
    w, v = s * mul(p), s / mul(-p)
    return P(f"Хүрэм ${p}\\%$ хямдраад ${big(s)}$ төгрөг болжээ. Сүхээ анхны үнийг ${big(s)} \\cdot {D(mul(p))} = {big(w)}$ гэж олов. Алдааг нь засаарай.", f"After ${p}\\%$ off, a jacket costs ${big(s)}$ tugriks. Sukhee found the original price as ${big(s)} \\cdot {D(mul(p))} = {big(w)}$. Correct the mistake.",
             (f"${D(mul(-p))}$ гэсэн тоонд хуваах ёстой, {tg(v)[0]}", f"divide by ${D(mul(-p))}$ instead, {tg(v)[1]}"), [noerr(tg(w)), ((f"${D(mul(-p))}$ гэсэн тоогоор үржүүлэх ёстой, {tg(s*mul(-p))[0]}", f"multiply by ${D(mul(-p))}$ instead, {tg(s*mul(-p))[1]}"), "divided-instead"), ((f"${D(Q(p, 100))}$ гэсэн тоонд хуваах ёстой, {tg(s*100/Q(p))[0]}", f"divide by ${D(Q(p, 100))}$ instead, {tg(s*100/Q(p))[1]}"), "part-not-rest")],
             (f"${big(s)}$ нь анхны үнийн ${100-p}\\%$: ${big(s)} \\div {D(mul(-p))} = {big(v)}$ төгрөг.", f"${big(s)}$ is ${100-p}\\%$ of the original: ${big(s)} \\div {D(mul(-p))} = {big(v)}$ tugriks."), (f"Сүхээгийн хариуг ${p}\\%$ хямдруулаад шалгаарай.", f"Take ${p}\\%$ off Sukhee's answer and see."), [f"Eq({v}*{q(mul(-p))}, {s})", f"Ne({w}*{q(mul(-p))}, {s})"])


@G.kind("find-the-mistake", 2, [(50000, 20, 10), (80000, 25, 20), (30000, 40, 10)])
def _(c, a, b):
    w, v = c * mul(-a - b), c * mul(-a) * mul(-b)
    return P(f"${big(c)}$ төгрөгийн барааг ${a}\\%$ хямдруулаад, шинэ үнийг дахин ${b}\\%$ хямдруулав. Марал «нийт ${a+b}\\%$ хямдарсан тул ${big(w)}$ төгрөг» гэв. Алдааг нь засаарай.", f"An item costing ${big(c)}$ tugriks is reduced by ${a}\\%$, and the new price by another ${b}\\%$. Maral says: “That is ${a+b}\\%$ off, so ${big(w)}$ tugriks.” Correct the mistake.",
             (f"хувиудыг нэмж болохгүй, {tg(v)[0]}", f"the percents cannot be added, {tg(v)[1]}"), [noerr(tg(w)), ((f"зөвхөн эхний хямдралыг тооцно, {tg(c*mul(-a))[0]}", f"only the first discount counts, {tg(c*mul(-a))[1]}"), "one-step-only"), ((f"хувиудыг үржүүлнэ, {tg(c*mul(-Q(a*b, 100)))[0]}", f"the percents are multiplied, {tg(c*mul(-Q(a*b, 100)))[1]}"), "arith", ("Хувиудыг биш, үржүүлэгчүүдийг үржүүлнэ.", "Multiply the multipliers, not the percents."))],
             (f"Хоёр дахь хямдрал шинэ үнээс авагдана: ${big(c)} \\cdot {D(mul(-a))} = {big(c*mul(-a))}$, ${big(c*mul(-a))} \\cdot {D(mul(-b))} = {big(v)}$ төгрөг.", f"The second discount is of the new price: ${big(c)} \\cdot {D(mul(-a))} = {big(c*mul(-a))}$, ${big(c*mul(-a))} \\cdot {D(mul(-b))} = {big(v)}$ tugriks."), ("Хоёр дахь хувь аль үнээс авагдах вэ?", "The second percent is of which price?"), [f"Eq({c}*{q(mul(-a))}*{q(mul(-b))}, {v})", f"Ne({w}, {v})"])


@G.kind("find-the-mistake", 2, [(400000, 12, 6), (900000, 8, 4), (600000, 15, 8)])
def _(p, r, m):
    w, v = Q(p * r * m, 100), Q(p * r * m, 1200)
    return P(f"${big(p)}$ төгрөгийг жилийн ${r}\\%$-ийн энгийн хүүтэй ${m}$ сар хадгалуулав. Тэмүүлэн хүүг ${big(p)} \\cdot {D(Q(r, 100))} \\cdot {m} = {big(w)}$ төгрөг гэж бодов. Алдааг нь засаарай.", f"${big(p)}$ tugriks are saved for ${m}$ months at ${r}\\%$ simple interest a year. Temuulen found the interest as ${big(p)} \\cdot {D(Q(r, 100))} \\cdot {m} = {big(w)}$ tugriks. Correct the mistake.",
             (f"сарыг жил болгоогүй, {tg(v)[0]}", f"the months were not turned into years, {tg(v)[1]}"), [noerr(tg(w)), ((f"хугацаагаар үржүүлэхгүй, {tg(Q(p*r, 100))[0]}", f"the time is not needed, {tg(Q(p*r, 100))[1]}"), "ignored-time"), ((f"хувийг буруу бичсэн, {tg(w/10)[0]}", f"the percent was written wrongly, {tg(w/10)[1]}"), "decimal-shift", ("Хувийг зөв бичсэн. Хугацааг нь шалгаарай.", "The percent is right. Check the time."))],
             (f"$t = {F(m, 12)}$ жил. ${big(p)} \\cdot {D(Q(r, 100))} \\cdot {F(m, 12)} = {big(v)}$ төгрөг.", f"$t = {F(m, 12)}$ year. ${big(p)} \\cdot {D(Q(r, 100))} \\cdot {F(m, 12)} = {big(v)}$ tugriks."), ("Хүү нь жилийнх. Хугацаа ямар нэгжтэй байх ёстой вэ?", "The rate is for a year. What unit must the time have?"), [f"Eq({p}*Rational({r},100)*Rational({m},12), {v})", f"Ne({w}, {v})"])


@G.kind("find-the-mistake", 2, [(25, 20), (16, 20), (50, 40)])
def _(m, t):
    d = abs(m - t)
    w, v = Q(d * 100, m), Q(d * 100, t)
    return P(f"Савааны бодит урт ${t}$ см. Сараа ${m}$ см гэж хэмжээд хувийн алдааг ${F(d, m)} = {pc(w)}$ гэж олов. Алдааг нь засаарай.", f"A stick is really ${t}$ cm long. Saraa measured ${m}$ cm and found the percent error as ${F(d, m)} = {pc(w)}$. Correct the mistake.",
             (f"бодит уртад хуваана, ${pc(v)}$", f"divide by the true length, ${pc(v)}$"), [noerr((f"${pc(w)}$",) * 2), ((f"хуваах хэрэггүй, ${pc(d)}$", f"no division is needed, ${pc(d)}$"), "difference-as-percent"), ((f"хоёр уртыг хуваана, ${pc(Q(m*100, t))}$", f"divide the two lengths, ${pc(Q(m*100, t))}$"), "part-not-rest", ("Хүртвэрт хэмжилтийн зөрүү орно.", "The size of the error goes on top."))],
             (f"Зөрүү ${d}$ см. ${F(d, t)} = {pc(v)}$.", f"The error is ${d}$ cm. ${F(d, t)} = {pc(v)}$."), ("Алдааг аль утгатай харьцуулдаг вэ?", "Which value is the error compared with?"), [f"Eq(Rational({d},{t})*100, {q(v)})", f"Ne({q(w)}, {q(v)})"])


@G.kind("find-the-mistake", 2, [(20, 12, 30, 15), (25, 16, 40, 18), (30, 18, 20, 14)])
def _(n, a, m, b):
    u, v = Q(a * 100, n), Q(b * 100, m)
    t = tuple(table([("Анги", "Class")[k], ("Нийт сурагч", "Students")[k], ("Усан сэлэлт", "Swimmers")[k]], [["$A$", f"${n}$", f"${a}$"], ["$B$", f"${m}$", f"${b}$"]]) for k in (0, 1))
    say, tr = ("B", "A") if b > a else ("A", "B")
    x, y = max(a, b), min(a, b)
    hi, lo = max(u, v), min(u, v)
    return P(f"Анужин «${x} > {y}$ тул усанд сэлдэг сурагчдын эзлэх хувь ${say}$ ангид илүү» гэв. Зөв үү? Хоёр хувиар үндэслээрэй.{t[0].replace('Усан сэлэлт', 'Усанд сэлдэг')}", f"Anujin says: “${x} > {y}$, so class ${say}$ has the larger percent of swimmers.” Is that right? Support your answer with the two percents.{t[1]}",
             (f"буруу, ${pc(hi)} > {pc(lo)}$, ${tr}$ анги илүү", f"no, ${pc(hi)} > {pc(lo)}$, class ${tr}$ has more"), [((f"зөв, ${pc(hi)} > {pc(lo)}$, ${say}$ анги илүү", f"yes, ${pc(hi)} > {pc(lo)}$, class ${say}$ has more"), "wrong-choice"), ((f"зөв, ${x}\\% > {y}\\%$, ${say}$ анги илүү", f"yes, ${x}\\% > {y}\\%$, class ${say}$ has more"), "difference-as-percent", ("Сурагчдын тоо хувь биш.", "A number of students is not a percent.")), (("буруу, хоёр анги тэнцүү", "no, the classes are equal"), "arith")],
             (f"$A$: ${F(a, n)} = {pc(u)}$. $B$: ${F(b, m)} = {pc(v)}$. Ангиудын нийт сурагчийн тоо өөр тул тоог биш, хувийг жишнэ.", f"$A$: ${F(a, n)} = {pc(u)}$. $B$: ${F(b, m)} = {pc(v)}$. The classes differ in size, so compare percents, not numbers."), ("Анги тус бүрийн хувийг өөрийнх нь нийт сурагчаас олоорой.", "Find each percent from the size of its own class."), [f"Eq(Max(Rational({a},{n}), Rational({b},{m}))*100, {q(hi)})", f"Rational({a},{n}) {'>' if u > v else '<'} Rational({b},{m})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Хувийн алдаа, шимтгэл, холимог бодлого", "Percent error, commission and mixed problems"),
         ("Хувийн алдаа нь зөрүүг бодит утгад хуваасантай тэнцүү.", "Percent error is the size of the error divided by the true value."),
         ("Хувийн алдааг олох, хувийг хэд хэдэн алхамтай бодлогод ашиглах.", "Find percent error and use percents in problems with several steps."),
         ("Юу нь $100\\%$ болохыг эхлээд бичнэ.", "Write down first what stands for $100\\%$."))


@H.kind("direct", 1, [(250, 230), (40, 46), (80, 76)])
def _(t, g):
    d = abs(t - g)
    v = Q(d * 100, t)
    return P(f"Номин саванд ${g}$ товч байна гэж таамаглав. Тоолж үзэхэд ${t}$ товч байв. Таамаглалын хувийн алдааг олоорой.", f"Nomin guessed that a jar held ${g}$ buttons. Counting showed ${t}$. Find the percent error of the guess.",
             PC(v), [(PC(d), "difference-as-percent"), (PC(100 - v), "rest-not-part"), (PC(Q(g * 100, t)), "part-not-rest", ("Энэ нь таамагласан тоо бодит тооны хэдэн хувь болохыг харуулна.", "That is the guess as a percent of the true number.")), (PC(Q(d * 100, g)), "over-measured"), (PC(v * 2), "arith")],
             (f"Зөрүү ${max(t, g)} - {min(t, g)} = {d}$. ${F(d, t)} = {pc(v)}$.", f"The error is ${max(t, g)} - {min(t, g)} = {d}$. ${F(d, t)} = {pc(v)}$."), ("Зөрүүг бодит тоонд хуваана.", "Divide the error by the true number."), [f"Eq(Abs({g}-{t})*100/Integer({t}), {q(v)})"])


@H.kind("modelling", 2, [(500, 2), (250, 4), (800, 5)])
def _(n, p):
    d = Q(n * p, 100)
    o = lambda x: (f"${D(n-x)}$ г ба ${D(n+x)}$ г", f"${D(n-x)}$ g and ${D(n+x)}$ g")
    return P(f"Савлагаан дээр «${n}$ г, хазайлт ${p}\\%$ хүртэл» гэж бичжээ. Савлагаа хамгийн багадаа, хамгийн ихдээ хэдэн грамм жинтэй байж болох вэ?", f"A pack is marked “${n}$ g, up to ${p}\\%$ more or less.” What are the smallest and the largest mass it may have?",
             o(d), [(o(Q(p)), "difference-as-percent", ("Хувийг грамм мэт хасаж, нэмж болохгүй.", "A percent cannot be added or subtracted like grams.")), (o(d / 2), "arith", ("Хазайлт хоёр тал руу тус бүр бүтнээрээ байж болно.", "The full deviation is allowed in each direction.")), (o(d * 2), "arith")],
             (f"${n}$ г-ын ${p}\\%$ нь ${d}$ г. ${n} - {d} = {n-d}$, ${n} + {d} = {n+d}$.", f"${p}\\%$ of ${n}$ g is ${d}$ g. ${n} - {d} = {n-d}$, ${n} + {d} = {n+d}$."), (f"${n}$ г-ын ${p}\\%$ нь хэдэн грамм вэ?", f"How many grams is ${p}\\%$ of ${n}$ g?"), [f"Eq({n}*(1 - Rational({p},100)), {n-d})", f"Eq({n}*(1 + Rational({p},100)), {n+d})"])


@H.kind("compare", 2, [("50", "51", "8", "8.4"), ("20", "19", "60", "57.6"), ("40", "42", "5", "4.8")])
def _(a, x, b, y):
    u, v = abs(Q(x) - Q(a)) * 100 / Q(a), abs(Q(y) - Q(b)) * 100 / Q(b)
    g, l = ("A", "B") if u < v else ("B", "A")
    o = lambda n, p: (f"${n}$ жин, ${pc(p)}$", f"scale ${n}$, ${pc(p)}$")
    t = tuple(table([("Жин", "Scale")[k], ("Бодит (кг)", "True mass (kg)")[k], ("Заасан (кг)", "Reading (kg)")[k]], [["$A$", f"${a}$", f"${x}$"], ["$B$", f"${b}$", f"${y}$"]]) for k in (0, 1))
    return P(f"Хувийн алдаагаар нь жишвэл аль жин илүү нарийвчлалтай вэ? Түүний хувийн алдааг бичээрэй.{t[0]}", f"Judging by percent error, which scale is more accurate? Give its percent error.{t[1]}",
             o(g, min(u, v)), [(o(l, max(u, v)), "wrong-choice", ("Хувийн алдаа бага байх тусам нарийвчлалтай.", "The smaller percent error is the more accurate one.")), (o(l, min(u, v)), "wrong-choice"), (o(g, abs(Q(x) - Q(a)) if g == "A" else abs(Q(y) - Q(b))), "difference-as-percent", ("Энэ нь килограммаар илэрхийлсэн зөрүү.", "That is the error in kilograms."))],
             (f"$A$: ${D(abs(Q(x)-Q(a)))} \\div {a} = {pc(u)}$. $B$: ${D(abs(Q(y)-Q(b)))} \\div {b} = {pc(v)}$.",) * 2, ("Зөрүү бүрийг өөрийнх нь бодит жинд хуваана.", "Divide each error by its own true mass."), [f"Eq(Min(Abs({q(x)}-{a})*100/{a}, Abs({q(y)}-{b})*100/{b}), {q(min(u, v))})", f"{q(u)} {'<' if u < v else '>'} {q(v)}"])


@H.kind("reverse", 3, [(800000, 4, 1000000), (900000, 3, 1200000), (700000, 5, 1000000)])
def _(b, p, s):
    c = s - b
    v = Q(c * 100, p)
    return P(f"Худалдагч сард ${big(b)}$ төгрөгийн үндсэн цалин дээр борлуулалтын ${p}\\%$-ийн шимтгэл авдаг. Энэ сард нийт ${big(s)}$ төгрөг авчээ. Борлуулалт нь хэдэн төгрөг байсан бэ?", f"A salesperson earns ${big(b)}$ tugriks a month plus ${p}\\%$ of the sales. This month the total pay was ${big(s)}$ tugriks. How much were the sales?",
             T(v), [(T(c), "one-step-only", ("Энэ нь зөвхөн шимтгэл.", "That is only the commission.")), (T(Q(s * 100, p)), "wrong-base", ("Үндсэн цалинг хасаагүй байна.", "The base pay was not subtracted.")), (T(v / 10), "decimal-shift"), (T(Q(c * p, 100)), "divided-instead")],
             (f"Шимтгэл: ${big(s)} - {big(b)} = {big(c)}$. ${big(c)} \\div {D(Q(p, 100))} = {big(v)}$ төгрөг.", f"Commission: ${big(s)} - {big(b)} = {big(c)}$. ${big(c)} \\div {D(Q(p, 100))} = {big(v)}$ tugriks."), ("Нийт цалингийн хэд нь шимтгэл вэ?", "How much of the pay is commission?"), [f"Eq({b} + Rational({p},100)*{v}, {s})"])


@H.kind("multi-step", 2, [(90000, 10, 4), (63000, 5, 3), (120000, 15, 6)])
def _(c, p, n):
    s = c * mul(p)
    v = s / n
    return P(f"Хоолны тооцоо ${big(c)}$ төгрөг гарав. Үүн дээр ${p}\\%$-ийн үйлчилгээний хөлс нэмээд ${n}$ хүн тэнцүү хувааж төлнө. Хүн бүр хэдэн төгрөг төлөх вэ?", f"A meal costs ${big(c)}$ tugriks. A ${p}\\%$ service charge is added and ${n}$ people share the total equally. How much does each person pay?",
             T(v), [(T(s), "one-step-only", ("Энэ нь бүгдийн төлөх дүн.", "That is what they pay together.")), (T(Q(c, n)), "one-step-only", ("Үйлчилгээний хөлс нэмээгүй байна.", "The service charge was left out.")), (T(c * Q(p, 100) / n), "part-not-rest", ("Энэ нь зөвхөн үйлчилгээний хөлсөөс ногдох хэсэг.", "That is only a share of the service charge.")), (T(v + 1000), "arith"), (T(c * mul(-p) / n), "direction")],
             (f"${big(c)} \\cdot {D(mul(p))} = {big(s)}$, ${big(s)} \\div {n} = {big(v)}$ төгрөг.", f"${big(c)} \\cdot {D(mul(p))} = {big(s)}$, ${big(s)} \\div {n} = {big(v)}$ tugriks."), ("Эхлээд үйлчилгээний хөлстэй нийт дүнг олоорой.", "First find the total with the service charge."), [f"Eq({c}*{q(mul(p))}/{n}, {v})"])


@H.kind("multi-step", 3, [(200, 15, 100), (300, 20, 100), (150, 8, 250)])
def _(m, p, w):
    s = Q(m * p, 100)
    v = s * 100 / (m + w)
    return P(f"${p}\\%$-ийн давстай ${m}$ г уусмал дээр ${w}$ г ус нэмэв. Шинэ уусмалын хэдэн хувь нь давс вэ?", f"${w}$ g of water is added to ${m}$ g of a solution that is ${p}\\%$ salt. What percent of the new solution is salt?",
             PC(v), [(PC(Q(p)), "wrong-base", ("Давс хэвээрээ боловч уусмалын жин нэмэгдсэн.", "The salt is the same but the solution is heavier.")), (PC(Q(s * 100, w)), "wrong-base", ("Нэмсэн усанд биш, нийт уусмалд хуваана.", "Divide by the whole solution, not by the added water.")), (PC(s), "difference-as-percent", ("Энэ нь давсны жин граммаар.", "That is the mass of salt in grams.")), (PC(Q(p, 2)), "arith")],
             (f"Давс: ${D(Q(p, 100))} \\cdot {m} = {s}$ г. Шинэ уусмал: ${m} + {w} = {m+w}$ г. ${F(s, m+w)} = {pc(v)}$.", f"Salt: ${D(Q(p, 100))} \\cdot {m} = {s}$ g. New solution: ${m} + {w} = {m+w}$ g. ${F(s, m+w)} = {pc(v)}$."), ("Ус нэмэхэд давсны хэмжээ өөрчлөгдөх үү?", "Does the amount of salt change when water is added?"), [f"Eq({m}*Rational({p},100)/({m}+{w})*100, {q(v)})"])


@H.kind("reverse", 3, [(-8, 460), (5, 210), (-4, 288)])
def _(p, g):
    m = mul(p)
    v = g / m
    G_ = lambda z: whole(Q(z), "г", "g")
    return P(f"Жин бодит жингээс ${abs(p)}\\%$-иар {'их' if p > 0 else 'бага'} зааж, ${g}$ г гэж харуулав. Бодит жин хэдэн грамм вэ?", f"A scale reads ${g}$ g, which is ${abs(p)}\\%$ {'more' if p > 0 else 'less'} than the true mass. What is the true mass in grams?",
             G_(v), [(G_(g * mul(-p)), "same-percent-back", ("Хувь нь заасан жингээс биш, бодит жингээс авагдсан.", "The percent is of the true mass, not of the reading.")), (G_(g * m), "divided-instead"), (G_(g - p), "difference-as-percent", ("Хувийг грамм мэт нэмж, хасаж болохгүй.", "A percent cannot be added like grams.")), (G_(abs(v - g)), "part-not-rest"), (G_(v + 10), "arith", *([("Энэ нь жингийн заасан тоо, бодит жин биш.", "That is the reading of the scale, not the true mass.")] if v + 10 == g else []))],
             (f"${g}$ г нь бодит жингийн ${100+p}\\%$: ${g} \\div {D(m)} = {v}$ г.", f"${g}$ g is ${100+p}\\%$ of the true mass: ${g} \\div {D(m)} = {v}$ g."), ("$100\\%$ нь аль жин вэ?", "Which mass is $100\\%$?"), [f"Eq({v}*{q(m)}, {g})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхам шаардах бодлого.", "Problems that take several steps."),
         ("Хувийн бүх мэдлэгийг хамтад нь ашиглах.", "Use everything about percents together."),
         ("Өөрчлөгдөхгүй үлдэж байгаа хэмжээг олоод түүнээс эхэлнэ.", "Look for the amount that does not change and start from it."))


@X.kind("multi-step", 5, [(20, 90, 20), (40, 85, 25), (30, 80, 40)])
def _(m, a, b):
    s = Q(m * (100 - a), 100)
    v = s * 100 / (100 - b)
    K = lambda z: U(z, "кг", "kg")
    return P(f"${m}$ кг шинэ жимсний ${a}\\%$ нь ус. Хатаасны дараа жимсний ${b}\\%$ нь ус болжээ. Хатаасан жимс хэдэн кг жинтэй вэ?", f"${m}$ kg of fresh fruit is ${a}\\%$ water. After drying, the fruit is ${b}\\%$ water. How many kilograms does the dried fruit weigh?",
             K(v), [(K(Q(m * (100 - a + b), 100)), "added-percents"), (K(s), "one-step-only", ("Энэ нь усгүй хэсгийн жин. Хатаасан жимсэнд бага зэрэг ус үлдсэн.", "That is the part without water. The dried fruit still holds some water.")), (K(s * mul(b)), "wrong-base", (f"Ус нь хатаасан жимсний ${b}\\%$, усгүй хэсгийнх биш.", f"Water is ${b}\\%$ of the dried fruit, not of the dry part.")), (K(Q(m * b, 100)), "wrong-base")],
             (f"Усгүй хэсэг өөрчлөгдөхгүй: ${D(Q(100-a, 100))} \\cdot {m} = {D(s)}$ кг. Энэ нь хатаасан жимсний ${100-b}\\%$: ${D(s)} \\div {D(Q(100-b, 100))} = {D(v)}$ кг.", f"The part without water stays the same: ${D(Q(100-a, 100))} \\cdot {m} = {D(s)}$ kg. It is ${100-b}\\%$ of the dried fruit: ${D(s)} \\div {D(Q(100-b, 100))} = {D(v)}$ kg."), ("Хатаахад юу нь өөрчлөгдөхгүй вэ?", "What does not change while the fruit dries?"), [f"Eq({q(v)}*Rational({100-b},100), {m}*Rational({100-a},100))"])


@X.kind("multi-step", 5, [(40, 5, 50), (25, 15, 40), (70, 6, 75)])
def _(p, k, r):
    n = Q((100 - r) * k, r - p)
    g = n * (100 - p) / 100
    S = lambda z: whole(Q(z), "сурагч", "students")
    return P(f"Дугуйлангийн сурагчдын ${p}\\%$ нь хөвгүүд байв. ${k}$ хөвгүүн нэмж элсэхэд хөвгүүд ${r}\\%$ болжээ. Анх дугуйланд нийт хэдэн сурагч байсан бэ?", f"In a club ${p}\\%$ of the students were boys. After ${k}$ more boys joined, ${r}\\%$ were boys. How many students were in the club at first?",
             S(n), [(S(n + k), "one-step-only", ("Энэ нь элссэний дараах тоо.", "That is the number after they joined.")), (S(Q(k * 100, r - p)), "wrong-base", ("Хоёр хувь өөр өөр нийт тооноос авагдсан.", "The two percents are of different totals.")), (S(g), "one-step-only", ("Энэ нь зөвхөн охидын тоо.", "That is only the number of girls.")), (S(n - k), "direction")],
             (f"Охидын тоо өөрчлөгдөөгүй. Анх $n$ сурагч байсан бол ${D(Q(100-p, 100))}n = {D(Q(100-r, 100))}(n + {k})$. Эндээс ${D(Q(r-p, 100))}n = {D(Q((100-r)*k, 100))}$, $n = {n}$.", f"The number of girls did not change. If there were $n$ students at first, ${D(Q(100-p, 100))}n = {D(Q(100-r, 100))}(n + {k})$. So ${D(Q(r-p, 100))}n = {D(Q((100-r)*k, 100))}$ and $n = {n}$."), ("Охидын тоо өөрчлөгдсөн үү?", "Did the number of girls change?"), [f"Eq(Rational({p},100)*{n} + {k}, Rational({r},100)*({n} + {k}))"])


@X.kind("multi-step", 4, [(50, 20, 6000), (40, 10, 13000), (60, 25, 14000)])
def _(a, b, g):
    m = mul(a) * mul(-b) - 1
    v = g / m
    return P(f"Худалдаачин барааны авсан үнэ дээр ${a}\\%$ нэмж үнэлээд, дараа нь ${b}\\%$ хямдруулж зарав. Ингэхэд ${big(g)}$ төгрөгийн ашиг олжээ. Барааг хэдэн төгрөгөөр авсан бэ?", f"A trader marks an item ${a}\\%$ above the buying price and then sells it at ${b}\\%$ off. The profit is ${big(g)}$ tugriks. What was the buying price?",
             T(v), [(T(g * 100 / Q(a - b)), "added-percents"), (T(v * mul(a)), "wrong-label", ("Энэ нь хямдрахаас өмнөх үнэ.", "That is the price before the discount.")), (T(v + g), "wrong-label", ("Энэ нь зарсан үнэ.", "That is the selling price.")), (T(g * 100 / Q(a)), "one-step-only")],
             (f"${D(mul(a))} \\cdot {D(mul(-b))} = {D(m+1)}$, өөрөөр хэлбэл ашиг нь авсан үнийн ${pc(m*100)}$. ${big(g)} \\div {D(m)} = {big(v)}$ төгрөг.", f"${D(mul(a))} \\cdot {D(mul(-b))} = {D(m+1)}$, so the profit is ${pc(m*100)}$ of the buying price. ${big(g)} \\div {D(m)} = {big(v)}$ tugriks."), ("Авсан үнийг $100\\%$ гэвэл зарсан үнэ хэдэн хувь вэ?", "If the buying price is $100\\%$, what percent is the selling price?"), [f"Eq({v}*{q(mul(a))}*{q(mul(-b))} - {v}, {g})"])


PARTS = [A, B, C, D_, E, G_, G, H, X]
