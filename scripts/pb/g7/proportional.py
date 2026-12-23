# -*- coding: utf-8 -*-
"""Grade 7 · Proportional relationships.

Skill: decide whether two quantities are proportional, find the constant k from
a pair, a table, a graph or a story, and use y = kx or a proportion to solve.
What goes wrong: dividing the wrong way round, adding instead of multiplying,
checking one column only, taking every line for proportional, mixing units
across a proportion, flipping the wrong fraction.
Can do it: from one real measurement, find the rate per unit, write y = kx and
answer questions in both directions, with units.
"""
from bank_kit import WHY, F, Part, W, big, plane, pt, rat, table
from bank_kit import P as _P
from sympy import Rational as Q

UNIT, PREFIX = "proportional-relationships", "g7-pr"
TITLE = ("Пропорционал хамаарал", "Proportional Relationships")
BLURB = ("Нэгжид ногдох хэмжээ, пропорционал хамаарлыг таних, пропорционал коэффициент, график, пропорц бодох, өгүүлбэртэй бодлого.",
         "Unit rates with fractions, recognising proportionality, the constant of proportionality, graphs, solving proportions and word problems.")
MASTERY = {
    "skill": ("Хоёр хэмжигдэхүүн пропорционал эсэхийг хүснэгт, график, өгүүлбэрээс таньж, коэффициентийг олоод $y = kx$ буюу пропорцоор бодно.",
              "Recognise a proportional relationship in a table, a graph or a story, find its constant, and solve with $y = kx$ or a proportion."),
    "mistakes": [
        ("Урвуу хуваах: $y \\div x$ байх ёстойг $x \\div y$ гэж бодох.", "Dividing the wrong way round: $x \\div y$ in place of $y \\div x$."),
        ("Үржүүлэхийн оронд ижил тоо нэмэх.", "Adding the same number instead of multiplying."),
        ("Хүснэгтийн ганц баганыг шалгаад пропорционал гэж дүгнэх.", "Calling a table proportional after checking one column."),
        ("Координатын эхийг дайрдаггүй шулууныг пропорционал гэж үзэх.", "Taking a line that misses the origin for a proportional graph."),
        ("Пропорцын хоёр талд нэгжүүдийг өөр өөр байрлуулах.", "Putting the units in different places on the two sides of a proportion."),
    ],
    "canDo": ("Нэг хэмжилтээс нэгжид ногдох хэмжээг олж, $y = kx$ тэгшитгэл бичээд аль ч хэмжигдэхүүнийг нөгөөгөөр нь олно.",
              "From one measurement, find the unit rate, write $y = kx$ and find either quantity from the other."),
}
WHY.update({
    "rate-upside-down": ("Хуваалтыг урвуу хийжээ.", "The division is the wrong way round."),
    "added-instead": ("Үржүүлэхийн оронд нэмжээ.", "Added instead of multiplying."),
    "multiplied-not-divided": ("Хуваахын оронд үржүүлжээ.", "Multiplied instead of dividing."),
    "forgot-to-divide": ("Хуваах алхмыг орхижээ.", "The division was left out."),
    "one-step-only": ("Бодолт дутуу байна. Дараагийн алхмыг хийгээрэй.", "The work stops too early. One more step is needed."),
    "wrong-side": ("Нөгөө хэмжигдэхүүнийг олжээ.", "That is the other quantity."),
    "swap-xy": ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "one-column": ("Ганц багана хангалтгүй. Бүх баганыг шалгана.", "One column is not enough. Check them all."),
    "both-grow": ("Хоёулаа өсөх нь хангалтгүй. Харьцаа нь тогтмол байх ёстой.", "Growing together is not enough. The ratio must stay the same."),
    "line-is-proportional": ("Шулуун байх нь хангалтгүй. График координатын эхийг дайрах ёстой.", "A straight line is not enough. It must pass through the origin."),
    "units-crossed": ("Хоёр талын хүртвэрт ижил нэгж байх ёстой.", "Both numerators must be in the same unit."),
    "unit-conversion": ("Нэгж шилжүүлэхдээ алдсан байна.", "The units were converted wrongly."),
    "always-proportional": ("Энэ хоёр хэмжигдэхүүн пропорционал биш.", "These two quantities are not proportional."),
    "wrong-choice": ("Хоёр утгыг тус тусад нь бодоод жишээрэй.", "Work out both values, then compare."),
    "wrong-reason": ("Энэ нь энд гарсан алдаа биш.", "That is not the mistake made here."),
    "misread": ("Графикийг буруу уншжээ. Тэнхлэгийн хуваарийг шалгаарай.", "The graph was misread. Check the scale."),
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


def U(v, mn, en, f=D):
    return (f"${f(v)}$ {mn}", f"${f(v)}$ {en}")


def T(v):
    """Money: whole tugriks only."""
    return U(v, "төгрөг", "tugriks") if Q(v).q == 1 and v > 0 else None


def tab(x, y, xs, ys, f=rat):
    c = lambda v: f"${v}$" if isinstance(v, str) else f"${f(v)}$"
    return tuple(table([x[k], *map(c, xs)], [[y[k], *map(c, ys)]]) for k in (0, 1))


XX, YY = ("$x$", "$x$"), ("$y$", "$y$")
KM_H = ("км/ц", "km/h")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Нэгжид ногдох хэмжээ", "Unit rates"),
         ("Нэг нэгжид хэд ногдохыг олно. Хоёр тоо хоёулаа бутархай байсан ч хуваана.", "Find how much belongs to one unit. Divide, even when both numbers are fractions."),
         ("Бүхэл ба бутархай хэмжээнээс нэгжид ногдох хэмжээг олж, ашиглах.", "Find and use a unit rate from whole or fractional amounts."),
         ("«Нэг» нь аль хэмжигдэхүүнийх болохыг тогтоогоод түүнд хуваана.", "Decide which quantity should become one, and divide by it."))


@A.kind("direct", 1, [(Q(9), Q(3, 4)), (Q(15, 2), Q(1, 2)), (Q(7), Q(2, 3))])
def _(d, t):
    v = d / t
    return P(f"Дугуйчин ${rat(t)}$ цагт ${rat(d)}$ км явжээ. Хурд нь хэдэн км/ц вэ?", f"A cyclist rides ${rat(d)}$ km in ${rat(t)}$ of an hour. What is the speed in km/h?",
             U(v, *KM_H, rat), [(U(t/d, *KM_H, rat), "rate-upside-down"), (U(d*t, *KM_H, rat), "multiplied-not-divided"), (U(d, *KM_H, rat), "forgot-to-divide")],
             (f"Зайг хугацаанд хуваана: ${rat(d)} \\div {rat(t)} = {rat(d)} \\cdot {F(t.q, t.p)} = {rat(v)}$.", f"Divide distance by time: ${rat(d)} \\div {rat(t)} = {rat(d)} \\cdot {F(t.q, t.p)} = {rat(v)}$."),
             ("Бутархайд хуваахдаа урвуу тоогоор нь үржүүлнэ.", "To divide by a fraction, multiply by its reciprocal."), [f"Eq({q(d)}/{q(t)}, {q(v)})"])


@A.kind("figure", 1, [(("будаа", "rice"), ("кг", "kg"), (2, 5, 10), (9000, 21000, 43000)), (("жүүс", "juice"), ("л", "l"), (Q(1, 2), 1, Q(3, 2)), (2000, 3800, 5400)), (("самар", "nuts"), ("кг", "kg"), (Q(1, 4), Q(1, 2), 2), (7000, 15000, 58000))])
def _(g, u, xs, ys):
    r = [Q(y) / x for x, y in zip(xs, ys)]
    m = min(r)
    o = sorted(v for v in r if v != m)
    each = (f"Гурван савлагаанд $1$ {u[0]} нь хэдэн төгрөг болохыг тус тусад нь бодоод жишээрэй.", f"Work out the price of $1$ {u[1]} for all three packs, then compare.")
    t = tab((f"Савлагаа ({u[0]})", f"Pack ({u[1]})"), ("Үнэ (төгрөг)", "Price (tugriks)"), xs, ys, D)
    return P(f"Дэлгүүрт {g[0]} гурван савлагаатай байна. Хамгийн хямд тусах савлагаанд $1$ {u[0]} нь хэдэн төгрөг вэ?{t[0]}", f"A shop sells {g[1]} in three packs. In the pack that is the best value, what does $1$ {u[1]} cost?{t[1]}",
             T(m), [(T(o[0]), "wrong-choice", each), (T(o[1]), "wrong-choice", each), (T(min(ys)), "forgot-to-divide", ("Энэ нь савлагааны үнэ. Хэмжээнд нь хуваана.", "That is the price of a pack. Divide by its size.")), (T(m + 100), "arith")],
             ("Үнийг хэмжээнд хуваана: " + ", ".join(f"${big(y)} \\div {D(x)} = {big(v)}$" for x, y, v in zip(xs, ys, r)) + ".", "Divide price by size: " + ", ".join(f"${big(y)} \\div {D(x)} = {big(v)}$" for x, y, v in zip(xs, ys, r)) + "."),
             ("Савлагаа тус бүрийн үнийг хэмжээнд нь хуваана.", "For each pack divide the price by the size."), [f"Eq(Min({', '.join(f'{y}/{q(x)}' for x, y in zip(xs, ys))}), {m})"])


@A.kind("reverse", 2, [(6000, 4500), (8000, 5000), (9000, 12000)])
def _(p, m):
    v = Q(m, p)
    return P(f"$1$ кг алим ${big(p)}$ төгрөг. ${big(m)}$ төгрөгөөр хэдэн кг алим авч болох вэ? Хариуг бутархайгаар бичээрэй.", f"Apples cost ${big(p)}$ tugriks for $1$ kg. How many kilograms can you buy for ${big(m)}$ tugriks? Answer as a fraction.",
             U(v, "кг", "kg", rat), [(U(1/v, "кг", "kg", rat), "rate-upside-down"), (U(Q(abs(p-m), p), "кг", "kg", rat), "added-instead", ("Хоёр үнийг хасахын оронд хуваана.", "Divide the two prices, do not subtract them.")), (U(Q(abs(p-m), 1000), "кг", "kg", rat), "added-instead", ("Хоёр үнийг хасахын оронд хуваана.", "Divide the two prices, do not subtract them.")), (U(Q(abs(p-m), m), "кг", "kg", rat), "arith")],
             (f"${F(big(m), big(p))} = {rat(v)}$ кг.", f"${F(big(m), big(p))} = {rat(v)}$ kg."),
             (f"${big(m)}$ төгрөг нь $1$ кг-ийн үнээс их үү, бага уу?", f"Is ${big(m)}$ tugriks more or less than the price of $1$ kg?"), [f"Eq({p}*{q(v)}, {m})"])


@A.kind("multi-step", 2, [(Q(1, 2), Q(2, 3)), (Q(1, 3), Q(2, 5)), (Q(3, 4), Q(5, 8))])
def _(t, s):
    v = t / s
    return P(f"Цорго ${rat(t)}$ цагт савны ${rat(s)}$ хэсгийг дүүргэнэ. Хоосон сав бүтнээрээ хэдэн цагт дүүрэх вэ?", f"A tap fills ${rat(s)}$ of a tank in ${rat(t)}$ of an hour. How many hours does it take to fill the whole empty tank?",
             U(v, "цаг", "hours", rat), [(U(1/v, "цаг", "hours", rat), "rate-upside-down", ("Энэ нь нэг цагт дүүргэх хэсэг.", "That is the part filled in one hour.")), (U(t*s, "цаг", "hours", rat), "multiplied-not-divided"), (U(t+1-s, "цаг", "hours", rat), "added-instead", ("Дүүрээгүй хэсгийг хугацаан дээр нэмжээ. Хугацааг дүүргэсэн хэсэгт хуваана.", "The unfilled part was added to the time. Divide the time by the part filled."))],
             (f"Хугацааг дүүргэсэн хэсэгт хуваана: ${rat(t)} \\div {rat(s)} = {rat(t)} \\cdot {F(s.q, s.p)} = {rat(v)}$ цаг.", f"Divide the time by the part filled: ${rat(t)} \\div {rat(s)} = {rat(t)} \\cdot {F(s.q, s.p)} = {rat(v)}$ hours."),
             ("Энд «нэг» нь бүтэн сав.", "Here the unit is one whole tank."), [f"Eq({q(s)}*{q(v)}/{q(t)}, 1)"])


@A.kind("recall", 2, [(100, 20), (150, 15), (250, 20)])
def _(d, t):
    m = Q(d, t)
    v = m * Q(3600, 1000)
    return P(f"Дугуйчин ${d}$ метрийг ${t}$ секундэд туулав. Хурдыг нь км/ц-ээр илэрхийлээрэй.", f"A cyclist covers ${d}$ metres in ${t}$ seconds. Give the speed in km/h.",
             U(v, *KM_H), [(U(m, *KM_H), "one-step-only", ("Энэ нь м/с-ээр илэрхийлсэн хурд.", "That is the speed in m/s.")), (U(m*60, *KM_H), "unit-conversion"), (U(m*Q(60, 1000), *KM_H), "unit-conversion", ("Энэ нь нэг минутад явах км.", "That is the number of km in one minute."))],
             (f"Секундэд ${d} \\div {t} = {D(m)}$ м. Цагт ${D(m)} \\cdot 3600 = {big(m*3600)}$ м, өөрөөр хэлбэл ${D(v)}$ км.", f"In one second: ${d} \\div {t} = {D(m)}$ m. In one hour: ${D(m)} \\cdot 3600 = {big(m*3600)}$ m, that is ${D(v)}$ km."),
             ("Нэг цагт $3600$ секунд, нэг км-т $1000$ метр бий.", "An hour has $3600$ seconds and a kilometre has $1000$ metres."), [f"Eq(Rational({d},{t})*3600/1000, {q(v)})"])


@A.kind("explain", 2, [(10, 4, "$10$ алим нийт $4$ кг жинтэй.", "$10$ apples weigh $4$ kg in total.", ("нэг алимны дундаж жин (кг)", "the average mass of one apple (kg)"), ("$1$ кг-д ногдох алимны тоо", "the number of apples in $1$ kg"), ("бүх алимны жин (кг)", "the mass of all the apples (kg)")),
                       (45, 6, "Хэвлэгч $6$ минутад $45$ хуудас хэвлэнэ.", "A printer prints $45$ pages in $6$ minutes.", ("нэг хуудас хэвлэх хугацаа (мин)", "the time for one page (min)"), ("$1$ минутад хэвлэх хуудас", "the pages printed in $1$ minute"), ("бүх хуудсыг хэвлэх хугацаа (мин)", "the time for all the pages (min)")),
                       (3, 40, "Машин $3$ л бензинээр $40$ км явна.", "A car goes $40$ km on $3$ l of petrol.", ("$1$ л бензинээр явах зай (км)", "the distance on $1$ l of petrol (km)"), ("$1$ км-т зарцуулах бензин (л)", "the petrol used for $1$ km (l)"), ("нийт явсан зай (км)", "the whole distance (km)"))])
def _(a, b, mn, en, good, inv, whole):
    return P(f"{mn} ${b} \\div {a}$ гэсэн ногдвор юуг илэрхийлэх вэ?", f"{en} What does the quotient ${b} \\div {a}$ tell us?",
             good, [(inv, "rate-upside-down"), (whole, "forgot-to-divide", ("Энэ нь хуваахаас өмнөх тоо.", "That is the number before dividing.")), (("хоёр хэмжээний ялгавар", "the difference of the two amounts"), "added-instead", ("Хуваах нь хасахаас өөр.", "Dividing is not subtracting."))],
             (f"${b}$-г ${a}$ тэнцүү хэсэгт хуваахад нэг хэсэгт ногдох хэмжээ гарна.".replace(f"${b}$-г", W(b, "acc")), f"Sharing ${b}$ into ${a}$ equal parts gives the amount for one part."),
             ("Хуваагч нь аль хэмжигдэхүүн бэ? Тэр нь «нэг» болно.", "Which quantity is the divisor? That one becomes one."), [f"Eq(Rational({b},{a})*{a}, {b})", f"Ne(Rational({b},{a}), Rational({a},{b}))"])


@A.kind("compare", 3, [(Q(2, 3), Q(1, 6), Q(3, 4), Q(1, 4)), (Q(1, 2), Q(1, 8), Q(5, 6), Q(1, 6)), (Q(3, 5), Q(1, 10), Q(3, 2), Q(1, 3))])
def _(a, s, b, t):
    u, v = a / s, b / t
    hi, lo = (("Болд", "Bold"), ("Сараа", "Saraa")) if u > v else (("Сараа", "Saraa"), ("Болд", "Bold"))
    d = abs(u - v)
    o = lambda w, x: (f"{w[0]}, ${rat(x)}$ км/ц-ээр", f"{w[1]}, by ${rat(x)}$ km/h")
    return P(f"Болд ${rat(s)}$ цагт ${rat(a)}$ км, Сараа ${rat(t)}$ цагт ${rat(b)}$ км алхав. Хэн нь хэдэн км/ц-ээр хурдан алхсан бэ?", f"Bold walks ${rat(a)}$ km in ${rat(s)}$ of an hour and Saraa walks ${rat(b)}$ km in ${rat(t)}$ of an hour. Who is faster, and by how many km/h?",
             o(hi, d), [(o(lo, d), "wrong-choice"), (o(lo, abs(1/u-1/v)), "rate-upside-down"), (o(hi if (a > b) == (u > v) else lo, abs(a-b)), "forgot-to-divide", ("Энэ нь зайн ялгавар. Хугацааг тооцоогүй.", "That is the difference in distance. The time was ignored.")), (o(hi, max(u, v)), "one-step-only")],
             (f"Болд: ${rat(a)} \\div {rat(s)} = {rat(u)}$. Сараа: ${rat(b)} \\div {rat(t)} = {rat(v)}$. Ялгавар нь ${rat(d)}$ км/ц.", f"Bold: ${rat(a)} \\div {rat(s)} = {rat(u)}$. Saraa: ${rat(b)} \\div {rat(t)} = {rat(v)}$. The difference is ${rat(d)}$ km/h."),
             ("Хүн тус бүрийн хурдыг олоорой.", "Find each speed first."), [f"Eq(Abs({q(a)}/{q(s)} - {q(b)}/{q(t)}), {q(d)})", f"{q(a)}/{q(s)} {'>' if u > v else '<'} {q(b)}/{q(t)}"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Пропорционал уу, үгүй юу?", "Proportional or not?"),
         ("Хос бүрд $y \\div x$ ижил гарвал $y$ нь $x$-тэй пропорционал.", "If $y \\div x$ is the same for every pair, $y$ is proportional to $x$."),
         ("Пропорционал хамаарлыг хүснэгт, тэгшитгэл, өгүүлбэрээс таних.", "Recognise proportionality in a table, an equation or a story."),
         ("Бүх хосын харьцааг шалгана. Нэг нь зөрвөл пропорционал биш.", "Check the ratio of every pair. One that differs is enough to say no."))


@B.kind("figure", 1, [((3, 5, 8), (9, 15, 22)), ((2, 4, 6), (7, 14, 21)), ((1, 2, 4), (5, 8, 14))])
def _(xs, ys):
    r = [Q(y, x) for x, y in zip(xs, ys)]
    t = tab(XX, YY, xs, ys)
    bad = next((i for i, v in enumerate(r) if v != r[0]), None)
    if bad is None:
        good = (f"Тийм, $k = {rat(r[0])}$", f"yes, $k = {rat(r[0])}$")
        w = [((f"Тийм, $k = {rat(1/r[0])}$", f"yes, $k = {rat(1/r[0])}$"), "rate-upside-down"), (("Үгүй, $y$ нь $x$-ээс хурдан өсөж байна", "no, $y$ grows faster than $x$"), "both-grow", ("Хурдан өсөх нь саад болохгүй. Харьцааг нь шалгаарай.", "Growing faster is fine. Check the ratio.")), ((f"Тийм, $k = {ys[0]}$", f"yes, $k = {ys[0]}$"), "forgot-to-divide")]
        why = (f"Гурван хос бүгд $y \\div x = {rat(r[0])}$ гэсэн ижил харьцаатай.", f"All three pairs give the same ratio, $y \\div x = {rat(r[0])}$.")
        ck = [f"Eq(Rational({ys[i]},{xs[i]}), Rational({ys[0]},{xs[0]}))" for i in (1, 2)]
    else:
        e = f"{F(ys[0], xs[0])} \\ne {F(ys[bad], xs[bad])}"
        good = (f"Үгүй, ${e}$", f"no, ${e}$")
        w = [(("Тийм, $x$ өсөхөд $y$ өсөж байна", "yes, $y$ grows when $x$ grows"), "both-grow"), ((f"Тийм, $k = {rat(r[0])}$", f"yes, $k = {rat(r[0])}$"), "one-column"), (("Үгүй, $y$ нь $x$-ээс их байна", "no, $y$ is larger than $x$"), "wrong-reason", ("Аль нь их байх нь хамаагүй. Харьцааг нь шалгана.", "Which is larger does not matter. Check the ratio."))]
        why = (f"${F(ys[0], xs[0])} = {rat(r[0])}$, харин ${F(ys[bad], xs[bad])}$ үүнтэй тэнцэхгүй. Иймд ${e}$.", f"${F(ys[0], xs[0])} = {rat(r[0])}$, but ${F(ys[bad], xs[bad])}$ is not equal to it. So ${e}$.")
        ck = [f"Ne(Rational({ys[0]},{xs[0]}), Rational({ys[bad]},{xs[bad]}))"]
    return P(f"$y$ нь $x$-тэй пропорционал уу? Хариугаа харьцаагаар үндэслээрэй.{t[0]}", f"Is $y$ proportional to $x$? Support your answer with ratios.{t[1]}", good, w, why, ("Багана бүрд $y$-ийг $x$-д хуваагаарай.", "Divide $y$ by $x$ in every column."), ck)


@B.kind("reverse", 2, [(4, 10, 6, 35), (6, 4, 9, 10), (8, 6, 20, 9)])
def _(x1, y1, x2, y3):
    k = Q(y1, x1)
    a, b = k * x2, y3 / k
    t = tab(XX, YY, (x1, x2, "b"), (y1, "a", y3))
    o = lambda u, v: f"$a = {rat(u)},\\ b = {rat(v)}$"
    return P(f"Хүснэгтэд $y$ нь $x$-тэй пропорционал. $a$ ба $b$-г олоорой.{t[0]}", f"In the table $y$ is proportional to $x$. Find $a$ and $b$.{t[1]}",
             o(a, b), [(o(y1 + x2 - x1, x1 + y3 - y1), "added-instead"), (o(a, k * y3), "swap-xy", ("$b$ нь $x$-ийн мөрөнд байгаа тул хуваана.", "$b$ is in the row of $x$, so divide.")), (o(x2 / k, b), "rate-upside-down"), (o(a + k, b + 1), "arith")],
             (f"$k = {F(y1, x1)} = {rat(k)}$. $a = {rat(k)} \\cdot {x2} = {rat(a)}$, $b = {y3} \\div {rat(k)} = {rat(b)}$.",) * 2, ("Бүтэн баганаас $k$-г олоорой.", "Find $k$ from the complete column."),
             [f"Eq({q(a)}/{x2}, Rational({y1},{x1}))", f"Eq({y3}/{q(b)}, Rational({y1},{x1}))"])


@B.kind("multi-step", 2, [(12, 4, 4), (10, 2, 2), (14, 2, 1)])
def _(a, b, t):
    r, v = Q(a, b), Q(a + t, b + t)
    return P(f"Ах ${a}$ настай, дүү ${b}$ настай тул ахын нас дүүгийн наснаас ${rat(r)}$ дахин их байна. ${t}$ жилийн дараа ахын нас дүүгийн наснаас хэд дахин их байх вэ?", f"A boy is ${a}$ and his sister is ${b}$, so he is ${rat(r)}$ times as old as she is. How many times as old as his sister will he be in ${t}$ {'year' if t == 1 else 'years'}?",
             U(v, "дахин", "times"), [(U(r, "дахин", "times"), "always-proportional", ("Хоёулангийнх нь нас ижил тоогоор нэмэгдэх тул харьцаа өөрчлөгдөнө.", "Both ages grow by the same number, so the ratio changes.")), (U(r + t, "дахин", "times"), "added-instead", ("Жилийг харьцаан дээр нэмжээ. Хоёр хүний насан дээр тус бүрд нь нэмнэ.", "The years were added to the ratio. Add them to each person's age.")), (U(a - b, "дахин", "times"), "added-instead", ("Энэ нь насны зөрүү.", "That is the difference of the ages."))],
             (f"${t}$ жилийн дараа ${a+t}$ ба ${b+t}$ настай болно: ${a+t} \\div {b+t} = {rat(v)}$. Харьцаа тогтмол биш тул хоёр хүний нас пропорционал биш.", f"In ${t}$ {'year' if t == 1 else 'years'} they will be ${a+t}$ and ${b+t}$: ${a+t} \\div {b+t} = {rat(v)}$. The ratio is not constant, so two people's ages are not proportional."),
             ("Эхлээд хоёр хүний шинэ насыг олоорой.", "First find both new ages."), [f"Eq(Rational({a}+{t}, {b}+{t}), {q(v)})", f"Ne({q(v)}, Rational({a},{b}))"])


SHAPES = [(("Квадратын тал", "Side of a square"), ("Периметр", "Perimeter"), ("Талбай", "Area"), 4, 1, (1, 2, 3)),
          (("Тэгш өнцөгтийн өргөн", "Width of a rectangle"), ("Талбай", "Area"), ("Периметр", "Perimeter"), 6, 2, (1, 3, 4)),
          (("Кубийн ирмэг", "Edge of a cube"), ("Ирмэгүүдийн нийт урт", "Total edge length"), ("Гадаргуугийн талбай", "Surface area"), 12, 6, (1, 2, 5))]


@B.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    x, r1, r2, k, s, xs = SHAPES[i]
    lin_, sq = [k * v for v in xs], [s * v * v for v in xs]
    rows = [(r1, sq if i == 1 else lin_), (r2, lin_ if i == 1 else sq)]
    good, bad = (r2, r1) if i == 1 else (r1, r2)
    lo = lambda w: (w[0][0].lower() + w[0][1:], w[1].lower())
    t = [table([x[j], *[f"${v}$" for v in xs]], [[n[j], *[f"${v}$" for v in vs]] for n, vs in rows]) for j in (0, 1)]
    o = lambda w, c: (f"{lo(w)[0]}, $k = {c}$", f"{lo(w)[1]}, $k = {c}$")
    return P(f"Хоёр хэмжигдэхүүний аль нь эхний мөрийн хэмжигдэхүүнтэй пропорционал вэ? Коэффициентийг нь бичээрэй.{t[0]}", f"Which of the two quantities is proportional to the one in the first row? Write its constant.{t[1]}",
             o(good, k), [(o(bad, s), "one-column"), (o(bad, k), "wrong-choice"), (("хоёулаа", "both"), "both-grow"), (o(good, f"\\frac{{1}}{{{k}}}"), "rate-upside-down")],
             (f"{good[0]}: " + ", ".join(f"${a} \\div {b} = {k}$" for a, b in zip(lin_, xs)) + f". {bad[0]}: ${sq[0]} \\div {xs[0]} = {s*xs[0]}$, ${sq[1]} \\div {xs[1]} = {s*xs[1]}$, харьцаа нь өөрчлөгдөж байна.", f"{good[1]}: " + ", ".join(f"${a} \\div {b} = {k}$" for a, b in zip(lin_, xs)) + f". {bad[1]}: ${sq[0]} \\div {xs[0]} = {s*xs[0]}$, ${sq[1]} \\div {xs[1]} = {s*xs[1]}$, so its ratio changes."),
             ("Доорх хоёр мөрийн тоо бүрийг эхний мөрийн харгалзах тоонд хуваагаарай.", "Divide each number in the two lower rows by the number above it in the first row."), [f"Eq(Rational({lin_[1]},{xs[1]}), Rational({lin_[2]},{xs[2]}))", f"Ne(Rational({sq[1]},{xs[1]}), Rational({sq[2]},{xs[2]}))"])


@B.kind("compare", 2, [((2, 3, 5, 8), Q(3), 2, 17), ((2, 4, 6, 10), Q(5, 2), 2, 18), ((1, 3, 6, 7), Q(4), 0, 5)])
def _(xs, k, i, bad):
    ys = [k * x for x in xs]
    good = ys[i]
    shown = [bad if j == i else y for j, y in enumerate(ys)]
    t = tab(XX, YY, xs, shown)
    return P(f"$y$ нь $x$-тэй пропорционал. Гэвч хүснэгтэд нэг $y$ буруу бичигджээ. Түүний зөв утгыг олоорой.{t[0]}", f"$y$ is proportional to $x$, but one value of $y$ in the table is wrong. Find its correct value.{t[1]}",
             f"${good}$", [(f"${bad}$", "one-column", ("Энэ нь хүснэгт дэх буруу утга.", "That is the wrong value in the table.")), (f"${xs[i]}$", "swap-xy"), (f"${rat(k)}$", "one-step-only", ("Энэ нь коэффициент. Одоо $x$-ээр үржүүлнэ.", "That is the constant. Now multiply by $x$.")), (f"${good-1}$", "arith")],
             (f"Бусад баганад $y \\div x = {rat(k)}$. $x = {xs[i]}$ үед $y = {rat(k)} \\cdot {xs[i]} = {good}$ байх ёстой.", f"The other columns give $y \\div x = {rat(k)}$. For $x = {xs[i]}$ it should be $y = {rat(k)} \\cdot {xs[i]} = {good}$."),
             ("Аль баганын харьцаа бусдаас өөр байна вэ?", "Which column has a different ratio?"), [f"Eq({q(shown[(i+1) % 4])}/{xs[(i+1) % 4]}, {q(good)}/{xs[i]})", f"Ne(Rational({bad},{xs[i]}), {q(k)})"])


EQS = [(("y = x + 3", "x+3"), ("y = 3x", "3*x"), ("y = \\frac{x}{3}", "x/3"), ("y = 3 - x", "3-x"), 1, 2),
       (("y = 0.4x", "Rational(2,5)*x"), ("y = x^2", "x**2"), ("y = 5x - 1", "5*x-1"), ("y = x", "x"), 0, 3),
       (("y = \\frac{6}{x}", "6/x"), ("2y = 5x", "5*x/2"), ("y = 2x + 5", "2*x+5"), ("\\frac{y}{x} = 6", "6*x"), 1, 3)]


@B.kind("compare", 2, [(0,), (1,), (2,)])
def _(n):
    es, i, j = EQS[n][:4], EQS[n][4], EQS[n][5]
    s = ", ".join(f"${e[0]}$" for e in es)
    o = lambda a, b: f"${es[a][0]}$, ${es[b][0]}$"
    a, b = [m for m in range(4) if m not in (i, j)]
    return P(f"{s} тэгшитгэлүүдээс пропорционал хамаарлыг илэрхийлдэг хоёрыг нь бичээрэй.", f"Two of the equations {s} describe a proportional relationship. Write those two.",
             o(i, j), [(o(min(i, a), max(i, a)), "line-is-proportional", ("Энд $y = kx$ хэлбэрт орохгүй тэгшитгэл байна.", "One of these cannot be written as $y = kx$.")), (o(min(j, b), max(j, b)), "line-is-proportional", ("Энд $y = kx$ хэлбэрт орохгүй тэгшитгэл байна.", "One of these cannot be written as $y = kx$.")), (o(a, b), "line-is-proportional", ("Аль нь ч $y = kx$ хэлбэрт орохгүй.", "Neither of these can be written as $y = kx$."))],
             (f"${es[i][0]}$ ба ${es[j][0]}$ нь $y = kx$ хэлбэрт орно. Бусад хоёрт $y \\div x$ тогтмол биш.", f"${es[i][0]}$ and ${es[j][0]}$ can be written as $y = kx$. In the other two $y \\div x$ is not constant."),
             ("$x = 1$ ба $x = 2$ үед $y \\div x$-ийг жишээрэй.", "Compare $y \\div x$ at $x = 1$ and $x = 2$."), [f"{'Eq' if m in (i, j) else 'Ne'}(({es[m][1]}).subs(x,1), ({es[m][1]}).subs(x,2)/2)" for m in range(4)])


TRAPS = [("Нэг цамц наранд $2$ цагт хатдаг. Зэрэг өлгөсөн ижил $5$ цамц хэдэн цагт хатах вэ?", "One shirt dries in the sun in $2$ hours. How many hours do $5$ identical shirts take when they are hung out together?", 5, 1, 2, ("цаг", "hours"), ("Цамцнууд зэрэг хатна. Хугацаа нь цамцны тооноос хамаарахгүй.", "The shirts dry at the same time. The time does not depend on the number of shirts.")),
         ("$4$ хүүхэд нэг дууг хамт $3$ минутад дуулдаг. $8$ хүүхэд энэ дууг хамт хэдэн минутад дуулах вэ?", "$4$ children sing a song together in $3$ minutes. How many minutes do $8$ children take to sing it together?", 8, 4, 3, ("мин", "min"), ("Дууны урт дуулах хүний тооноос хамаарахгүй.", "The length of the song does not depend on the number of singers.")),
         ("Нэг өндөг $10$ минутад чанагдана. Нэг тогоонд хамт хийсэн $6$ өндөг хэдэн минутад чанагдах вэ?", "One egg boils in $10$ minutes. How many minutes do $6$ eggs take when they boil together in one pot?", 6, 1, 10, ("мин", "min"), ("Өндөгнүүд зэрэг чанагдана. Хугацаа нь өндөгний тооноос хамаарахгүй.", "The eggs boil at the same time. The time does not depend on the number of eggs."))]


@B.kind("explain", 1, [(0,), (1,), (2,)])
def _(i):
    mn, en, n, a, t, u, why = TRAPS[i]
    return P(mn, en, U(t, *u), [(U(t * Q(n, a), *u), "always-proportional"), (U(Q(t * a, n), *u), "always-proportional"), (U(t + n - a, *u), "added-instead", ("Хугацаа нэмэгдэхгүй.", "The time does not grow."))],
             (f"{why[0]} Хариу ${t}$.", f"{why[1]} The answer is ${t}$."), ("Нэг хэмжигдэхүүн өөрчлөгдөхөд нөгөө нь үнэхээр өөрчлөгдөх үү?", "When one quantity changes, does the other one really change?"), [f"Ne({t}*Rational({n},{a}), {t})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: харьцаа ба пропорц зохиох", "Drill: setting up"),
         ("Зөвхөн асуусан алхмыг хийнэ.", "Do only the step that is asked for."),
         ("Харьцааны хүртвэр, хуваарийг зөв сонгож, пропорц бичих.", "Choose what goes on top and below, and write a proportion."),
         ("Хоёр талын хүртвэрт ижил нэгж, хуваарьт ижил нэгж байна.", "Same unit on top on both sides, same unit below on both sides."))


@C.kind("stripped-drill", 1, [(18, 4), (6, 15), (21, 14)])
def _(y, x):
    k = Q(y, x)
    return P(f"$y$ нь $x$-тэй пропорционал, $y = {y}$ үед $x = {x}$. Пропорционал коэффициент $k$-г хялбарчилсан бутархайгаар бичээрэй.", f"$y$ is proportional to $x$, and $x = {x}$ when $y = {y}$. Write the constant of proportionality $k$ as a fraction in lowest terms.",
             f"${rat(k)}$", [(f"${rat(1/k)}$", "rate-upside-down"), (f"${abs(y-x)}$", "added-instead", ("Хасахын оронд хуваана.", "Divide, do not subtract.")), (f"${x*y}$", "multiplied-not-divided")],
             (f"$k = {F('y', 'x')} = {F(y, x)} = {rat(k)}$.",) * 2, ("$y = kx$ гэдгээс $k$-г олоорой.", "Find $k$ from $y = kx$."), [f"Eq({q(k)}*{x}, {y})"])


@C.kind("stripped-drill", 1, [(("кг төмс", "kg of potatoes"), "кг", "kilograms", 4, 10000, 6, None), (("л сүү", "l of milk"), "литр", "litres", 5, 17500, None, 28000), (("м даавуу", "m of cloth"), "метр", "metres", 3, 36000, 7, None)])
def _(g, u, ue, a, m, b, c):
    s = F(big(m), a)
    r = F("x", b) if b else F(big(c), "x")
    mn = f"${a}$ {g[0]} ${big(m)}$ төгрөг. " + (f"${b}$ {g[0]} $x$ төгрөг." if b else f"$x$ {g[0]} ${big(c)}$ төгрөг.")
    en = f"${a}$ {g[1]} cost ${big(m)}$ tugriks and " + (f"${b}$ {g[1]} cost $x$ tugriks." if b else f"$x$ {g[1]} cost ${big(c)}$ tugriks.")
    v = Q(m * b, a) if b else Q(a * c, m)
    top, low = ("x", b) if b else (big(c), "x")
    return P(f"{mn} Хүртвэрт төгрөг, хуваарьт {u} байхаар пропорц бичээрэй. Бодох хэрэггүй.", f"{en} Write a proportion with tugriks on top and {ue} below. Do not solve it.",
             f"${s} = {r}$", [(f"${s} = {F(low, top)}$", "units-crossed"), (f"${F(a, big(m))} = {r}$", "units-crossed"), (f"${F(big(m), low)} = {F(top, a)}$", "units-crossed", ("Нэг барааны үнэ ба хэмжээг нэг бутархайд бичнэ.", "Keep a price and its own amount in one fraction."))],
             (f"Нэг талд ${big(m)}$ төгрөг ба ${a}$ {u}, нөгөө талд нь үлдсэн хоёр хэмжээ орно: ${s} = {r}$.", f"One side holds ${big(m)}$ tugriks and ${a}$ {ue}, the other side holds the other two: ${s} = {r}$."),
             ("Үнэ бүр өөрийн хэмжээтэй нэг бутархайд орно.", "Each price goes in one fraction with its own amount."), [f"Eq(Rational({m},{a}), {(f'{q(v)}/{b}' if b else f'{c}/{q(v)}')})"])


@C.kind("stripped-drill", 1, [(6, 15), (12, 9), (10, 4)])
def _(a, b):
    v = Q(b, a)
    return P(f"{W(a, 'acc')} ямар тоогоор үржүүлбэл ${b}$ гарах вэ? Хариуг бутархайгаар бичээрэй.", f"What must ${a}$ be multiplied by to get ${b}$? Answer as a fraction.",
             f"${rat(v)}$", [(f"${rat(1/v)}$", "rate-upside-down"), (f"${b-a}$", "added-instead", ("Энэ нь нэмэх тоо. Энд үржүүлэх тоог асуусан.", "That is what you would add. The question is what to multiply by.")), (f"${a*b}$", "multiplied-not-divided")],
             (f"${b} \\div {a} = {F(b, a)} = {rat(v)}$. Шалгавал: ${a} \\cdot {rat(v)} = {b}$.", f"${b} \\div {a} = {F(b, a)} = {rat(v)}$. Check: ${a} \\cdot {rat(v)} = {b}$."),
             (f"${b}$ нь ${a}$-аас их үү, бага уу?".replace(f"${a}$-аас", W(a, "abl")), f"Is ${b}$ larger or smaller than ${a}$?"), [f"Eq({a}*{q(v)}, {b})"])


@C.kind("stripped-drill", 2, [(6, 15, 10, 25), (8, 12, 14, 20), (9, 21, 15, 35)])
def _(a, b, c, d):
    p, r = a * d, b * c
    ok = p == r
    e = f"{p} {'=' if ok else '\\ne'} {r}"
    g, w = (("үнэн", "true"), ("худал", "false")) if ok else (("худал", "false"), ("үнэн", "true"))
    return P(f"${F(a, b)} = {F(c, d)}$ пропорц үнэн үү, худал уу? Хөндлөн үржвэрүүдээр шалгаарай.", f"Is the proportion ${F(a, b)} = {F(c, d)}$ true or false? Check with the cross products.",
             (f"{g[0]}, ${e}$", f"{g[1]}, ${e}$"), [((f"{w[0]}, ${b-a} \\ne {d-c}$", f"{w[1]}, ${b-a} \\ne {d-c}$"), "added-instead", ("Ялгавар биш, хөндлөн үржвэрийг жишнэ.", "Compare cross products, not differences.")) if ok else (w, "arith", (f"Хөндлөн үржвэрүүд нь ${p}$ ба ${r}$, тэнцүү биш.", f"The cross products are ${p}$ and ${r}$, which are not equal.")), ((f"худал, ${a*b} \\ne {c*d}$", f"false, ${a*b} \\ne {c*d}$"), "units-crossed", ("Нэг бутархайн хоёр тоог биш, диагоналиар байгаа тоонуудыг үржүүлнэ.", "Multiply along the diagonals, not inside one fraction.")), ((f"худал, ${a*c} \\ne {b*d}$", f"false, ${a*c} \\ne {b*d}$"), "units-crossed", ("Хүртвэрүүдийг хооронд нь биш, диагоналиар үржүүлнэ.", "Multiply along the diagonals, not top by top."))],
             (f"${a} \\cdot {d} = {p}$, ${b} \\cdot {c} = {r}$. " + ("Тэнцүү тул үнэн." if ok else "Тэнцүү биш тул худал."), f"${a} \\cdot {d} = {p}$ and ${b} \\cdot {c} = {r}$. " + ("They are equal, so it is true." if ok else "They are not equal, so it is false.")),
             ("Диагоналиар байгаа тоонуудыг үржүүлээрэй.", "Multiply along each diagonal."), [f"{'Eq' if ok else 'Ne'}({a}*{d}, {b}*{c})", f"{'Eq' if ok else 'Ne'}(Rational({a},{b}), Rational({c},{d}))"])


@C.kind("recall", 1, [("$s$ зай метрээр, $t$ хугацаа секундээр", "$s = kt$", "distance $s$ is in metres and time $t$ in seconds", ("м/с", "m/s"), ("с/м", "s/m"), ("м", "m"), ("с", "s")),
                      ("$s$ үнэ төгрөгөөр, $t$ жин килограммаар", "$s = kt$", "price $s$ is in tugriks and mass $t$ in kilograms", ("төгрөг/кг", "tugriks/kg"), ("кг/төгрөг", "kg/tugrik"), ("төгрөг", "tugriks"), ("кг", "kg")),
                      ("$s$ усны хэмжээ литрээр, $t$ хугацаа минутаар", "$s = kt$", "amount of water $s$ is in litres and time $t$ in minutes", ("л/мин", "l/min"), ("мин/л", "min/l"), ("л", "l"), ("мин", "min"))])
def _(mn, f, en, good, inv, top, low):
    return P(f"{f} томьёонд {mn} өгөгджээ. $k$ ямар нэгжтэй вэ?", f"In the formula {f} the {en}. What is the unit of $k$?",
             good, [(inv, "rate-upside-down"), (top, "forgot-to-divide"), (low, "forgot-to-divide")],
             (f"$k = {F('s', 't')}$ тул нэгж нь {good[0]}.", f"$k = {F('s', 't')}$, so the unit is {good[1]}."), ("$k$-г $s$ ба $t$-ээр илэрхийлээрэй.", "Write $k$ in terms of $s$ and $t$."), None)


@C.kind("stripped-drill", 2, [("x", 12, 5, 8), (9, "x", 6, 7), (4, 9, "x", 15)])
def _(a, b, c, d):
    # a*d = b*c, the letter's side first
    v = Q(b * c, d) if a == "x" else Q(a * d, c) if b == "x" else Q(a * d, b)
    k, r = (d, b * c) if a == "x" else (c, a * d) if b == "x" else (b, a * d)
    n = [z for z in (a, b, c, d) if z != "x"]
    alt = sorted({n[0] * n[1], n[0] * n[2], n[1] * n[2]} - {r})
    m = [z for z in n if z * r and z != k]
    return P(f"${F(a, b)} = {F(c, d)}$ пропорцыг хөндлөн үржүүлж, бутархайгүй тэгшитгэл болгоорой. Бодох хэрэггүй.", f"Cross-multiply ${F(a, b)} = {F(c, d)}$ and write an equation without fractions. Do not solve it.",
             f"${k}x = {r}$", [(f"${m[0]}x = {n[1]*n[2] if m[0] == n[0] else n[0]*n[2]}$", "units-crossed", ("Диагоналиар байгаа тоонуудыг үржүүлнэ.", "Multiply along the diagonals.")), (f"${m[1]}x = {n[0]*n[1] if m[1] == n[2] else n[0]*n[2]}$", "units-crossed", ("Диагоналиар байгаа тоонуудыг үржүүлнэ.", "Multiply along the diagonals.")), (f"$x + {k} = {sum(n) - k}$", "added-instead"), (f"${k}x = {alt[0]}$", "arith")],
             (f"Диагоналийн үржвэрүүд тэнцүү: ${k}x = {r}$.", f"The products along the diagonals are equal: ${k}x = {r}$."), ("$x$-ийн диагональ дээр аль тоо байна вэ?", "Which number is diagonally opposite $x$?"), [f"Eq({k}*{q(v)}, {r})", f"Eq({a if a != 'x' else q(v)}*{d}, {b if b != 'x' else q(v)}*{c if c != 'x' else q(v)})"])


# ---------------------------------------------------------------- D
D_ = Part("D", 2, ("Пропорц бодох", "Solving proportions"),
          ("Үл мэдэгдэх тоог олоод, буцааж орлуулан шалгана.", "Find the unknown, then put it back to check."),
          ("Үл мэдэгдэх тоо хаана ч байсан пропорц бодох.", "Solve a proportion wherever the unknown stands."),
          ("Хөндлөн үржүүлнэ, эсвэл нэг харьцаанаас нөгөөд шилжих үржигдэхүүнийг олно.", "Cross-multiply, or find the factor from one ratio to the other."))


@D_.kind("direct", 1, [(7, 4, "x", 12), ("x", 15, 4, 6), (6, 9, "x", 21)])
def _(a, b, c, d):
    p, r, s = (b, c, d) if a == "x" else (d, a, b)  # x = p*r/s
    v = Q(p * r, s)
    return P(f"${F(a, b)} = {F(c, d)}$ пропорцоос $x$-ийг олоорой.", f"Solve ${F(a, b)} = {F(c, d)}$ for $x$.",
             f"${rat(v)}$", [(f"${rat(Q(p*s, r))}$", "rate-upside-down"), (f"${p*r}$", "forgot-to-divide"), (f"${rat(abs(p + r - s))}$", "added-instead"), (f"${rat(v + 1)}$", "arith")],
             (f"${s}x = {p} \\cdot {r} = {p*r}$, $x = {p*r} \\div {s} = {rat(v)}$.",) * 2, ("Хөндлөн үржүүлээрэй.", "Cross-multiply."), [f"Eq({q(v)}/{p}, Rational({r},{s}))"])


@D_.kind("direct", 2, [("2.4", "0.8", 5), ("1.5", "0.6", 4), ("4.5", "1.5", 7)])
def _(a, c, d):
    v = Q(a) * d / Q(c)
    return P(f"${F(a, 'x')} = {F(c, d)}$ бол $x$-ийг олоорой.", f"Find $x$ if ${F(a, 'x')} = {F(c, d)}$.",
             f"${D(v)}$", [(f"${D(Q(a)*Q(c)/d)}$", "multiplied-not-divided"), (f"${D(Q(c)*d/Q(a))}$", "rate-upside-down"), (f"${D(Q(a)*d)}$", "forgot-to-divide")],
             (f"${c}x = {a} \\cdot {d} = {D(Q(a)*d)}$, $x = {D(Q(a)*d)} \\div {c} = {D(v)}$.",) * 2, (f"${a}$ нь ${c}$-аас хэд дахин их вэ?".replace(f"${c}$-аас", f"${c}$ гэсэн тооноос"), f"How many times larger than ${c}$ is ${a}$?"), [f"Eq({q(a)}/{q(v)}, {q(c)}/{d})"])


@D_.kind("multi-step", 3, [(2, 6, 10, 4), (-3, 8, 9, 12), (5, 10, 21, 14)])
def _(s, b, c, d):
    n = Q(b * c, d)
    v = n - s
    e = f"x {'+' if s > 0 else '-'} {abs(s)}"
    return P(f"${F(e, b)} = {F(c, d)}$ бол $x$-ийг олоорой.", f"Find $x$ if ${F(e, b)} = {F(c, d)}$.",
             f"${v}$", [(f"${n}$", "one-step-only", ("Энэ нь бүтэн хүртвэрийн утга.", "That is the value of the whole numerator.")), (f"${n+s}$", "arith", ("Сүүлийн алхамд тэмдгийг андуурчээ.", "The last step went the wrong way.")), (f"${b*c}$", "forgot-to-divide")],
             (f"Хүртвэр нь ${b} \\cdot {c} \\div {d} = {n}$. ${e} = {n}$, эндээс $x = {v}$.", f"The numerator is ${b} \\cdot {c} \\div {d} = {n}$. ${e} = {n}$, so $x = {v}$."), ("Эхлээд хүртвэрийг бүхэлд нь нэг тоо гэж үзээд олоорой.", "First treat the whole numerator as one number and find it."), [f"Eq(Rational({v}+({s}), {b}), Rational({c},{d}))"])


@D_.kind("open", 3, [(4, 6, 10), (3, 8, 12), (5, 6, 15)])
def _(a, b, c):
    v = Q(b * c, a)
    return P(f"${a}$, ${b}$, ${c}$, $x$ гэсэн дөрвөн тоог зохих дарааллаар байрлуулж үнэн пропорц зохионо. $x$-ийн авч болох хамгийн их утгыг олоорой.", f"The four numbers ${a}$, ${b}$, ${c}$ and $x$ can be arranged, in some order, to make a true proportion. What is the largest possible value of $x$?",
             f"${rat(v)}$", [(f"${rat(Q(a*c, b))}$", "one-step-only", ("Энэ тоо тохирно, гэхдээ түүнээс их нь бий.", "This number works, but there is a larger one.")), (f"${rat(Q(a*b, c))}$", "one-step-only", ("Энэ тоо тохирно, гэхдээ түүнээс их нь бий.", "This number works, but there is a larger one.")), (f"${b*c}$", "forgot-to-divide"), (f"${b+c-a}$", "added-instead")],
             (f"Хамгийн их хоёр тоог үржүүлж, хамгийн багад нь хуваана: ${b} \\cdot {c} \\div {a} = {rat(v)}$. Жишээ нь ${F(a, b)} = {F(c, rat(v))}$.", f"Multiply the two largest and divide by the smallest: ${b} \\cdot {c} \\div {a} = {rat(v)}$. For example ${F(a, b)} = {F(c, rat(v))}$."),
             ("$x$ аль тоотой диагональ дээр байвал хамгийн их болох вэ?", "Which number should be diagonally opposite $x$ to make it largest?"), [f"Eq(Max({b}*{c}/{q(a)}, {a}*{c}/{q(b)}, {a}*{b}/{q(c)}), {q(v)})"])


@D_.kind("figure", 2, [(Q(2, 3), 4, Q(3, 2)), (Q(3, 4), 6, Q(5, 2)), (Q(5, 6), 10, Q(1, 4))])
def _(x, y, z):
    k = y / x
    v = k * z
    t = tab(("Гурил (аяга)", "Flour (cups)"), ("Боов (ширхэг)", "Cookies"), (x, z), (y, "x"))
    return P(f"Боовны жорыг хүснэгтэд өгөв. Боовны тоо гурилын хэмжээтэй пропорционал. $x$-ийг олоорой.{t[0]}", f"The table shows a cookie recipe. The number of cookies is proportional to the flour. Find $x$.{t[1]}",
             f"${v}$", [(f"${rat(k)}$", "one-step-only", ("Энэ нь нэг аяга гурилд ногдох боов.", "That is the number for one cup.")), (f"${rat(y*z)}$", "forgot-to-divide"), (f"${rat(y*x*z)}$", "multiplied-not-divided"), (f"${rat(y*x/z)}$", "rate-upside-down")],
             (f"Нэг аяганд ${y} \\div {rat(x)} = {rat(k)}$ боов ногдоно. $x = {rat(k)} \\cdot {rat(z)} = {v}$.", f"One cup makes ${y} \\div {rat(x)} = {rat(k)}$ cookies. $x = {rat(k)} \\cdot {rat(z)} = {v}$."),
             ("Эхлээд нэг аяга гурилаар хэдэн боов хийхийг олоорой.", "First find the number of cookies from one cup."), [f"Eq({y}/{q(x)}*{q(z)}, {v})"])


@D_.kind("multi-step", 2, [(3, 5, "s", 40, 0), (5, 9, "d", 12, 1), (4, 7, "s", 66, 1)])
def _(a, b, mode, n, big_):
    u = Q(n, a + b if mode == "s" else b - a)
    v, o = (b * u, a * u) if big_ else (a * u, b * u)
    what = (("нийлбэр", "sum") if mode == "s" else ("ялгавар", "difference"))
    which = ("Их", "larger") if big_ else ("Бага", "smaller")
    parts = f"{a} + {b} = {a+b}" if mode == "s" else f"{b} - {a} = {b-a}"
    return P(f"Хоёр тооны харьцаа ${a} : {b}$, {what[0]} нь ${n}$. {which[0]} тоог нь олоорой.", f"Two numbers are in the ratio ${a} : {b}$ and their {what[1]} is ${n}$. Find the {which[1]} number.",
             f"${v}$", [(f"${o}$", "wrong-side", ("Энэ нь нөгөө тоо.", "That is the other number.")), (f"${rat(u)}$", "one-step-only", ("Энэ нь нэг хэсгийн хэмжээ.", "That is the size of one part.")), (f"${rat(Q(n*(a if not big_ else b), b if not big_ else a))}$", "wrong-side", (f"{'Нийлбэрийг' if mode == 's' else 'Ялгаврыг'} нөгөө тоо гэж авчээ.", f"The {what[1]} was used as if it were the other number."))],
             (f"Нэг хэсэг нь: ${parts}$, ${n} \\div {a+b if mode == 's' else b-a} = {u}$. Хариу: ${b if big_ else a} \\cdot {u} = {v}$.", f"One part: ${parts}$, ${n} \\div {a+b if mode == 's' else b-a} = {u}$. Answer: ${b if big_ else a} \\cdot {u} = {v}$."),
             (f"{what[0].capitalize()} нь хэдэн тэнцүү хэсгээс бүрдэх вэ?", f"How many equal parts make up the {what[1]}?"), [f"Eq(Rational({v},{o}), Rational({b if big_ else a},{a if big_ else b}))", f"Eq({f'{v}+{o}' if mode == 's' else f'Abs({v}-{o})'}, {n})"])


def shadow(h, s, S):
    """Two right triangles drawn to scale: a stick and a lamp post with their shadows."""
    H = Q(h) * Q(S) / Q(s)
    a, b, g = float(Q(s)), float(Q(S)), 1.6
    pts = [("a", b + g, 0), ("b", b + g + a, 0), ("c", b + g + a, float(Q(h))), ("d", 0, 0), ("e", b, 0), ("f", b, float(H))]
    out = []
    for m in ("м", "m"):
        obj = [("a", "b", f"{s} {m}"), ("b", "c", f"{h} {m}"), ("a", "c", None), ("d", "e", f"{S} {m}"), ("e", "f", "x"), ("d", "f", None)]
        out.append({"mode": "geo", "geo": {"points": [{"id": i, "x": x, "y": y} for i, x, y in pts], "hidePoints": [p[0] for p in pts], "height": 170,
                                           "objects": [{"kind": "segment", "from": u, "to": v, **({"label": l} if l else {"dashed": True})} for u, v, l in obj]}})
    return tuple(out)


@D_.kind("modelling", 3, [("1.5", "2", "6"), ("1.2", "2", "5"), ("1.6", "2.4", "6")])
def _(h, s, S):
    v = Q(h) * Q(S) / Q(s)
    return P(f"Нэг агшинд ${h}$ м өндөр хүүхдийн сүүдэр ${s}$ м, гэрэлтүүлгийн шонгийн сүүдэр ${S}$ м урт байв. Шонгийн өндөр $x$-ийг олоорой.", f"At the same moment a child ${h}$ m tall has a shadow ${s}$ m long and a lamp post has a shadow ${S}$ m long. Find the height $x$ of the post.",
             U(v, "м", "m"), [(U(Q(s) * Q(S) / Q(h), "м", "m"), "rate-upside-down"), (U(Q(h) + Q(S) - Q(s), "м", "m"), "added-instead"), (U(Q(h) * Q(S), "м", "m"), "forgot-to-divide")],
             (f"Өндөр нь сүүдрийн урттай пропорционал: ${F('x', S)} = {F(h, s)}$, $x = {S} \\cdot {h} \\div {s} = {D(v)}$.", f"Height is proportional to the length of the shadow: ${F('x', S)} = {F(h, s)}$, so $x = {S} \\cdot {h} \\div {s} = {D(v)}$."),
             ("Нэг агшинд өндөр ба сүүдрийн харьцаа ижил байна.", "At one moment the ratio of height to shadow is the same for both."), [f"Eq({q(v)}/{q(S)}, {q(h)}/{q(s)})"], fig=shadow(h, s, S))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Пропорционал хамаарлын график", "Graphs of proportional relationships"),
         ("График нь координатын эхийг дайрсан шулуун. $x = 1$ үеийн $y$ нь $k$-тай тэнцүү.", "The graph is a straight line through the origin. The value of $y$ at $x = 1$ is $k$."),
         ("Графикаас коэффициентийг уншиж, цэгийн утгыг тайлбарлах.", "Read the constant from a graph and say what a point means."),
         ("Торны огтлолцол дээр яг таарсан цэг сонгоод $y$-ийг $x$-д хуваана.", "Choose a point on a grid corner and divide $y$ by $x$."))


@E.kind("figure", 1, [(Q(3, 2),), (Q(2, 3),), (Q(5, 2),)])
def _(k):
    x, y = k.q, k.p
    return P("Графикт пропорционал хамаарлыг дүрсэлжээ. Коэффициент $k$-г олоорой.", "The graph shows a proportional relationship. Find the constant $k$.", f"${rat(k)}$",
             [(f"${rat(1/k)}$", "rate-upside-down"), (f"${y}$", "forgot-to-divide"), (f"${x}$", "swap-xy"), (f"${rat(k+1)}$", "misread")],
             (f"Шулуун ${pt(x, y)}$ цэгийг дайрна: $k = {F(y, x)}$.", f"The line passes through ${pt(x, y)}$: $k = {F(y, x)}$."), ("Шулуун торны аль огтлолцлыг яг дайрч байна вэ?", "Which grid corner does the line pass through exactly?"), [f"Eq({q(k)}*{2*x}, {2*y})"],
             fig=plane(x=(0, 8), y=(0, 8), lines=[(k, 0)]))


PTS = [((3, 12), (0, 6), (0, 24), 1, 4, ("Хугацаа (цаг)", "Time (hours)"), ("Зай (км)", "Distance (km)"), lambda a, b: (f"${a}$ цагт ${b}$ км явсан", f"${b}$ km covered in ${a}$ hours")),
       ((4, 18), (0, 6), (0, 27), 1, 3, ("Жин (кг)", "Mass (kg)"), ("Үнэ (мянган төгрөг)", "Price (thousand tugriks)"), lambda a, b: (f"${a}$ кг нь ${b}$ мянган төгрөг", f"${a}$ kg cost ${b}$ thousand tugriks")),
       ((6, 15), (0, 10), (0, 25), 1, 5, ("Хугацаа (мин)", "Time (min)"), ("Ус (л)", "Water (l)"), lambda a, b: (f"${a}$ минутад ${b}$ л ус орсон", f"${b}$ l of water in ${a}$ minutes"))]


@E.kind("figure", 1, [(0,), (1,), (2,)])
def _(i):
    (a, b), x, y, xs, ys, xl, yl, say = PTS[i]
    k = Q(b, a)
    return P("Графикийн $A$ цэг юуг илэрхийлж байна вэ? Тоо, нэгжтэй нь бичээрэй.", "What does the point $A$ on the graph mean? Answer with numbers and units.", say(a, b),
             [(say(b, a), "swap-xy"), (say(1, b), "misread", ("Хэвтээ тэнхлэгийн утгыг буруу уншжээ.", "The horizontal value was misread.")), (say(a, D(k)), "misread", ("Энэ нь $x = 1$ үеийн утга.", "That is the value at $x = 1$."))],
             (f"$A$ цэгийн координат ${pt(a, b)}$. " + f"{say(a, b)[0]}.", f"The coordinates of $A$ are ${pt(a, b)}$: {say(a, b)[1]}."), ("Эхлээд хэвтээ, дараа нь босоо тэнхлэгийн утгыг уншаарай.", "Read the horizontal value first, then the vertical one."), [f"Eq({q(k)}*{a}, {b})"],
             fig=tuple(plane(x=x, y=y, data=True, xStep=xs, yStep=ys, xLabel=xl[j], yLabel=yl[j], lines=[(k, 0)], points=[(a, b, "A")]) for j in (0, 1)))


TK = (("Хугацаа (цаг)", "Time (hours)"), ("Зай (км)", "Distance (km)"))


def trip(lines, x=(0, 6), y=(0, 30), ys=5):
    return tuple(plane(x=x, y=y, data=True, xStep=1, yStep=ys, xLabel=TK[0][j], yLabel=TK[1][j], lines=lines) for j in (0, 1))


@E.kind("compare", 2, [(5, 3), (4, 6), (5, 2)])
def _(a, b):
    g, l = ("a", "b") if a > b else ("b", "a")
    d = abs(a - b)
    o = lambda n, v: (f"${n}$, ${v}$ км/ц-ээр", f"${n}$, by ${v}$ km/h")
    return P("$a$ ба $b$ шулуун хоёр явган аялагчийн явсан зайг харуулна. Аль нь хэдэн км/ц-ээр хурдан бэ?", "Lines $a$ and $b$ show the distances covered by two hikers. Which one is faster, and by how many km/h?", o(g, d),
             [(o(l, d), "wrong-choice"), (o(g, 5 * d), "forgot-to-divide", ("Энэ нь $5$ цагийн дараах зайн ялгавар.", "That is the gap after $5$ hours.")), (o(g, max(a, b)), "one-step-only", ("Энэ нь нэгийнх нь хурд.", "That is the speed of one of them."))],
             (f"$5$ цагийн дараа $a$ нь ${5*a}$ км, $b$ нь ${5*b}$ км явсан: ${5*a} \\div 5 = {a}$, ${5*b} \\div 5 = {b}$. Ялгавар нь ${d}$ км/ц.", f"After $5$ hours $a$ has covered ${5*a}$ km and $b$ has covered ${5*b}$ km: ${5*a} \\div 5 = {a}$, ${5*b} \\div 5 = {b}$. The difference is ${d}$ km/h."),
             ("$5$ цагийн дээрх хоёр цэгийг уншаарай.", "Read both lines above $5$ hours."), [f"Eq(Abs(Rational({5*a},5) - Rational({5*b},5)), {d})"], fig=trip([(a, 0, "a"), (b, 0, "b")]))


@E.kind("figure", 2, [("shift",), ("curve",), ("yes",)])
def _(m):
    q_ = ("График пропорционал хамаарлыг илэрхийлж байна уу? Шалтгааныг бичээрэй.", "Does the graph show a proportional relationship? Give a reason.")
    n0, n1 = ("Үгүй, координатын эхийг дайрахгүй", "no, it misses the origin"), ("Үгүй, шулуун биш", "no, it is not a straight line")
    y0 = ("Тийм, координатын эхийг дайрсан шулуун", "yes, a straight line through the origin")
    y1, y2 = ("Тийм, шулуун байна", "yes, it is straight"), ("Тийм, $x$ өсөхөд $y$ өсөж байна", "yes, $y$ grows when $x$ grows")
    y3 = ("Тийм, координатын эхээс эхэлж байна", "yes, it starts at the origin")
    if m == "shift":
        fig, good, w = plane(x=(0, 8), y=(0, 8), lines=[(1, 2)]), n0, [(y1, "line-is-proportional"), (y2, "both-grow"), (n1, "wrong-reason", ("Энэ график шулуун.", "This graph is straight."))]
        why, ck = ("Шулуун боловч $y$ тэнхлэгийг $(0,\\ 2)$ цэгт огтолно. $x = 0$ үед $y = 0$ байх ёстой.", "It is straight but meets the $y$-axis at $(0,\\ 2)$. For a proportional graph $x = 0$ gives $y = 0$."), ["Ne(1*0 + 2, 0)", "Ne(Rational(3,1), Rational(4,2))"]
    elif m == "curve":
        ps = [(x / 2, (x / 2) ** 2 / 2) for x in range(0, 9)]
        fig, good, w = plane(x=(0, 8), y=(0, 8), paths=[ps]), n1, [(y3, "line-is-proportional", ("Координатын эхээс эхлэх нь хангалтгүй. График шулуун байх ёстой.", "Starting at the origin is not enough. The graph must be straight.")), (y2, "both-grow"), (n0, "wrong-reason", ("Энэ график координатын эхийг дайрч байна.", "This graph does pass through the origin."))]
        why, ck = ("$(2,\\ 2)$ цэгт $y \\div x = 1$, харин $(4,\\ 8)$ цэгт $y \\div x = 2$. Харьцаа тогтмол биш.", "At $(2,\\ 2)$, $y \\div x = 1$, but at $(4,\\ 8)$, $y \\div x = 2$. The ratio is not constant."), ["Ne(Rational(2,2), Rational(8,4))"]
    else:
        fig, good, w = plane(x=(0, 8), y=(0, 8), lines=[(Q(3, 4), 0)]), y0, [(n0, "misread"), (n1, "misread"), (("Үгүй, $k$ нь $1$-ээс бага байна", "no, $k$ is less than $1$"), "wrong-reason", ("$k$ бутархай байж болно.", "$k$ may be a fraction."))]
        why, ck = ("Шулуун $(0,\\ 0)$ ба $(4,\\ 3)$ цэгийг дайрна. $k = \\frac{3}{4}$.", "It is a straight line through $(0,\\ 0)$ and $(4,\\ 3)$. $k = \\frac{3}{4}$."), ["Eq(Rational(3,4), Rational(6,8))"]
    return P(*q_, good, w, why, ("Хоёр шалгуур бий: шулуун байх, координатын эхийг дайрах.", "There are two tests: straight, and through the origin."), ck, fig=fig)


@E.kind("reverse", 2, [(6, 9, 15), (8, 6, 9), (10, 4, 14)])
def _(x, y, z):
    k = Q(y, x)
    v = z / k
    return P(f"Координатын эхийг дайрсан шулуун дээр ${pt(x, y)}$ ба $(a,\\ {z})$ цэг оршино. $a$-г олоорой.", f"A line through the origin passes through ${pt(x, y)}$ and $(a,\\ {z})$. Find $a$.",
             f"${rat(v)}$", [(f"${rat(k*z)}$", "rate-upside-down", (f"${z}$ нь $x$ биш, $y$-ийн утга.", f"${z}$ is a value of $y$, not of $x$.")), (f"${x+z-y}$", "added-instead"), (f"${rat(k)}$", "one-step-only", ("Энэ нь коэффициент.", "That is the constant."))],
             (f"$k = {F(y, x)} = {rat(k)}$. ${z} = {rat(k)}a$, $a = {rat(v)}$.",) * 2, ("Хоёр цэгийн $y \\div x$ ижил байна.", "Both points have the same $y \\div x$."), [f"Eq({z}/{q(v)}, Rational({y},{x}))"])


@E.kind("multi-step", 2, [(Q(5), 12), (Q(5, 2), 14), (Q(15, 2), 10)])
def _(k, n):
    v = k * n * 1000
    x = 1 if k.q == 1 else 2
    y = k * x
    f = tuple(plane(x=(0, 6), y=(0, 30), data=True, xStep=1, yStep=5, xLabel=a, yLabel=b, lines=[(k, 0)]) for a, b in (("Жин (кг)", "Үнэ (мянган төгрөг)"), ("Mass (kg)", "Price (thousand tugriks)")))
    return P(f"Графикт жимсний үнэ жингээсээ хэрхэн хамаарахыг харуулав. ${n}$ кг жимс хэдэн төгрөг болох вэ?", f"The graph shows how the price of fruit depends on its mass. What do ${n}$ kg cost in tugriks?", T(v),
             [(T(k * n), "misread", ("Босоо тэнхлэг мянган төгрөгөөр байна.", "The vertical axis is in thousands.")), (T(30 * 1000), "misread", ("Энэ нь графикийн хамгийн дээд утга.", "That is the top of the graph.")), (T((y * n) * 1000 if x > 1 else (k + n) * 1000), "forgot-to-divide" if x > 1 else "added-instead"), (T(v / 2), "arith")],
             (f"Графикаас ${x}$ кг нь ${big(y*1000)}$ төгрөг. ${big(y*1000)}{'' if x == 1 else f' \\div {x}'} \\cdot {n} = {big(v)}$ төгрөг.", f"From the graph, ${x}$ kg {'costs' if x == 1 else 'cost'} ${big(y*1000)}$ tugriks. ${big(y*1000)}{'' if x == 1 else f' \\div {x}'} \\cdot {n} = {big(v)}$ tugriks."),
             ("Яг уншигдах цэгээс $1$ кг-ийн үнийг олоорой.", "From a point you can read exactly, find the price of $1$ kg."), [f"Eq({q(y*1000)}/{x}*{n}, {v})"], fig=f)


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
          ("Хувьсагчаа тодорхойлж, $y = kx$ тэгшитгэл буюу пропорц ашиглана.", "Say what the variables are, then use $y = kx$ or a proportion."),
          ("Бодит байдлыг пропорционал хамаарлаар дүрсэлж, хоёр чиглэлд бодох.", "Model a situation with a proportional relationship and solve it in both directions."),
          ("Эхлээд нэгжид ногдох хэмжээг олно.", "Find the amount for one unit first."))


@G_.kind("modelling", 1, [("Шүршүүр $4$ минутад $30$ л ус зарцуулна. $x$ минутад $y$ л ус зарцуулах", "A shower uses $30$ l of water in $4$ minutes. It uses $y$ l in $x$ minutes", 4, 30), ("Мэлхий $5$ минутад $12$ м явна. $x$ минутад $y$ м явах", "A tortoise walks $12$ m in $5$ minutes. It walks $y$ m in $x$ minutes", 5, 12), ("$8$ ижил ном нийт $20$ кг жинтэй. $x$ ном $y$ кг жинтэй байх", "$8$ identical books weigh $20$ kg in total. $x$ of them weigh $y$ kg", 8, 20)])
def _(mn, en, a, b):
    k = Q(b, a)
    return P(f"{mn} хамаарлыг $y = kx$ хэлбэрээр бичээрэй.", f"{en}. Write the relationship in the form $y = kx$.",
             f"$y = {D(k)}x$", [(f"$y = {rat(1/k)}x$", "rate-upside-down"), (f"$y = {b}x$", "forgot-to-divide"), (f"$y = x + {b-a}$", "added-instead")],
             (f"$k = {b} \\div {a} = {D(k)}$, иймд $y = {D(k)}x$.", f"$k = {b} \\div {a} = {D(k)}$, so $y = {D(k)}x$."), (f"$x = 1$ үед $y$ хэд вэ?", "What is $y$ when $x = 1$?"), [f"Eq({q(k)}*{a}, {b})"])


@G_.kind("modelling", 2, [("юань", "yuan", "yuan", 480), ("ам.доллар", "US dollar", "US dollars", 3500), ("рубль", "rouble", "roubles", 40)])
def _(u, u1, ue, k):
    return P(f"$1$ {u} ${k}$ төгрөгтэй тэнцүү. $x$ төгрөгийг солиход $y$ {u} авна. $y$-ийг $x$-ээр илэрхийлсэн тэгшитгэл бичээрэй.", f"$1$ {u1} is worth ${k}$ tugriks. You change $x$ tugriks and get $y$ {ue}. Write an equation for $y$ in terms of $x$.",
             f"$y = {F('x', k)}$", [(f"$y = {k}x$", "rate-upside-down", ("Ингэвэл төгрөгөөс олон валют гарна. Аль нэгж нь үнэтэй вэ?", "That gives more foreign money than tugriks. Which unit is worth more?")), (f"$y = x - {k}$", "added-instead", ("Хасахын оронд хуваана.", "Divide, do not subtract.")), (f"$y = {F(k, 'x')}$", "swap-xy", ("Хуваагдагч ба хуваагчийн байрыг сольжээ.", "The number divided and the divisor are swapped."))],
             (f"Төгрөгийн тоог {W(k, 'dat')} хуваана: $y = {F('x', k)}$. Жишээ нь ${big(k*10)}$ төгрөг $10$ {u} болно.", f"Divide the number of tugriks by ${k}$: $y = {F('x', k)}$. For example ${big(k*10)}$ tugriks give $10$ {ue}."),
             (f"${big(k*2)}$ төгрөгөөр хэдэн {u} авах вэ?", f"How many {ue} would ${big(k*2)}$ tugriks buy?"), [f"Eq(Rational({k*10},{k}), 10)"])


@G_.kind("multi-step", 3, [(4, 600, 800, 2100, 2000), (5, 500, 750, 1200, 2250), (6, 900, 1200, 3000, 2600)])
def _(n, f, m, F_, M):
    a, b = Q(F_ * n, f), Q(M * n, m)
    v, o = min(a, b), max(a, b)
    lim = ("мах", "meat") if b < a else ("гурил", "flour")
    U_ = lambda z: U(z, "хүн", "people") if Q(z).q == 1 else None
    return P(f"${n}$ хүний буузанд ${f}$ г гурил, ${m}$ г мах орно. ${F_}$ г гурил, ${M}$ г мах байвал хамгийн ихдээ хэдэн хүний бууз хийж болох вэ?", f"Buuz for ${n}$ people take ${f}$ g of flour and ${m}$ g of meat. With ${F_}$ g of flour and ${M}$ g of meat, what is the largest number of people you can make buuz for?",
             U_(v), [(U_(o), "wrong-choice", (f"Энэ тооны хүнд {lim[0]} хүрэхгүй.", f"There is not enough {lim[1]} for that many.")), (U_(a + b), "added-instead", ("Хоёр тоог нэмэхгүй. Аль орц нь түрүүлж дуусахыг харна.", "The two numbers are not added. See which ingredient runs out first.")), (U_(v + n), "arith"), (U_(v - 1), "arith")],
             (f"Гурил: ${F_} \\div {f} \\cdot {n} = {a}$ хүн. Мах: ${M} \\div {m} \\cdot {n} = {b}$ хүн. Хоёул хүрэлцэх ёстой тул ${v}$.", f"Flour: ${F_} \\div {f} \\cdot {n} = {a}$ people. Meat: ${M} \\div {m} \\cdot {n} = {b}$ people. Both must be enough, so ${v}$."),
             ("Орц тус бүр хэдэн хүнд хүрэхийг олоорой.", "Find how many people each ingredient is enough for."), [f"Eq(Min(Rational({F_*n},{f}), Rational({M*n},{m})), {v})"])


@G_.kind("multi-step", 2, [(10, 220, 2500), (8, 350, 2600), (12, 250, 2400)])
def _(c, d, p):
    l = Q(c * d, 100)
    v = l * p
    return P(f"Машин $100$ км-т ${c}$ л бензин зарцуулна. $1$ л бензин ${p}$ төгрөг бол ${d}$ км явахад хэдэн төгрөгийн бензин орох вэ?", f"A car uses ${c}$ l of petrol for $100$ km. Petrol costs ${p}$ tugriks for $1$ l. How much does the petrol for ${d}$ km cost?",
             T(v), [(T(c * p), "one-step-only", ("Энэ нь $100$ км-ийн зардал.", "That is the cost for $100$ km.")), (T(d * p), "forgot-to-divide", ("Километр бүрд нэг литр ордоггүй.", "The car does not use a litre for every kilometre.")), (T(v + c * p), "arith"), (T(Q(d, c) * p), "rate-upside-down")],
             (f"${d}$ км-т ${c} \\cdot {F(d, 100)} = {D(l)}$ л орно. ${D(l)} \\cdot {p} = {big(v)}$ төгрөг.", f"${d}$ km take ${c} \\cdot {F(d, 100)} = {D(l)}$ l. ${D(l)} \\cdot {p} = {big(v)}$ tugriks."),
             ("Эхлээд хэдэн литр орохыг олоорой.", "First find the number of litres."), [f"Eq(Rational({c},100)*{d}*{p}, {v})"])


@G_.kind("multi-step", 2, [(4, 10, 6), (6, 9, 8), (5, 2, 20)])
def _(a, b, x):
    k = Q(b, a)
    v = k * x
    return P(f"$y$ нь $x$-тэй пропорционал. $x$-ийн утга {W(a, 'ins')} нэмэгдэхэд $y$-ийн утга {W(b, 'ins')} нэмэгдэнэ. $x = {x}$ үед $y$ хэд вэ?", f"$y$ is proportional to $x$. When $x$ goes up by ${a}$, $y$ goes up by ${b}$. What is $y$ when $x = {x}$?",
             f"${v}$", [(f"${x+b-a}$", "added-instead", ("Ялгаврыг тогтмол гэж үзжээ. Харьцаа нь тогтмол.", "The difference was kept constant. It is the ratio that stays constant.")), (f"${b*x}$", "forgot-to-divide"), (f"${rat(x/k)}$", "rate-upside-down"), (f"${x+b}$", "added-instead")],
             (f"$x$ нэгээр нэмэгдэхэд $y$ нь ${b} \\div {a} = {rat(k)}$ нэгжээр өснө: $k = {rat(k)}$. $y = {rat(k)} \\cdot {x} = {v}$.", f"When $x$ goes up by one, $y$ goes up by ${b} \\div {a} = {rat(k)}$: $k = {rat(k)}$. $y = {rat(k)} \\cdot {x} = {v}$."),
             ("$x$ нэгээр нэмэгдэхэд $y$ хэдээр нэмэгдэх вэ?", "How much does $y$ grow when $x$ grows by one?"), [f"Eq({q(k)}*{a}, {b})", f"Eq({q(k)}*{x}, {v})"])


@G_.kind("reverse", 2, [((5, 10, 20), Q(12, 5), 84), ((4, 6, 10), Q(5, 2), 60), ((3, 9, 12), Q(4, 3), 40)])
def _(xs, k, y):
    ys = [k * x for x in xs]
    v = y / k
    t = tab(("Минут", "Minutes"), ("Хуудас", "Pages"), xs, ys)
    return P(f"Хэвлэгч тогтмол хурдтай ажиллана. ${y}$ хуудсыг хэдэн минутад хэвлэх вэ?{t[0]}", f"A printer works at a steady speed. How many minutes does it take to print ${y}$ pages?{t[1]}",
             U(v, "мин", "min"), [(U(k * y, "мин", "min"), "multiplied-not-divided"), (U(xs[2] + y - ys[2], "мин", "min"), "added-instead"), (U(y, "мин", "min"), "forgot-to-divide"), (U(v + xs[0], "мин", "min"), "arith")],
             (f"$1$ минутад ${ys[0]} \\div {xs[0]} = {D(k)}$ хуудас. ${y} \\div {D(k)} = {v}$ минут.", f"In $1$ minute: ${ys[0]} \\div {xs[0]} = {D(k)}$ pages. ${y} \\div {D(k)} = {v}$ minutes."),
             ("Хуудасны тоо хэд дахин ихэссэн бэ? Минут нь мөн төдий дахин ихэснэ.", "By what factor do the pages grow? The minutes grow by the same factor."), [f"Eq(Rational({ys[1]},{xs[1]})*{v}, {y})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдааг нэг өгүүлбэрээр нэрлээд зөв хариуг бичнэ.", "Name the mistake in one sentence, then give the right answer."),
         ("Харьцаа, пропорц, графикийн түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with ratios, proportions and graphs."),
         ("Нэгж бүрийг дагаж, хариу бодитой эсэхийг шалгана.", "Follow the units, and ask whether the answer makes sense."))


def noerr(x):
    return ((f"алдаагүй, {x[0]}", f"no mistake, {x[1]}"), "wrong-reason", ("Хариуг анхны өгөгдөлд буцааж шалгаарай.", "Check the answer against what was given."))


@G.kind("find-the-mistake", 1, [(12, 8), (10, 4), (9, 15)])
def _(x, y):
    k = Q(y, x)
    return P(f"$y$ нь $x$-тэй пропорционал, $x = {x}$ үед $y = {y}$. Билгүүн $k = {F(x, y)} = {rat(1/k)}$ гэж олжээ. Алдааг нь засаарай.", f"$y$ is proportional to $x$, and $y = {y}$ when $x = {x}$. Bilguun found $k = {F(x, y)} = {rat(1/k)}$. Correct the mistake.",
             (f"урвуу хуваасан, $k = {rat(k)}$", f"divided the wrong way round, $k = {rat(k)}$"), [noerr((f"$k = {rat(1/k)}$",) * 2), ((f"үржүүлэх байсан, $k = {x*y}$", f"should have multiplied, $k = {x*y}$"), "multiplied-not-divided"), ((f"хасах байсан, $k = {y-x}$", f"should have subtracted, $k = {y-x}$"), "added-instead", ("Коэффициентийг хуваах үйлдлээр олно.", "The constant comes from division."))],
             (f"$y = kx$ тул $k = {F('y', 'x')} = {F(y, x)} = {rat(k)}$.", f"Since $y = kx$, $k = {F('y', 'x')} = {F(y, x)} = {rat(k)}$."), ("Олсон $k$-г $x$-ээр үржүүлж шалгаарай.", "Multiply that $k$ by $x$ and see."), [f"Eq({q(k)}*{x}, {y})", f"Ne({q(1/k)}*{x}, {y})"])


@G.kind("find-the-mistake", 2, [(3, 72000, 7, ("цамц", "shirts", "цамцны")), (4, 26000, 10, ("дэвтэр", "notebooks", "дэвтрийн")), (5, 45000, 8, ("ном", "books", "номын"))])
def _(a, m, b, g):
    v = Q(m * b, a)
    sw = big(Q(m*a, b)) if Q(m*a, b).q == 1 else F(big(m*a), b)
    return P(f"${a}$ {g[0]} ${big(m)}$ төгрөг. ${b}$ {g[0]} хэдэн төгрөг болохыг олохын тулд Номин ${F(a, big(m))} = {F('x', b)}$ гэж бичжээ. Алдааг нь засаж, үнийг олоорой.", f"${a}$ {g[1]} cost ${big(m)}$ tugriks. To find the price of ${b}$ {g[1]}, Nomin wrote ${F(a, big(m))} = {F('x', b)}$. Correct the mistake and find the price.",
             (f"нэгжүүдийн байр зөрсөн, ${big(v)}$ төгрөг", f"the units do not match, ${big(v)}$ tugriks"), [((f"${a}$ ба ${b}$ байраа солих ёстой, ${sw}$ төгрөг", f"${a}$ and ${b}$ should be swapped, ${sw}$ tugriks"), "units-crossed", (f"Тоо ширхэг ба түүний үнийг нэг бутархайд бичнэ. ${big(m)}$ төгрөг бол ${a}$ {g[2]} үнэ.", f"A number of items and its own price go in one fraction. ${big(m)}$ tugriks is the price of ${a}$ {g[1]}.")), ((f"үржүүлэхээ мартсан, ${big(m*b)}$ төгрөг", f"forgot to multiply, ${big(m*b)}$ tugriks"), "forgot-to-divide"), ((f"нэмэх ёстой байсан, ${big(m + (b-a)*1000)}$ төгрөг", f"should have added, ${big(m + (b-a)*1000)}$ tugriks"), "added-instead", ("Пропорционал хамааралд үржүүлж шилжинэ.", "In a proportional relationship you multiply."))],
             (f"Зүүн талд хуваарьт төгрөг, баруун талд хүртвэрт төгрөг байна. Зөв нь ${F(a, big(m))} = {F(b, 'x')}$, $x = {big(m)} \\cdot {b} \\div {a} = {big(v)}$.", f"On the left tugriks are below, on the right they are on top. It should be ${F(a, big(m))} = {F(b, 'x')}$, so $x = {big(m)} \\cdot {b} \\div {a} = {big(v)}$."),
             ("Төгрөг хоёр талд ижил байранд байна уу?", "Are the tugriks in the same place on both sides?"), [f"Eq(Rational({a},{m}), {b}/{q(v)})"])


@G.kind("find-the-mistake", 1, [(3, 5, 6), (4, 6, 10), (2, 7, 6)])
def _(a, b, c):
    w, v = b + c - a, Q(b * c, a)
    return P(f"${a}$ л усанд ${b}$ халбага давс хийдэг. Сүхээ «ус ${c-a}$ литрээр нэмэгдсэн тул ${c}$ л усанд ${w}$ халбага давс хийнэ» гэв. Уусмалын амт ижил байхын тулд хэдэн халбага давс хийх вэ? Алдааг нь нэрлээрэй.", f"A recipe uses ${b}$ spoons of salt for ${a}$ l of water. Sukhee says: “There are ${c-a}$ more litres, so ${c}$ l need ${w}$ spoons.” How many spoons keep the same taste? Name the mistake.",
             (f"үржүүлэхийн оронд нэмсэн, ${v}$ халбага", f"added instead of multiplying, ${v}$ spoons"), [noerr((f"${w}$ халбага", f"${w}$ spoons")), ((f"буруу хассан, ${b}$ халбага", f"subtracted wrongly, ${b}$ spoons"), "wrong-reason"), ((f"хуваахаа мартсан, ${b*c}$ халбага", f"forgot to divide, ${b*c}$ spoons"), "forgot-to-divide")],
             (f"Нэг литрт ${F(b, a)}$ халбага ногдоно. ${c}$ литрт ${F(b, a)} \\cdot {c} = {v}$ халбага.", f"One litre takes ${F(b, a)}$ of a spoon. ${c}$ l take ${F(b, a)} \\cdot {c} = {v}$ spoons."), ("Ус хэд дахин ихэссэн бэ?", "By what factor did the water grow?"), [f"Eq(Rational({v},{c}), Rational({b},{a}))", f"Ne(Rational({w},{c}), Rational({b},{a}))"])


@G.kind("find-the-mistake", 2, [((2, 3, 5), (8, 12, 18)), ((3, 4, 6), (6, 8, 10)), ((1, 2, 5), (3, 6, 12))])
def _(xs, ys):
    k = Q(ys[0], xs[0])
    t = tab(XX, YY, xs, ys)
    e = f"{F(ys[2], xs[2])} \\ne {k}"
    return P(f"Марал хүснэгтийн эхний хоёр баганыг шалгаад «$y$ нь $x$-тэй пропорционал, $k = {k}$» гэв. Зөв үү? Үндэслээрэй.{t[0]}", f"Maral checked the first two columns and said: “$y$ is proportional to $x$ and $k = {k}$.” Is that right? Give a reason.{t[1]}",
             (f"Буруу, ${e}$", f"no, ${e}$"), [((f"Зөв, $k = {k}$", f"yes, $k = {k}$"), "one-column", ("Гурав дахь баганыг шалгаагүй байна.", "The third column was not checked.")), ((f"Буруу, $k = {rat(1/k)}$", f"no, $k = {rat(1/k)}$"), "rate-upside-down"), ((f"Зөв, $y$ үргэлж өсөж байна", f"yes, $y$ always grows"), "both-grow")],
             (f"Эхний хоёр баганад $y \\div x = {k}$, харин гурав дахь баганад ${ys[2]} \\div {xs[2]} = {D(Q(ys[2], xs[2]))}$. Тэнцүү биш: ${e}$.", f"The first two columns give $y \\div x = {k}$, but the third gives ${ys[2]} \\div {xs[2]} = {D(Q(ys[2], xs[2]))}$. They differ: ${e}$."), ("Бүх баганыг шалгасан уу?", "Were all the columns checked?"), [f"Eq(Rational({ys[1]},{xs[1]}), {k})", f"Ne(Rational({ys[2]},{xs[2]}), {k})"])


@G.kind("find-the-mistake", 2, [(Q(9, 4), Q(1, 2)), (Q(6, 5), Q(1, 4)), (Q(5, 2), Q(2, 3))])
def _(a, t):
    v, w = a / t, t / a
    return P(f"${rat(t)}$ м утас ${rat(a)}$ г жинтэй. Анужин $1$ м утасны жинг ${F(a.q, a.p)} \\cdot {rat(t)} = {rat(w)}$ г гэж олов. Алдааг нь засаарай.", f"A wire ${rat(t)}$ m long weighs ${rat(a)}$ g. Anujin found the mass of $1$ m as ${F(a.q, a.p)} \\cdot {rat(t)} = {rat(w)}$ g. Correct the mistake.",
             (f"буруу бутархайг урвуулсан, ${rat(v)}$ г", f"the wrong fraction was flipped, ${rat(v)}$ g"), [noerr((f"${rat(w)}$ г", f"${rat(w)}$ g")), ((f"урвуулах хэрэггүй, ${rat(a*t)}$ г", f"nothing should be flipped, ${rat(a*t)}$ g"), "multiplied-not-divided"), ((f"хасах ёстой байсан, ${rat(abs(a-t))}$ г", f"should have subtracted, ${rat(abs(a-t))}$ g"), "added-instead", ("Нэгжид ногдох хэмжээг хуваах үйлдлээр олно.", "A unit rate comes from division."))],
             (f"Хуваагч буюу уртыг урвуулна: ${rat(a)} \\div {rat(t)} = {rat(a)} \\cdot {F(t.q, t.p)} = {rat(v)}$.", f"Flip the divisor, which is the length: ${rat(a)} \\div {rat(t)} = {rat(a)} \\cdot {F(t.q, t.p)} = {rat(v)}$."), ("Хуваахдаа аль бутархайг урвуулдаг вэ?", "Which fraction is flipped when dividing?"), [f"Eq({q(a)}/{q(t)}, {q(v)})", f"Ne({q(w)}, {q(v)})"])


@G.kind("find-the-mistake", 2, [(Q(3, 2),), (Q(5, 2),), (Q(2),)])
def _(k):
    y = 2 * k
    return P(f"Тэмүүлэн пропорционал хамаарлын графикаас ${pt(2, y)}$ цэгийг уншаад «$k = {y}$» гэжээ. Алдааг нь засаарай.", f"Temuulen read the point ${pt(2, y)}$ on the graph of a proportional relationship and said: “$k = {y}$.” Correct the mistake.",
             (f"$x$-д хуваагаагүй, $k = {rat(k)}$", f"did not divide by $x$, $k = {rat(k)}$"), [noerr((f"$k = {y}$",) * 2), ((f"$x$-ээр үржүүлэх байсан, $k = {2*y}$", f"should have multiplied by $x$, $k = {2*y}$"), "multiplied-not-divided"), ((f"урвуу хуваах байсан, $k = {rat(1/k)}$", f"should have divided the other way, $k = {rat(1/k)}$"), "rate-upside-down")],
             (f"$k$ нь $x = 1$ үеийн $y$-тэй тэнцүү, харин энд $x = 2$: $k = {y} \\div 2 = {rat(k)}$.", f"$k$ is the value of $y$ at $x = 1$, but here $x = 2$: $k = {y} \\div 2 = {rat(k)}$."), ("$x = 1$ үед $y$ хэд вэ?", "What is $y$ at $x = 1$?"), [f"Eq({q(k)}*2, {y})", f"Ne({y}, {q(k)})"],
             fig=plane(x=(0, 6), y=(0, 6), lines=[(k, 0)], points=[(2, int(y))]))


@G.kind("find-the-mistake", 2, [(15, 4), (30, 6), (12, 3)])
def _(m, d):
    t = Q(m, 60)
    v = d / t
    return P(f"Дугуйчин ${m}$ минутад ${d}$ км явжээ. Сараа ${m}$ минутыг $0.{m}$ цаг гэж аваад хурдыг олсон байна. Алдааг нь засаж, хурдыг км/ц-ээр олоорой.", f"A cyclist rides ${d}$ km in ${m}$ minutes. Saraa took ${m}$ minutes as $0.{m}$ of an hour to find the speed. Correct the mistake and find the speed in km/h.",
             (f"${m}$ минут $= {D(t)}$ цаг, ${v}$ км/ц", f"${m}$ minutes $= {D(t)}$ hour, ${v}$ km/h"), [((f"${m}$ минут $= {D(t*2)}$ цаг, ${D(v/2)}$ км/ц", f"${m}$ minutes $= {D(t*2)}$ hour, ${D(v/2)}$ km/h"), "unit-conversion"), ((f"${m}$ минут $= {m}$ цаг, ${rat(Q(d, m))}$ км/ц", f"${m}$ minutes $= {m}$ hours, ${rat(Q(d, m))}$ km/h"), "unit-conversion"), ((f"${m}$ минут $= {D(t)}$ цаг, ${D(d*t)}$ км/ц", f"${m}$ minutes $= {D(t)}$ hour, ${D(d*t)}$ km/h"), "multiplied-not-divided")],
             (f"Нэг цаг $60$ минут: ${m} \\div 60 = {D(t)}$ цаг. ${d} \\div {D(t)} = {v}$ км/ц.", f"An hour has $60$ minutes: ${m} \\div 60 = {D(t)}$ hour. ${d} \\div {D(t)} = {v}$ km/h."), ("Нэг цаг $100$ минут биш.", "An hour does not have $100$ minutes."), [f"Eq({d}/Rational({m},60), {v})", f"Ne(Rational({m},60), Rational({m},100))"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Хоёроос дээш алхамтай бодлого. Завсрын хариу бүрийг нэгжтэй нь бичнэ.", "Problems with two or more steps. Write each middle result with its unit."),
         ("Нэгжид ногдох хэмжээ, пропорц, графикийг нэг бодлогод хослуулах.", "Combine unit rates, proportions and graphs in one problem."),
         ("Юуг мэдэхгүй байгаагаа эхлээд бичээд, түүнд хүрэх алхмуудаа төлөвлөнө.", "Write down what is unknown first, then plan the steps to it."))


@H.kind("compare", 2, [(6, 9000, 8, 10000, 24), (4, 7000, 10, 16000, 20), (5, 6000, 3, 3900, 15)])
def _(a, p, b, r, n):
    x, y = Q(p * n, a), Q(r * n, b)
    d = abs(x - y)
    return P(f"Нэг дэлгүүрт ${a}$ лонх ус ${big(p)}$ төгрөг, нөгөөд нь ижил ${b}$ лонх ус ${big(r)}$ төгрөг. ${n}$ лонх усыг хямд дэлгүүрээс нь авбал хэдэн төгрөг хэмнэх вэ?", f"In one shop ${a}$ bottles of water cost ${big(p)}$ tugriks, in another ${b}$ of the same bottles cost ${big(r)}$. How many tugriks do you save on ${n}$ bottles by using the cheaper shop?",
             T(d), [(T(abs(p - r)), "one-step-only", ("Энэ нь хоёр багцын үнийн ялгавар. Багц дахь лонхны тоо өөр байна.", "That is the difference of the two pack prices. The packs hold different numbers of bottles.")), (T(d / n), "one-step-only", ("Энэ нь нэг лонх дээрх хэмнэлт.", "That is the saving on one bottle.")), (T(min(x, y)), "wrong-side", ("Энэ нь хямд дэлгүүрт төлөх мөнгө.", "That is what you pay in the cheaper shop.")), (T(max(x, y)), "wrong-side")],
             (f"${big(p)} \\div {a} \\cdot {n} = {big(x)}$, ${big(r)} \\div {b} \\cdot {n} = {big(y)}$. Ялгавар нь ${big(d)}$ төгрөг.", f"${big(p)} \\div {a} \\cdot {n} = {big(x)}$ and ${big(r)} \\div {b} \\cdot {n} = {big(y)}$. The difference is ${big(d)}$ tugriks."),
             (f"${n}$ лонх усны үнийг хоёр дэлгүүрт тус тусад нь олоорой.", f"Find the price of ${n}$ bottles in each shop."), [f"Eq(Abs(Rational({p},{a})*{n} - Rational({r},{b})*{n}), {d})"])


@H.kind("multi-step", 3, [(3, Q(1, 2), 4, Q(1, 3), 36), (2, Q(1, 4), 5, Q(1, 2), 27), (5, Q(1, 3), 3, Q(1, 5), 20)])
def _(a, s, b, t, n):
    u, v = a / s, b / t
    r = n / (u + v)
    return P(f"Номин ${rat(s)}$ цагт ${a}$ хуудас, Сүхээ ${rat(t)}$ цагт ${b}$ хуудас бичвэр шивдэг. Хоёулаа зэрэг ажиллаад ${n}$ хуудсыг хэдэн цагт шивж дуусгах вэ?", f"Nomin types ${a}$ pages in ${rat(s)}$ of an hour and Sukhee types ${b}$ pages in ${rat(t)}$ of an hour. Working at the same time, how many hours do they need for ${n}$ pages?",
             U(r, "цаг", "hours", rat), [(U(n / Q(a + b), "цаг", "hours", rat), "forgot-to-divide", ("Хуудсыг хугацаанд нь хуваагаагүй байна.", "The pages were not divided by the times.")), (U(n / u + n / v, "цаг", "hours", rat), "added-instead", ("Хугацаануудыг биш, хурдуудыг нэмнэ.", "Add the speeds, not the times.")), (U(n / max(u, v), "цаг", "hours", rat), "one-step-only", ("Зөвхөн нэг хүний хурдыг ашигласан байна.", "Only one person's speed was used."))],
             (f"Нэг цагт Номин ${a} \\div {rat(s)} = {u}$, Сүхээ ${b} \\div {rat(t)} = {v}$, хамтдаа ${u} + {v} = {u+v}$ хуудас. ${n} \\div {u+v} = {rat(r)}$ цаг.", f"In one hour Nomin types ${a} \\div {rat(s)} = {u}$ pages, Sukhee ${b} \\div {rat(t)} = {v}$, together ${u} + {v} = {u+v}$. ${n} \\div {u+v} = {rat(r)}$ hours."),
             ("Хоёулаа нэг цагт хэдэн хуудас шивэх вэ?", "How many pages do they type together in one hour?"), [f"Eq(({a}/{q(s)} + {b}/{q(t)})*{q(r)}, {n})"])


@H.kind("figure", 3, [(Q(4), "4.5", 10), (Q(6), "5.5", 8), (Q(5), "6.5", 4)])
def _(a, b, t):
    u, v = a * t, Q(b) * t
    hi, lo = (("Болд", "Bold"), ("Сараа", "Saraa")) if u > v else (("Сараа", "Saraa"), ("Болд", "Bold"))
    d = abs(u - v)
    o = lambda w, x: (f"{w[0]}, ${D(x)}$ км-ээр", f"{w[1]}, by ${D(x)}$ km")
    return P(f"График Болдын явсан зайг харуулна. Сараагийн явсан зай $s = {b}t$ ($s$ км, $t$ цаг). ${t}$ цагийн дараа хэн нь хэдэн км-ээр илүү явсан байх вэ?", f"The graph shows the distance Bold covers. Saraa covers $s = {b}t$ ($s$ in km, $t$ in hours). After ${t}$ hours, who is ahead and by how many km?",
             o(hi, d), [(o(lo, d), "wrong-choice"), (o(hi, d / t), "one-step-only", ("Энэ нь нэг цагийн ялгавар.", "That is the gap after one hour.")), (o(hi, max(u, v)), "wrong-side", ("Энэ нь нэгийнх нь явсан бүх зай.", "That is the whole distance of one of them."))],
             (f"Графикаас Болд $5$ цагт ${5*a}$ км явсан: $k = {a}$. ${t}$ цагт Болд ${a} \\cdot {t} = {D(u)}$ км, Сараа ${b} \\cdot {t} = {D(v)}$ км. Ялгавар ${D(d)}$ км.", f"The graph shows ${5*a}$ km after $5$ hours for Bold: $k = {a}$. After ${t}$ hours Bold has ${a} \\cdot {t} = {D(u)}$ km and Saraa ${b} \\cdot {t} = {D(v)}$ km. The gap is ${D(d)}$ km."),
             ("Болдын хурдыг графикаас олоорой.", "Find Bold's speed from the graph."), [f"Eq(Abs(Rational({5*a},5)*{t} - {q(b)}*{t}), {q(d)})", f"Rational({5*a},5)*{t} {'>' if u > v else '<'} {q(b)}*{t}"], fig=trip([(a, 0)]))


@H.kind("multi-step", 2, [(2, 3, 7), (3, 5, 12), (4, 1, 10)])
def _(a, b, n):
    v = Q(n * (a + b), a)
    y = Q(n * b, a)
    return P(f"Хөх, шар будгийг ${a} : {b}$ харьцаагаар хольж ногоон будаг гаргана. ${n}$ л хөх будгийг бүгдийг нь хэрэглэвэл хэдэн литр ногоон будаг гарах вэ?", f"Blue and yellow paint are mixed in the ratio ${a} : {b}$ to make green. If all ${n}$ l of the blue paint are used, how many litres of green paint are made?",
             U(v, "л", "l"), [(U(y, "л", "l"), "one-step-only", ("Энэ нь шар будгийн хэмжээ. Хөхийг нэмнэ.", "That is only the yellow paint. Add the blue.")), (U(Q(n * a, a + b), "л", "l"), "wrong-side", (f"${n}$ л-ийг нийт хэмжээ гэж авчээ.", f"The ${n}$ l were taken for the whole mixture.")), (U(n + b, "л", "l"), "added-instead")],
             (f"Шар: ${n} \\cdot {F(b, a)} = {D(y)}$ л. Нийт: ${n} + {D(y)} = {D(v)}$ л.", f"Yellow: ${n} \\cdot {F(b, a)} = {D(y)}$ l. Total: ${n} + {D(y)} = {D(v)}$ l."), ("Хэдэн литр шар будаг хэрэгтэй вэ?", "How much yellow paint is needed?"), [f"Eq({q(v)}*Rational({a},{a+b}), {n})"])


@H.kind("modelling", 2, [(3, 2, 21), (4, 3, 20), (5, 6, 15)])
def _(a, b, n):
    v = Q(b * n, a)
    o = lambda h, m: (f"${h}$ цаг ${m}$ минут", f"${h}$ h ${m}$ min")
    return P(f"Хуучин цаг ${a}$ хоногт ${b}$ минут хоцордог. Түүнийг өнөөдөр $12$ цагт зөв тааруулав. Яг ${n}$ хоногийн дараа $12$ цаг болоход энэ цаг хэдэн цаг, хэдэн минутыг заах вэ?", f"An old clock loses ${b}$ minutes every ${a}$ days. It is set correctly at $12$ o'clock today. Exactly ${n}$ days later, when it is really $12$ o'clock, what time in hours and minutes does the clock show?",
             o(11, 60 - v), [(o(12, v), "arith", ("Цаг хоцорч байгаа тул бага заана.", "The clock is slow, so it shows an earlier time.")), (o(11, 60 - b), "one-step-only", (f"Энэ нь зөвхөн ${a}$ хоногийн хоцролт.", f"That is the loss for only ${a}$ days.")), (o(11, 60 - (n - a + b)), "added-instead"), (o(11, 60 - v + 1), "arith")],
             (f"${b} \\cdot {F(n, a)} = {v}$ минут хоцорно. $60 - {v} = {60-v}$, иймд $11$ цаг ${60-v}$ минут.", f"It loses ${b} \\cdot {F(n, a)} = {v}$ minutes. $60 - {v} = {60-v}$, so it shows $11$ h ${60-v}$ min."), (f"Эхлээд ${n}$ хоногт хэдэн минут хоцрохыг олоорой.", f"First find how many minutes it loses in ${n}$ days."), [f"Eq(12*60 - Rational({b},{a})*{n}, 11*60 + {60-v})"])


@H.kind("reverse", 3, [(Q(3, 4), 60, 200), (Q(1, 2), 35, 245), (Q(2, 3), 50, 200)])
def _(t, d, s):
    k = d / t
    v = (s - d) / k
    return P(f"Автобус ${s}$ км замын эхний ${d}$ км-ийг ${rat(t)}$ цагт туулжээ. Хурд нь өөрчлөгдөхгүй бол үлдсэн замыг хэдэн цагт туулах вэ?", f"A bus covers the first ${d}$ km of a ${s}$ km journey in ${rat(t)}$ of an hour. At the same speed, how many hours does the rest of the journey take?",
             U(v, "цаг", "hours", rat), [(U(s / k, "цаг", "hours", rat), "one-step-only", ("Энэ нь бүх замын хугацаа.", "That is the time for the whole journey.")), (U(Q(s - d, d), "цаг", "hours", rat), "forgot-to-divide", ("Энэ нь зайн харьцаа. Хугацаагаар үржүүлнэ.", "That is the ratio of distances. Multiply by the time.")), (U(k / (s - d), "цаг", "hours", rat), "rate-upside-down"), (U(v + 1, "цаг", "hours", rat), "arith")],
             (f"Хурд: ${d} \\div {rat(t)} = {k}$ км/ц. Үлдсэн зам: ${s} - {d} = {s-d}$ км. ${s-d} \\div {k} = {rat(v)}$ цаг.", f"Speed: ${d} \\div {rat(t)} = {k}$ km/h. Distance left: ${s} - {d} = {s-d}$ km. ${s-d} \\div {k} = {rat(v)}$ hours."), ("Үлдсэн зам хэдэн км вэ?", "How many kilometres are left?"), [f"Eq({d}/{q(t)}*{q(v)} + {d}, {s})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхам шаардах бодлого.", "Problems that take several steps."),
         ("Пропорционал хамаарлын бүх мэдлэгийг хамтад нь ашиглах.", "Use everything about proportional relationships together."),
         ("Нэгжид ногдох хэмжээг олоод, түүнийг дараагийн алхамд ашиглана.", "Find a unit rate and carry it into the next step."))


@X.kind("multi-step", 4, [(4, 6, 9, 12, 10), (5, 4, 6, 9, 15), (6, 9, 4, 10, 8)])
def _(a, b, c, d, x):
    y = Q(b * x, a)
    z = Q(d, c) * y
    return P(f"$y$ нь $x$-тэй, $z$ нь $y$-тэй пропорционал. $x = {a}$ үед $y = {b}$, харин $y = {c}$ үед $z = {d}$. $x = {x}$ үед $z$ хэд вэ?", f"$y$ is proportional to $x$, and $z$ is proportional to $y$. When $x = {a}$, $y = {b}$; when $y = {c}$, $z = {d}$. What is $z$ when $x = {x}$?",
             f"${z}$", [(f"${y}$", "one-step-only", ("Энэ нь $y$-ийн утга.", "That is the value of $y$.")), (f"${rat(Q(d, c)*x)}$", "one-step-only", ("$x$-ийг $y$-ийн оронд хэрэглэжээ.", "$x$ was used in place of $y$.")), (f"${rat(Q(c, d)*y)}$", "rate-upside-down"), (f"${z+1}$", "arith")],
             (f"$x = {x}$ үед $y = {F(b, a)} \\cdot {x} = {y}$. Дараа нь $z = {F(d, c)} \\cdot {y} = {z}$.", f"When $x = {x}$, $y = {F(b, a)} \\cdot {x} = {y}$. Then $z = {F(d, c)} \\cdot {y} = {z}$."), ("Эхлээд $y$-ийг олоорой.", "Find $y$ first."), [f"Eq(Rational({b},{a})*{x}*Rational({d},{c}), {z})"])


@X.kind("multi-step", 5, [(Q(1, 3), Q(1, 4), Q(1, 2), Q(3, 4)), (Q(1, 4), Q(1, 8), Q(1, 3), Q(1, 3)), (Q(2, 5), Q(1, 2), Q(1, 10), Q(1, 4))])
def _(a, s, b, t):
    u, v = a / s, b / t
    r = 60 / (u + v)
    M = lambda z: U(z, "мин", "min")
    return P(f"Нэг цорго ${rat(s)}$ цагт усан сангийн ${rat(a)}$ хэсгийг, нөгөө цорго ${rat(t)}$ цагт ${rat(b)}$ хэсгийг дүүргэнэ. Хоёуланг нь зэрэг нээвэл хоосон усан сан хэдэн минутад дүүрэх вэ?", f"One tap fills ${rat(a)}$ of a pool in ${rat(s)}$ of an hour. Another fills ${rat(b)}$ of it in ${rat(t)}$ of an hour. How many minutes does it take to fill the empty pool with both taps open?",
             M(r), [(M(60 * (s + t)), "added-instead", ("Хугацаануудыг биш, хурдуудыг нэмнэ.", "Add the rates, not the times.")), (M(60 / u + 60 / v), "added-instead", ("Хугацаануудыг биш, хурдуудыг нэмнэ.", "Add the rates, not the times.")), (M(60 / max(u, v)), "one-step-only", ("Зөвхөн нэг цоргыг тооцжээ.", "Only one tap was counted.")), (M(60 * (u + v)), "rate-upside-down")],
             (f"Нэг цагт ${rat(a)} \\div {rat(s)} = {rat(u)}$ ба ${rat(b)} \\div {rat(t)} = {rat(v)}$, хамтдаа ${rat(u+v)}$ сан дүүргэнэ. $60 \\div {rat(u+v)} = {r}$ минут.", f"In one hour they fill ${rat(a)} \\div {rat(s)} = {rat(u)}$ and ${rat(b)} \\div {rat(t)} = {rat(v)}$, together ${rat(u+v)}${' pools' if (u+v).q == 1 else ' of a pool'}. $60 \\div {rat(u+v)} = {r}$ minutes."),
             ("Цорго тус бүр нэг цагт сангийн хэдий хэсгийг дүүргэх вэ?", "What part of the pool does each tap fill in one hour?"), [f"Eq(({q(a)}/{q(s)} + {q(b)}/{q(t)})*Rational({r},60), 1)"])


@X.kind("multi-step", 5, [(3, 5, 2, 3), (4, 7, 3, 5), (5, 6, 4, 5)])
def _(a, b, c, d):
    r = Q(a * d, b * c)
    o = lambda z: f"${Q(z).p} : {Q(z).q}$"
    return P(f"Аав ${a}$ алхах хугацаанд хүү нь ${b}$ алхдаг. Аавын ${c}$ алхмын урт хүүгийн ${d}$ алхмын урттай тэнцүү. Аавын хурдыг хүүгийн хурдад харьцуулсан харьцааг олоорой.", f"While a father takes ${a}$ steps, his son takes ${b}$. The length of ${c}$ of the father's steps equals the length of ${d}$ of the son's. Find the ratio of the father's speed to the son's speed.",
             o(r), [(o(1 / r), "rate-upside-down"), (o(Q(a, b)), "one-step-only", ("Зөвхөн алхмын тоог жишсэн байна. Урт нь ч өөр.", "Only the number of steps was compared. Their lengths differ too.")), (o(Q(a * c, b * d)), "rate-upside-down", ("Алхмын уртын харьцааг урвуу авчээ.", "The ratio of step lengths is upside down."))],
             (f"Аавын нэг алхам хүүгийн ${F(d, c)}$ алхамтай тэнцүү. Ижил хугацаанд аав хүүгийн ${a} \\cdot {F(d, c)} = {rat(Q(a*d, c))}$ алхмын зай, хүү ${b}$ алхмын зай явна. Харьцаа нь ${r.p} : {r.q}$.", f"One step of the father equals ${F(d, c)}$ of the son's. In the same time the father covers ${a} \\cdot {F(d, c)} = {rat(Q(a*d, c))}$ of the son's steps and the son covers ${b}$. The ratio is ${r.p} : {r.q}$."),
             ("Хоёр зайг хүүгийн алхмаар илэрхийлээрэй.", "Measure both distances in the son's steps."), [f"Eq({a}*Rational({d},{c})/{b}, {q(r)})"])


PARTS = [A, B, C, D_, E, G_, G, H, X]
