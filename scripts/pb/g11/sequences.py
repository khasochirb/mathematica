# -*- coding: utf-8 -*-
"""Grade 11 · Sequences and series.

Skill: read a rule that steps and a rule that jumps, recognise a constant
difference or a constant ratio, and add a finite or an infinite list with the
matching formula.
What goes wrong: n steps instead of n - 1, a rule guessed from three terms, the
power put on the first term too, r^(n-1) inside the sum formula, S_n read as a
term, a sum given to a series that does not converge.
Can do it: find any of a_1, d or r, n, a_n and S_n from the others, write the
rule of a figure or a story, and add an infinite geometric series only after
checking the ratio. No sigma notation and no limits beyond the lesson's
infinite geometric series.
"""
import math

from bank_kit import WHY, F, P, Part, Q, S, W, big, circle, geo_fig, lin, par, plane, polygon, rat, seg, table

UNIT, PREFIX = "sequences-and-series", "g11-sq"
TITLE = ("Дараалал, цуваа", "Sequences & Series")
BLURB = ("Арифметик ба геометр прогресс, тэдгээрийн эхний n гишүүний нийлбэр, төгсгөлгүй геометр цуваа.",
         "Arithmetic and geometric sequences, the sums of their first n terms, and infinite geometric series.")
MASTERY = {
    "skill": ("Прогрессийн гишүүн, байрлал, нийлбэрийг томьёогоор олж, төгсгөлгүй геометр цуваа нийлэх эсэхийг тогтооно.",
              "Find the terms, positions and sums of arithmetic and geometric sequences, and decide whether an infinite geometric series converges."),
    "mistakes": [
        ("$n$ дүгээр гишүүн хүртэл $n - 1$ биш, $n$ алхам тоолох.", "Counting $n$ steps to the $n$th term instead of $n - 1$."),
        ("Эхний гурван гишүүнээс дүрмийг таамаглаад шалгахгүй байх.", "Guessing the rule from three terms without testing it."),
        ("Геометр цувааны нийлбэрийн томьёонд $r^n$-ийн оронд $r^{n-1}$ бичих.", "Writing $r^{n-1}$ instead of $r^n$ in the geometric sum formula."),
        ("Нийлбэр $S_n$-ийг гишүүн $a_n$-тэй андуурах.", "Confusing the sum $S_n$ with the term $a_n$."),
        ("$|r| \\ge 1$ үед ч төгсгөлгүй цувааны томьёог хэрэглэх.", "Using the infinite sum formula even when $|r| \\ge 1$."),
    ],
    "canDo": ("Зураг, хүснэгт, өгүүлбэрээс прогрессийн томьёог бичиж, гишүүн, байрлал, нийлбэрийг олж, төгсгөлгүй цувааг нэмэхийн өмнө харьцааг шалгана.",
              "Write the formula of a sequence from a figure, a table or a story, find terms, positions and sums, and check the ratio before adding an infinite series."),
}
WHY.update({
    "steps": ("$n$ дүгээр гишүүн хүртэл $n - 1$ алхам хийнэ.", "It takes $n - 1$ steps to reach the $n$th term."),
    "position": ("Байрлалаар нэгээр зөрсөн байна.", "The position is out by one."),
    "sign": ("Тэмдгийг шалгаарай.", "Check the sign."),
    "sign-d": ("Ялгаврын тэмдгийг шалгаарай.", "Check the sign of the difference."),
    "not-half": ("Хоёрт хуваагаагүй байна. Нийлбэр нь гишүүний тоо ба дунджийн үржвэр.", "The half is missing. The sum is the number of terms times their average."),
    "term-not-sum": ("Энэ нь сүүлийн гишүүн. Бүх гишүүнийг нэмэх хэрэгтэй.", "That is the last term. All the terms have to be added."),
    "short-sum": ("Нэг гишүүн дутуу нэмжээ.", "One term is missing from the sum."),
    "long-sum": ("Нэг гишүүн илүү нэмжээ.", "One term too many was added."),
    "no-first": ("Эхний гишүүнийг нэмээгүй байна.", "The first term was left out."),
    "gauss": ("Захын хоёр гишүүний дунджийг авах арга зөвхөн арифметик цуваанд тохирно.", "Averaging the first and last terms works only for an arithmetic series."),
    "arith-geo": ("Ялгавар тогтмол биш. Энд харьцаа тогтмол.", "The difference is not constant. Here the ratio is."),
    "value": ("Энэ нь гишүүний утга. Байрлалыг асуусан.", "That is the value of the term. The question asks for its position."),
    "ratio": ("Энэ нь харьцаа. Асуусан зүйл хүртэл бодоорой.", "That is the ratio. Go on to what was asked."),
    "partial": ("Энэ нь эхний гурван гишүүний нийлбэр. Цаашдын гишүүд ч нийлбэрт орно.", "That is the sum of the first three terms. The later terms count too."),
})


# --- helpers ----------------------------------------------------------------
def m(v):
    """A number, or LaTeX already written, as an option."""
    return f"${v if isinstance(v, str) else rat(v)}$"


def B(v):
    """A whole number with spaces, or a fraction."""
    v = Q(v)
    return big(v.p) if v.q == 1 else rat(v)


def mb(v):
    return f"${B(v)}$"


def u(v, unit):
    return f"${rat(v)}$ {unit[0]}", f"${rat(v)}$ {unit[1]}"


def seq(a, step, k=3):
    out = [Q(a)]
    while len(out) < k:
        out.append(step(out[-1]))
    return ",\\ ".join(rat(v) for v in out) + ",\\ \\ldots"


def aseq(a, d):
    return seq(a, lambda x: x + d)


def gseq(a, r):
    return seq(a, lambda x: x * r)


def plus(vals):
    """3 - 6 + 12 - …: a series as it is printed."""
    s = rat(vals[0])
    for v in vals[1:]:
        s += f" {'-' if v < 0 else '+'} {rat(abs(v))}"
    last = -vals[-1] if vals[0] * vals[1] < 0 else vals[-1]
    return s + (" - \\ldots" if last < 0 else " + \\ldots")


def gsum(a, r):
    return plus([Q(a), Q(a) * r, Q(a) * r * r])


def ap(a, d, k):
    return Q(a) + (k - 1) * Q(d)


def gp(a, r, k):
    return Q(a) * Q(r) ** (k - 1)


def sa(a, d, n):
    return (2 * Q(a) + (n - 1) * Q(d)) * n / 2


def sg_(a, r, n):
    return Q(a) * (Q(r) ** n - 1) / (Q(r) - 1)


def inf(a, r):
    return Q(a) / (1 - Q(r))


def base(r):
    """A number in brackets unless it is a positive whole number."""
    r = Q(r)
    return rat(r) if r > 0 and r.q == 1 else f"\\left({rat(r)}\\right)"


def fac(v):
    """A number after a multiplication sign: brackets only when negative."""
    return base(v) if Q(v) < 0 else rat(v)


def dots(vals, x, y):
    return plane(x=x, y=y, points=[(i + 1, float(v)) for i, v in enumerate(vals)])


def term_is(k):
    return f"Энэ нь $a_{{{k}}}$ гишүүн.", f"That is the term $a_{{{k}}}$."


def r_times(k):
    return f"$r$ харьцаагаар ${k}$ биш, ${k-1}$ удаа үржүүлнэ.", f"Multiply by $r$ ${k-1}$ times, not ${k}$."


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Дараалал ба түүний дүрэм", "Sequences and their rules"),
         ("$a_n$ бол $n$ дүгээр байрлалд байгаа гишүүн.", "$a_n$ is the term in position $n$."),
         ("Рекуррент дүрэм ба $n$ дүгээр гишүүний томьёогоор гишүүн, байрлалыг олох.", "Find terms and positions from a recursive rule or from a formula for the $n$th term."),
         ("Рекуррент дүрмээр алхам алхмаар бодно. Томьёонд байрлалын дугаарыг шууд орлуулна.", "A recursive rule goes step by step. In a formula, put in the position number directly."))


@A.kind("stripped-drill", 1, [
    ("n^2 - 3n", 7, "7^2 - 3 \\cdot 7", 28, lambda n: Q(n * n - 3 * n), (-7, "$7^2$ нь $49$, $14$ биш.", "$7^2$ is $49$, not $14$.")),
    ("(-1)^n(2n + 1)", 6, "(-1)^6 \\cdot 13", 13, lambda n: Q((-1) ** n * (2 * n + 1)), (-13, "Сөрөг нэгийн тэгш зэрэг эерэг.", "An even power of negative one is positive.")),
    ("\\frac{n + 1}{n^2}", 5, "\\frac{5 + 1}{5^2}", Q(6, 25), lambda n: Q(n + 1, n * n), (Q(3, 5), "$5^2$ нь $25$, $10$ биш.", "$5^2$ is $25$, not $10$."))])
def _(f, k, sub, v, g, w):
    return P(f"$a_n = {f}$ дарааллын $a_{{{k}}}$ гишүүнийг олоорой.", f"Find $a_{{{k}}}$ in the sequence $a_n = {f}$.",
             m(v), [(m(w[0]), "arith", w[1:]), (m(g(k - 1)), "position", term_is(k - 1)), (m(g(k + 1)), "position", term_is(k + 1))],
             (f"$a_{{{k}}} = {sub} = {rat(v)}$.",) * 2,
             (f"Томьёоны $n$ бүрийн оронд {W(k, 'acc')} тавиарай.", f"Put ${k}$ in place of every $n$."), [f"Eq({S(g(k))}, {S(v)})"])


@A.kind("reverse", 2, [("n^2 + n", 132, 11, -12, "n^2 + n - 132", "(n - 11)(n + 12)", lambda n: n * n + n),
                       ("n^2 - 4n", 45, 9, -5, "n^2 - 4n - 45", "(n - 9)(n + 5)", lambda n: n * n - 4 * n),
                       ("2n^2 - 1", 199, 10, -10, "2n^2 - 200", "2(n - 10)(n + 10)", lambda n: 2 * n * n - 1)])
def _(f, v, n, bad, eq, fc, g):
    return P(f"$a_n = {f}$ дарааллын нэг гишүүн ${v}$. Энэ гишүүний байрлалын дугаар $n$-ийг олоорой.", f"One term of the sequence $a_n = {f}$ is ${v}$. Find its position $n$.",
             m(n), [(m(bad), "sign", ("Байрлалын дугаар эерэг бүхэл тоо байна.", "A position number is a positive whole number."))] +
             [(m(k), "position", (f"$a_{{{k}}} = {g(k)}$. Орлуулж шалгаарай.", f"$a_{{{k}}} = {g(k)}$. Substitute to check.")) for k in (n - 1, n + 1)],
             (f"${f} = {v}$, ${eq} = {fc} = 0$. $n > 0$ тул $n = {n}$.", f"${f} = {v}$, ${eq} = {fc} = 0$. Since $n > 0$, $n = {n}$."),
             (f"Томьёог {W(v, 'com')} тэнцүүлж тэгшитгэл бичээрэй.", f"Set the formula equal to ${v}$ and solve."), [f"Eq({g(n)}, {v})"])


@A.kind("direct", 1, [
    (3, "2a_{n-1} - 1", lambda a: 2 * a - 1, 18, "Эхлээд $2$-оор үржүүлж, дараа нь $1$-ийг хасна.", "Multiply by $2$ first, then subtract $1$."),
    (1, "5 - 2a_{n-1}", lambda a: 5 - 2 * a, 81, "Эхлээд үржүүлнэ. $5 - 2$ ялгаврыг түрүүлж бодохгүй.", "Multiply first. Do not work out $5 - 2$ first."),
    (16, "\\frac{a_{n-1}}{2} + 4", lambda a: a / 2 + 4, Q(19, 4), "Эхлээд $2$-т хувааж, дараа нь $4$-ийг нэмнэ.", "Divide by $2$ first, then add $4$.")])
def _(a, rule, g, bad, wm, we):
    v = [Q(a)]
    for _i in range(5):
        v.append(g(v[-1]))
    t = ",\\ ".join(rat(x) for x in v[:5])
    return P(f"$a_1 = {a}$, $a_n = {rule}$ рекуррент дүрмээр өгсөн дарааллын $a_5$ гишүүнийг олоорой.", f"A sequence has the recursive rule $a_1 = {a}$, $a_n = {rule}$. Find $a_5$.",
             m(v[4]), [(m(v[3]), "position", term_is(4)), (m(bad), "order", (wm, we)), (m(v[5]), "position", term_is(6))],
             (f"Дүрмийг дөрвөн удаа хэрэглэнэ: ${t}$.", f"Use the rule four times: ${t}$."),
             ("Гишүүн бүрийг өмнөхөөс нь олоорой.", "Find every term from the one before it."), [f"Eq({S(v[4])}, {S(g(g(g(g(Q(a))))))})"])


def _sticks(k):
    """The first three stages of a chain of k-gons sharing a side."""
    pts, obj, x0, h = {}, [], 0.0, math.sqrt(3) / 2
    for s in (1, 2, 3):
        if k == 4:
            for i in range(s + 1):
                pts[f"b{s}{i}"], pts[f"t{s}{i}"] = (x0 + i, 0), (x0 + i, 1)
                obj.append(seg(f"b{s}{i}", f"t{s}{i}"))
            for i in range(s):
                obj += [seg(f"b{s}{i}", f"b{s}{i+1}"), seg(f"t{s}{i}", f"t{s}{i+1}")]
            x0 += s + 1.1
        elif k == 3:
            for i in range(s + 2):
                pts[f"p{s}{i}"] = (x0 + i * 0.5, 0 if i % 2 == 0 else h)
            obj += [seg(f"p{s}{i}", f"p{s}{i+1}") for i in range(s + 1)] + [seg(f"p{s}{i}", f"p{s}{i+2}") for i in range(s)]
            x0 += (s + 1) * 0.5 + 0.7
        else:
            for i in range(s + 1):
                pts[f"b{s}{i}"], pts[f"t{s}{i}"] = (x0 + 2 * h * i, 0.5), (x0 + 2 * h * i, 1.5)
                obj.append(seg(f"b{s}{i}", f"t{s}{i}"))
            for i in range(s):
                pts[f"d{s}{i}"], pts[f"u{s}{i}"] = (x0 + h * (2 * i + 1), 0), (x0 + h * (2 * i + 1), 2)
                obj += [seg(f"b{s}{i}", f"d{s}{i}"), seg(f"d{s}{i}", f"b{s}{i+1}"), seg(f"t{s}{i}", f"u{s}{i}"), seg(f"u{s}{i}", f"t{s}{i+1}")]
            x0 += 2 * h * s + 1.2
    return geo_fig(pts, obj, height=110)


@A.kind("figure", 2, [(4,), (3,), (6,)])
def _(k):
    d = k - 1
    return P("Ижил урттай савхаар хийсэн эхний гурван дүрсийг зүүнээс баруун тийш зурагт үзүүлэв. Дүрсүүд ижил журмаар үргэлжилнэ. $n$ дүгээр дүрсийн савхны тоо $a_n$-ийн томьёог бичээрэй.",
             "The figure shows, from left to right, the first three shapes made of equal sticks. The shapes go on in the same way. Write a formula for $a_n$, the number of sticks in shape $n$.",
             f"$a_n = {d}n + 1$", [(f"$a_n = {k}n$", "shared", ("Хөрш хоёр олон өнцөгтийн дундах савхыг хоёр удаа тоолжээ.", "The stick shared by two neighbouring polygons was counted twice.")),
                                   (f"$a_n = {d}n$", "steps", (f"$n = 1$ үед энэ томьёо ${d}$ гэж өгнө. Эхний дүрсэд ${k}$ савх бий.", f"For $n = 1$ this gives ${d}$. The first shape has ${k}$ sticks.")),
                                   (f"$a_n = {d}n + {k}$", "steps", (f"$n = 1$ үед энэ томьёо ${d + k}$ гэж өгнө. Эхний дүрсэд ${k}$ савх бий.", f"For $n = 1$ this gives ${d + k}$. The first shape has ${k}$ sticks."))],
             (f"$a_1 = {k}$ ба дүрс бүрд ${d}$ савх нэмэгдэнэ: $a_n = {k} + {d}(n - 1) = {d}n + 1$.", f"$a_1 = {k}$ and every shape adds ${d}$ sticks: $a_n = {k} + {d}(n - 1) = {d}n + 1$."),
             ("Дараагийн дүрсэд хэдэн савх нэмэгдэж байна вэ?", "How many sticks does the next shape add?"), [f"Eq({k}+{d}*2, {d}*3+1)"], fig=_sticks(k))


@A.kind("reverse", 2, [("2a_{n-1} - 3", 19, lambda a: 2 * a - 3, lambda b: (b + 3) / 2, "\\frac{a_n + 3}{2}"), ("3a_{n-1} + 2", 80, lambda a: 3 * a + 2, lambda b: (b - 2) / 3, "\\frac{a_n - 2}{3}"),
                       ("\\frac{a_{n-1}}{2} + 6", 13, lambda a: a / 2 + 6, lambda b: 2 * (b - 6), "2(a_n - 6)")])
def _(rule, v, g, back, inv):
    b = [Q(v)]
    for _i in range(4):
        b.append(back(b[-1]))
    return P(f"$a_n = {rule}$ рекуррент дүрэмтэй дараалалд $a_4 = {v}$ байв. $a_1$ гишүүнийг олоорой.", f"A sequence has the rule $a_n = {rule}$ and $a_4 = {v}$. Find $a_1$.",
             m(b[3]), [(m(b[2]), "position", ("Энэ нь $a_2$. Дахин нэг алхам ухарна.", "That is $a_2$. Go back one more step.")), (m(b[4]), "position", ("Нэг алхам илүү ухарчээ.", "That goes back one step too far.")),
                       (m(g(Q(v))), "direction", ("Энэ нь $a_5$. Урагш биш, буцааж бодно.", "That is $a_5$. Work backwards, not forwards."))],
             (f"$a_{{n-1}} = {inv}$. $a_3 = {rat(b[1])}$, $a_2 = {rat(b[2])}$, $a_1 = {rat(b[3])}$.",) * 2,
             ("Дүрмээс $a_{n-1}$ гишүүнийг илэрхийлээрэй.", "Solve the rule for $a_{n-1}$."), [f"Eq({S(g(g(g(b[3]))))}, {v})"])


@A.kind("find-the-mistake", 2, [("\\frac{n^2 - n + 2}{2}", (1, 2, 4), 8, 7, 6, 11, 2, "(16-4+2)/2"), ("n^2 - n + 2", (2, 4, 8), 16, 14, 12, 22, 2, "16-4+2"), ("6n^2 - 12n + 9", (3, 9, 27), 81, 57, 45, 99, 3, "6*16-12*4+9")])
def _(f, t, guess, v, lin_, nxt, r, chk):
    ts = ",\\ ".join(map(str, t))
    return P(f"$a_n = {f}$ дарааллын эхний гурван гишүүн ${ts}$. Тэмүүлэн «Гишүүн бүр ${r}$ дахин өсөж байгаа тул $a_4 = {guess}$» гэжээ. $a_4$ гишүүний зөв утгыг олоорой.",
             f"The first three terms of $a_n = {f}$ are ${ts}$. Temuulen says, “Every term is ${r}$ times the one before, so $a_4 = {guess}$.” Find the correct value of $a_4$.",
             m(v), [(m(guess), "guess", ("Эхний гурван гишүүнээр дүрмийг тогтоож болохгүй. Томьёонд орлуулна.", "Three terms do not settle the rule. Use the formula.")),
                    (m(lin_), "guess", ("Сүүлийн ялгаврыг давтан нэмжээ. Ялгавар тогтмол биш.", "The last difference was added again. The difference is not constant.")),
                    (m(nxt), "position", term_is(5))],
             (f"$n = 4$ орлуулбал $a_4 = {v}$. Эхний гурван гишүүн геометр прогресстэй санамсаргүй давхцжээ.", f"Putting $n = 4$ gives $a_4 = {v}$. The first three terms only happen to match a geometric sequence."),
             ("Томьёонд $n = 4$ орлуулаарай.", "Put $n = 4$ into the formula."), [f"Eq({chk}, {v})"])


# ---------------------------------------------------------------- B
B_ = Part("B", 1, ("Арифметик прогресс", "Arithmetic sequences"),
          ("Дараалсан гишүүдийн ялгавар $d$ тогтмол.", "The difference $d$ between neighbouring terms is constant."),
          ("Арифметик прогрессийн гишүүн, ялгавар, байрлалыг бие биеэр нь олох.", "Find terms, the difference or a position in an arithmetic sequence from the others."),
          ("$a_n = a_1 + (n - 1)d$.",) * 2)


@B_.kind("stripped-drill", 1, [(8, Q(-5, 2), 21), (Q(1, 2), Q(3, 4), 25), (-31, 6, 30)])
def _(a, d, k):
    v = ap(a, d, k)
    return P(f"${aseq(a, d)}$ арифметик прогрессийн $a_{{{k}}}$ гишүүнийг олоорой.", f"For the arithmetic sequence ${aseq(a, d)}$ find $a_{{{k}}}$.",
             m(v), [(m(a + k * d), "steps"), (m(a - (k - 1) * d), "sign-d"), (m(v - d), "position", term_is(k - 1))],
             (f"$d = {rat(d)}$, $a_{{{k}}} = {rat(a)} + {k-1} \\cdot {fac(d)} = {rat(v)}$.",) * 2,
             ("Эхлээд дараалсан хоёр гишүүний ялгаврыг олоорой.", "Find the difference of two neighbouring terms first."), [f"Eq({S(a)}+{k-1}*{S(d)}, {S(v)})"])


@B_.kind("reverse", 2, [(5, 17, 12, 45), (4, 30, 10, 12), (3, 2, 11, 6)])
def _(p, y, q, z):
    d = Q(z - y, q - p)
    a = y - (p - 1) * d
    return P(f"Арифметик прогрессийн $a_{{{p}}} = {y}$, $a_{{{q}}} = {z}$. $a_n$ гишүүний томьёог хураангуй хэлбэрээр бичээрэй.", f"An arithmetic sequence has $a_{{{p}}} = {y}$ and $a_{{{q}}} = {z}$. Write the formula for $a_n$ in its simplest form.",
             f"$a_n = {lin(d, a - d, 'n')}$", [(f"$a_n = {lin(d, a, 'n')}$", "steps", (f"$n = {p}$ орлуулахад ${y}$ гарахгүй. $d$-г $n$-ээр биш, $n - 1$-ээр үржүүлнэ.", f"Putting in $n = {p}$ does not give ${y}$. Multiply $d$ by $n - 1$, not by $n$.")),
                                              (f"$a_n = {lin(d, y, 'n')}$", "steps", (f"${y}$ нь $n = {p}$ үеийн утга, сул гишүүн биш.", f"${y}$ is the value at $n = {p}$, not the constant term.")),
                                              (f"$a_n = {lin(-d, a + d, 'n')}$", "sign-d")],
             (f"$d = \\frac{{{z} - {y}}}{{{q} - {p}}} = {rat(d)}$, $a_1 = {rat(a)}$. $a_n = {lin(d, a - d, 'n')}$.",) * 2,
             (f"$a_{{{p}}}$ гишүүнээс $a_{{{q}}}$ гишүүн хүртэл хэдэн алхам вэ?", f"How many steps are there from $a_{{{p}}}$ to $a_{{{q}}}$?"),
             [f"Eq({S(d)}*{p}+{S(a-d)}, {y})", f"Eq({S(d)}*{q}+{S(a-d)}, {z})"])


@B_.kind("figure", 1, [(-3, 2, 20, (-4, 4), 4), (4, -1, 30, (-2, 5), 5), (-5, 3, 15, (-6, 5), 4)])
def _(a, d, k, y, n):
    v = ap(a, d, k)
    return P(f"Арифметик прогрессийн эхний хэдэн гишүүнийг $(n,\\ a_n)$ цэгээр зурагт тэмдэглэв. $a_{{{k}}}$ гишүүнийг олоорой.", f"The first few terms of an arithmetic sequence are plotted as points $(n,\\ a_n)$. Find $a_{{{k}}}$.",
             m(v), [(m(a + k * d), "steps"), (m(a - (k - 1) * d), "sign-d", ("Ялгаврын тэмдгийг шалгаарай. Цэгүүд өгсөж байна уу, уруудаж байна уу?", "Check the sign of the difference. Do the points go up or down?")), (m((k - 1) * d), "no-first")],
             (f"Зургаас $a_1 = {a}$, $d = {d}$. $a_{{{k}}} = {a} + {k-1} \\cdot {par(d)} = {v}$.", f"From the figure $a_1 = {a}$ and $d = {d}$. $a_{{{k}}} = {a} + {k-1} \\cdot {par(d)} = {v}$."),
             ("Хөрш хоёр цэгийн өндрийн ялгаврыг уншаарай.", "Read the difference in height of two neighbouring points."), [f"Eq({a}+{k-1}*({d}), {v})"],
             fig=dots([ap(a, d, i) for i in range(1, n + 1)], (-1, 6), y))


@B_.kind("multi-step", 2, [(100, 7), (64, 4), (40, 3)])
def _(a, d):
    n = (a - 1) // d + 1
    last, nxt = a - (n - 1) * d, a - n * d
    return P(f"${aseq(a, -d)}$ арифметик прогресс хэдэн эерэг гишүүнтэй вэ?", f"How many positive terms does the arithmetic sequence ${aseq(a, -d)}$ have?",
             m(n), [(m(n + 1), "steps", (f"$a_{{{n+1}}} = {nxt}$ нь эерэг биш.", f"$a_{{{n+1}}} = {nxt}$ is not positive.")), (m(n - 1), "steps", (f"$a_{{{n}}} = {last}$ бас эерэг.", f"$a_{{{n}}} = {last}$ is positive too.")),
                    (m(last), "value", ("Энэ нь сүүлийн эерэг гишүүний утга. Хэдэн гишүүн байгааг асуусан.", "That is the value of the last positive term. The question asks how many there are."))],
             (f"${a} - {d}(n - 1) > 0$. $a_{{{n}}} = {last}$, $a_{{{n+1}}} = {nxt}$. Иймд ${n}$ гишүүн эерэг.", f"${a} - {d}(n - 1) > 0$. $a_{{{n}}} = {last}$, $a_{{{n+1}}} = {nxt}$. So ${n}$ terms are positive."),
             ("$a_n > 0$ тэнцэтгэл бишийг бичээрэй.", "Write the inequality $a_n > 0$."), [f"{last} > 0", f"{nxt} <= 0", f"Eq({a}-{d}*{n-1}, {last})"])


@B_.kind("multi-step", 3, [(7, -4), (9, 1), (12, -5)])
def _(d, c):
    lo = next(n for n in range(1, 200) if d * n + c >= 100)
    hi = max(n for n in range(1, 200) if d * n + c <= 999)
    k = hi - lo + 1
    return P(f"$a_n = {lin(d, c, 'n')}$ дарааллын хэдэн гишүүн гурван оронтой тоо вэ?", f"How many terms of the sequence $a_n = {lin(d, c, 'n')}$ are three-digit numbers?",
             m(k), [(m(k - 1), "count", ("Байрлалуудыг хассаны дараа нэгийг нэмнэ. Захын хоёр гишүүн хоёулаа орно.", "Add one after subtracting the positions. Both ends count.")),
                    (m(hi), "count", (f"Энэ тоонд {W(100, 'abl')} бага гишүүд орсон.", "This count includes the terms below $100$.")),
                    (m(k + 1), "count", ("Нэг илүү тоолжээ. Захын байрлалуудыг орлуулж шалгаарай.", "One too many. Substitute the end positions to check."))],
             (f"Гурван оронтой эхний гишүүн $a_{{{lo}}} = {d*lo+c}$, сүүлийнх нь $a_{{{hi}}} = {d*hi+c}$. ${hi} - {lo} + 1 = {k}$.", f"The first three-digit term is $a_{{{lo}}} = {d*lo+c}$ and the last is $a_{{{hi}}} = {d*hi+c}$. ${hi} - {lo} + 1 = {k}$."),
             ("Эхний ба сүүлийн гурван оронтой гишүүний байрлалыг олоорой.", "Find the positions of the first and the last three-digit terms."),
             [f"{d*(lo-1)+c} < 100", f"{d*lo+c} >= 100", f"{d*hi+c} <= 999", f"{d*(hi+1)+c} > 999", f"Eq({hi}-{lo}+1, {k})"])


@B_.kind("figure", 2, [(3, 7, 12, 11, 23), (2, 8, 15, 20, 2), (4, 8, 14, 5, 7)])
def _(p, q, r, y, z):
    d = Q(z - y, q - p)
    v = z + (r - q) * d
    t = table(["$n$", f"${p}$", f"${q}$", f"${r}$"], [["$a_n$", f"${y}$", f"${z}$", "$x$"]])
    return P("Хүснэгтэд арифметик прогрессийн гурван гишүүнийг өгчээ. $x$-ийг олоорой." + t, "The table shows three terms of an arithmetic sequence. Find $x$." + t,
             m(v), [(m(2 * z - y), "steps", ("Хүснэгтийн байрлалууд тэнцүү зайтай биш. Алхмыг тоолоорой.", "The positions in the table are not equally spaced. Count the steps.")),
                    (m(z + d), "steps", (f"$a_{{{q}}}$ гишүүнээс $a_{{{r}}}$ гишүүн хүртэл нэг биш, ${r-q}$ алхам бий.", f"From $a_{{{q}}}$ to $a_{{{r}}}$ there are ${r-q}$ steps, not one.")),
                    (m(z + (r - q + 1) * d), "steps", ("Нэг алхам илүү хийжээ.", "One step too many."))],
             (f"$d = \\frac{{{z} - {y}}}{{{q} - {p}}} = {rat(d)}$. $x = {z} + {r-q} \\cdot {fac(d)} = {rat(v)}$.",) * 2,
             ("Эхний хоёр гишүүнээс ялгавар $d$-г олоорой.", "Find the difference $d$ from the first two terms."), [f"Eq({z}+{r-q}*{S(d)}, {S(v)})"])


@B_.kind("reverse", 2, [("x + 1", "3x - 1", "4x + 2", 5, (6, 14, 22), "5x + 3", -2, 1), ("2x", "x + 6", "3x", 4, (8, 10, 12), "5x", Q(3, 2), 6),
                        ("9 - x", "x + 2", "4x - 11", 6, (3, 8, 13), "3x - 2", 2, Q(7, 2))])
def _(a, b, c, x, t, s, w1, w2):
    return P(f"${a}$, ${b}$, ${c}$ нь арифметик прогрессийн дараалсан гурван гишүүн. $x$-ийг олоорой.", f"${a}$, ${b}$ and ${c}$ are three consecutive terms of an arithmetic sequence. Find $x$.",
             m(x), [(m(w1), "not-half", ("Захын хоёр гишүүний нийлбэр дундах гишүүнийг хоёр дахин авсантай тэнцэнэ.", "The sum of the outer terms is twice the middle term.")),
                    (m(w2), "equal", ("Эхний хоёр гишүүнийг тэнцүүлжээ. Тэнцэх ёстой нь ялгаварууд.", "The first two terms were set equal. It is the differences that are equal.")),
                    (m(t[1] - t[0]), "difference", ("Энэ нь прогрессийн ялгавар.", "That is the difference of the sequence."))],
             (f"$2({b}) = {s}$, $x = {x}$. Гишүүд нь ${t[0]},\\ {t[1]},\\ {t[2]}$.", f"$2({b}) = {s}$, $x = {x}$. The terms are ${t[0]},\\ {t[1]},\\ {t[2]}$."),
             ("Дундах гишүүн нь захын хоёр гишүүний дундаж.", "The middle term is the average of the outer two."), [f"Eq({t[0]}+{t[2]}, 2*{t[1]})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Геометр прогресс", "Geometric sequences"),
         ("Дараалсан гишүүдийн харьцаа $r$ тогтмол.", "The ratio $r$ of neighbouring terms is constant."),
         ("Геометр прогрессийн гишүүн, харьцаа, байрлалыг бие биеэр нь олох.", "Find terms, the ratio or a position in a geometric sequence from the others."),
         ("$a_n = a_1 \\cdot r^{n-1}$.",) * 2)


@C.kind("stripped-drill", 1, [(3, -2, 8), (64, Q(1, 2), 10), (5, 3, 6)])
def _(a, r, k):
    v = gp(a, r, k)
    return P(f"${gseq(a, r)}$ геометр прогрессийн $a_{{{k}}}$ гишүүнийг олоорой.", f"For the geometric sequence ${gseq(a, r)}$ find $a_{{{k}}}$.",
             m(v), [(m(v * r), "steps", r_times(k)), (m(a + (k - 1) * (a * r - a)), "arith-geo"), (m(v / r), "position", term_is(k - 1))],
             (f"$r = {rat(r)}$, $a_{{{k}}} = {a} \\cdot {base(r)}^{{{k-1}}} = {rat(v)}$.",) * 2,
             ("Хоёр дахь гишүүнийг эхнийхэд хувааж харьцааг олоорой.", "Divide the second term by the first to find the ratio."), [f"Eq({a}*({S(r)})**{k-1}, {S(v)})"])


@C.kind("reverse", 2, [(2, 12, 96, 2, 6), (3, 18, -486, -3, 2), (2, 20, Q(5, 2), Q(1, 2), 40)])
def _(p, y, z, r, a):
    q, t = p + 3, Q(z) / y
    return P(f"Геометр прогрессийн $a_{{{p}}} = {y}$, $a_{{{q}}} = {rat(z)}$. $a_1$ гишүүнийг олоорой.", f"A geometric sequence has $a_{{{p}}} = {y}$ and $a_{{{q}}} = {rat(z)}$. Find $a_1$.",
             m(a), [(m(y / (t / 3) ** (p - 1)), "root", (f"${rat(t)}$ нь $r^3$. Гуравт хуваахгүй, куб язгуурыг нь авна.", f"${rat(t)}$ is $r^3$. Take the cube root, do not divide by three.")),
                    (m(r), "ratio"), (m(Q(a) / r), "position", ("Нэг алхам илүү ухарчээ.", "That goes back one step too far."))],
             (f"$r^3 = {rat(t)}$, $r = {rat(r)}$. $a_1 = \\frac{{{y}}}{{{'r' if p == 2 else 'r^2'}}} = {a}$.",) * 2,
             (f"$a_{{{q}}} = a_{{{p}}} \\cdot r^3$.",) * 2, [f"Eq({a}*({S(r)})**{p-1}, {y})", f"Eq({a}*({S(r)})**{q-1}, {S(z)})"])


@C.kind("reverse", 2, [(1, 3, 3, 48, 4), (1, 5, 5, 80, 2), (2, 54, 4, 6, Q(1, 3))])
def _(p, y, q, z, r):
    k, t = q - p, Q(z, y)
    return P(f"Геометр прогрессийн $a_{{{p}}} = {y}$, $a_{{{q}}} = {z}$. Харьцаа $r$-ийн боломжит бүх утгыг олоорой.", f"A geometric sequence has $a_{{{p}}} = {y}$ and $a_{{{q}}} = {z}$. Find all possible values of the ratio $r$.",
             f"$r = {rat(r)},\\ r = {rat(-r)}$", [(f"$r = {rat(r)}$", "sign", ("Сөрөг харьцаа бас болно. Тэгш зэрэгт дэвшүүлэхэд хасах тэмдэг алга болно.", "A negative ratio works too. An even power removes the minus sign.")),
                                                (f"$r = {rat(t)}$", "ratio", (f"Энэ нь $r^{k}$ зэргийн утга.", f"That is the value of $r^{k}$.")),
                                                (f"$r = {rat(t/k)}$", "root", (f"$r^{k}$ зэргийн утгыг {W(k, 'dat')} хуваажээ. Язгуур гаргана.", f"The value of $r^{k}$ was divided by ${k}$. Take a root."))],
             (f"$r^{k} = {rat(t)}$, $r = \\pm {rat(r)}$.",) * 2, (f"$a_{{{q}}} = a_{{{p}}} \\cdot r^{k}$.",) * 2,
             [f"Eq({y}*({S(r)})**{k}, {z})", f"Eq({y}*({S(-r)})**{k}, {z})"])


@C.kind("figure", 2, [((1, 2, 4, 8), 2, 8), ((8, 4, 2, 1), Q(1, 2), 7), ((1, 3, 9), 3, 6)])
def _(t, r, k):
    v = gp(t[0], r, k)
    return P(f"Геометр прогрессийн эхний хэдэн гишүүнийг $(n,\\ a_n)$ цэгээр зурагт тэмдэглэв. $a_{{{k}}}$ гишүүнийг олоорой.", f"The first few terms of a geometric sequence are plotted as points $(n,\\ a_n)$. Find $a_{{{k}}}$.",
             m(v), [(m(t[0] + (k - 1) * (t[1] - t[0])), "arith-geo"), (m(v * r), "steps", r_times(k)), (m(v / r), "position", term_is(k - 1))],
             (f"Зургаас $a_1 = {t[0]}$, $r = {rat(r)}$. $a_{{{k}}} = {t[0]} \\cdot {base(r)}^{{{k-1}}} = {rat(v)}$.", f"From the figure $a_1 = {t[0]}$ and $r = {rat(r)}$. $a_{{{k}}} = {t[0]} \\cdot {base(r)}^{{{k-1}}} = {rat(v)}$."),
             ("Цэгийн өндөр өмнөх цэгийнхээс хэд дахин өөрчлөгдөж байна вэ?", "By what factor does the height change from one point to the next?"), [f"Eq({t[0]}*({S(r)})**{k-1}, {S(v)})"],
             fig=dots(t, (-1, 6), (-1, 9)))


AR, GE, NE, BO = ("арифметик", "arithmetic"), ("геометр", "geometric"), ("аль нь ч биш", "neither"), ("хоёулаа", "both")


@C.kind("recall", 2, [("2 \\cdot 3^{n+1}", (18, 54, 162), GE), ("4 - 7n", (-3, -10, -17), AR), ("n^2 + n", (2, 6, 12), NE)])
def _(f, t, a):
    d1, d2, r1, r2 = t[1] - t[0], t[2] - t[1], rat(Q(t[1], t[0])), rat(Q(t[2], t[1]))
    ts = ",\\ ".join(map(str, t)) + ",\\ \\ldots"
    no = {AR: (f"Ялгавар тогтмол биш: эхлээд ${d1}$, дараа нь ${d2}$.", f"The difference is not constant: first ${d1}$, then ${d2}$."),
          GE: (f"Харьцаа тогтмол биш: эхлээд ${r1}$, дараа нь ${r2}$.", f"The ratio is not constant: first ${r1}$, then ${r2}$."),
          NE: ("Эхний гурван гишүүнийг бичиж, ялгавар ба харьцааг шалгаарай.", "Write three terms and check the differences and the ratios."),
          BO: ("Хоёулаа гэвэл ялгавар ч, харьцаа ч тогтмол байх ёстой. Эхний гурван гишүүнийг бичиж шалгаарай.", "For both, the difference and the ratio must each be constant. Write three terms to check.")}
    end = {GE: (f"Харьцаа нь тогтмол ${r1}$.", f"The ratio is always ${r1}$."), AR: (f"Ялгавар нь тогтмол ${d1}$.", f"The difference is always ${d1}$."),
           NE: (f"Ялгавар нь ${d1}$ ба ${d2}$, харьцаа нь ${r1}$ ба ${r2}$. Аль нь ч тогтмол биш.", f"The differences are ${d1}$ and ${d2}$, the ratios ${r1}$ and ${r2}$. Neither is constant.")}[a]
    return P(f"$a_n = {f}$ дараалал арифметик прогресс үү, геометр прогресс үү, хоёулаа юу, эсвэл аль нь ч биш үү?", f"Is the sequence $a_n = {f}$ arithmetic, geometric, both or neither?",
             a, [(x, "type", no[x]) for x in (AR, GE, NE, BO) if x != a], (f"Гишүүд нь ${ts}$. {end[0]}", f"The terms are ${ts}$. {end[1]}"),
             ("Эхний гурван гишүүнийг бичээрэй.", "Write down the first three terms."),
             [f"Eq({t[1]}**2, {t[0]*t[2]})"] if a is GE else [f"Eq(2*({t[1]}), {t[0]+t[2]})"] if a is AR else [f"Ne({t[1]}**2, {t[0]*t[2]})", f"Ne(2*{t[1]}, {t[0]+t[2]})"])


@C.kind("reverse", 2, [(4, 12), (6, 15), (-4, -6)])
def _(a, b):
    x = Q(a * a, b - 2 * a)
    A1, A2 = lin(1, a), lin(1, b)
    eq = f"x^2 {'-' if a < 0 else '+'} {abs(2*a)}x + {a*a} = x^2 {'-' if b < 0 else '+'} {abs(b)}x"
    ts = f"{rat(x)},\\ {rat(x+a)},\\ {rat(x+b)}"
    return P(f"$x$, ${A1}$, ${A2}$ нь геометр прогрессийн дараалсан гурван гишүүн. $x$-ийг олоорой.", f"$x$, ${A1}$ and ${A2}$ are three consecutive terms of a geometric sequence. Find $x$.",
             m(x), [(m((x + a) / x), "ratio"), (m(x + a), "middle", ("Энэ нь дундах гишүүн.", "That is the middle term.")), (m(-x), "sign", ("Орлуулж шалгаарай. Энэ утгад харьцаанууд тэнцэхгүй.", "Substitute to check. For this value the ratios are not equal."))],
             (f"$({A1})^2 = x({A2})$, ${eq}$, $x = {rat(x)}$. Гишүүд нь ${ts}$.", f"$({A1})^2 = x({A2})$, ${eq}$, $x = {rat(x)}$. The terms are ${ts}$."),
             ("Хөрш гишүүдийн харьцааг тэнцүүлээрэй.", "Set the ratios of neighbouring terms equal."), [f"Eq(({S(x)}+({a}))**2, {S(x)}*({S(x)}+({b})))"])


@C.kind("multi-step", 2, [(3, 2, 1000, True), (5, 3, 1000, True), (800, Q(1, 2), 10, False)])
def _(a, r, lim, up):
    n = next(i for i in range(1, 40) if (gp(a, r, i) > lim if up else gp(a, r, i) < lim))
    v, w = gp(a, r, n), gp(a, r, n - 1)
    return P(f"${gseq(a, r)}$ геометр прогрессийн {W(lim, 'abl')} {'их' if up else 'бага'} эхний гишүүний байрлалын дугаарыг олоорой.",
             f"Find the position of the first term of the geometric sequence ${gseq(a, r)}$ that is {'greater' if up else 'less'} than ${lim}$.",
             m(n), [(m(n - 1), "too-early", (f"$a_{{{n-1}}} = {rat(w)}$. Нөхцөл хараахан биелээгүй.", f"$a_{{{n-1}}} = {rat(w)}$. The condition is not met yet.")), (m(n + 1), "too-late", (f"$a_{{{n}}} = {rat(v)}$ нөхцөлийг аль хэдийн хангасан.", f"$a_{{{n}}} = {rat(v)}$ already meets the condition.")), (m(v), "value")],
             (f"$a_{{{n-1}}} = {rat(w)}$, $a_{{{n}}} = {rat(v)}$. Иймд $n = {n}$.", f"$a_{{{n-1}}} = {rat(w)}$, $a_{{{n}}} = {rat(v)}$. So $n = {n}$."),
             (f"Гишүүд {W(lim, 'abl')} {'их' if up else 'бага'} болтол үргэлжлүүлж бодоорой.", f"Go on until a term is {'greater' if up else 'less'} than ${lim}$."), [f"{S(v)} {'>' if up else '<'} {lim}", f"{S(w)} {'<=' if up else '>='} {lim}"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Арифметик цуваа", "Arithmetic series"),
         ("Эхний $n$ гишүүний нийлбэрийг $S_n$ гэж тэмдэглэнэ.", "$S_n$ is the sum of the first $n$ terms."),
         ("Арифметик прогрессийн гишүүдийн нийлбэрийг олж, нийлбэрээс гишүүний тоо ба гишүүнийг сэргээх.", "Find the sum of an arithmetic series, and recover the number of terms or a term from the sum."),
         ("$S_n = \\frac{n(a_1 + a_n)}{2}$: гишүүний тоо үржих нь дундаж.", "$S_n = \\frac{n(a_1 + a_n)}{2}$: the number of terms times their average."))


@D.kind("direct", 2, [(7, 4, 83), (50, -3, -10), (Q(1, 2), Q(1, 2), 12)])
def _(a, d, z):
    n = int((z - a) / Q(d)) + 1
    s, h = n * (Q(a) + z) / 2, (Q(a) + z) / 2
    txt = plus([Q(a), Q(a) + d, Q(a) + 2 * d]) + (f" + {z}" if z > 0 else f" + ({z})")
    return P(f"Арифметик цувааны нийлбэрийг олоорой: ${txt}$.", f"Find the sum of the arithmetic series ${txt}$.",
             m(s), [(m((n - 1) * h), "count", (f"Гишүүний тоо ${n-1}$ биш, ${n}$. Алхмын тоон дээр нэгийг нэмнэ.", f"There are ${n}$ terms, not ${n-1}$. Add one to the number of steps.")), (m(2 * s), "not-half"),
                    (m((n + 1) * h), "count", (f"Гишүүний тоо ${n+1}$ биш, ${n}$.", f"There are ${n}$ terms, not ${n+1}$."))],
             (f"$n = \\frac{{{z} - {rat(a)}}}{{{rat(d)}}} + 1 = {n}$. $S_{{{n}}} = \\frac{{{n} \\cdot ({rat(a)} + {par(z)})}}{{2}} = {rat(s)}$.",) * 2,
             ("Эхлээд хэдэн гишүүн байгааг олоорой.", "Find how many terms there are first."), [f"Eq({S(a)}+{n-1}*{S(d)}, {z})", f"Eq(Rational({n},2)*({S(a)}+{z}), {S(s)})"])


def _pile():
    pts, obj = {}, []
    for row, k in enumerate((8, 7, 6)):
        for i in range(k):
            pts[f"c{row}{i}"] = (row * 0.5 + i, row * 0.866)
            obj.append(circle(f"c{row}{i}", 0.5))
    return geo_fig(pts, obj, height=120)


@D.kind("figure", 3, [(20, 132), (12, 63), (18, 105)])
def _(b, t):
    n = next(i for i in range(1, b + 1) if i * (2 * b + 1 - i) == 2 * t)
    o = 2 * b + 1 - n
    eq = f"$S_n = \\frac{{n({2*b+1} - n)}}{{2}} = {t}$, $n^2 - {2*b+1}n + {2*t} = 0$"
    return P(f"Хоолойнуудыг зурагт үзүүлсэн журмаар овоолжээ. Дээшлэх тусам эгнээ бүр нэг хоолойгоор цөөрнө. Хамгийн доод эгнээнд ${b}$, нийт ${t}$ хоолой байгаа бол хэдэн эгнээ байгаа вэ?",
             f"Pipes are stacked in the way the figure shows, with one pipe fewer in every higher row. The bottom row has ${b}$ pipes and there are ${t}$ pipes in all. How many rows are there?",
             m(n), [(m(o), "domain", (f"${o}$ эгнээтэй бол дээд эгнээнд ${b-o+1}$ хоолой байх болно. Энэ боломжгүй.", f"With ${o}$ rows the top row would have ${b-o+1}$ pipes, which is impossible.")),
                    (m(b - n + 1), "value", ("Энэ нь хамгийн дээд эгнээний хоолойн тоо.", "That is the number of pipes in the top row.")),
                    (m(n + 1), "long-sum", (f"${n+1}$ эгнээнд ${t + b - n}$ хоолой орно.", f"${n+1}$ rows would hold ${t + b - n}$ pipes."))],
             (f"{eq}, $n = {n}$ эсвэл $n = {o}$. $n \\le {b}$ тул $n = {n}$.", f"{eq}, $n = {n}$ or $n = {o}$. Since $n \\le {b}$, $n = {n}$."),
             (f"$a_1 = {b}$, $d = -1$. Нийлбэрийн томьёог ашиглаарай.", f"$a_1 = {b}$, $d = -1$. Use the sum formula."), [f"Eq({n}*({2*b+1}-{n}), {2*t})", f"{o} > {b}"], fig=_pile())


def _stairs(w):
    pts, obj = {}, []
    for row, k in enumerate(w):
        for i in range(k + 1):
            pts[f"a{row}_{i}"], pts[f"b{row}_{i}"] = (i, -row), (i, -row - 1)
            obj.append(seg(f"a{row}_{i}", f"b{row}_{i}"))
        obj += [seg(f"a{row}_0", f"a{row}_{k}"), seg(f"b{row}_0", f"b{row}_{k}")]
    return geo_fig(pts, obj, height=150)


@D.kind("figure", 2, [(1, 1, 40), (1, 2, 30), (2, 2, 25)])
def _(a, d, n):
    v, z = sa(a, d, n), ap(a, d, n)
    return P(f"Нэгж квадратуудаар хийсэн дүрсийн эхний дөрвөн мөрийг зурагт үзүүлэв. Мөрүүдийг ижил журмаар үргэлжлүүлж ${n}$ мөртэй болгоход нийт хэдэн нэгж квадрат хэрэгтэй вэ?",
             f"The figure shows the first four rows of a shape made of unit squares. The rows go on in the same way. How many unit squares are needed for ${n}$ rows?",
             m(v), [(m(z), "term-not-sum", ("Энэ нь зөвхөн сүүлийн мөрийн квадратын тоо.", "That is only the number of squares in the last row.")), (m(2 * v), "not-half"),
                    (m(Q(n) * (a + z + d) / 2), "steps", (f"Сүүлийн мөрөнд ${rat(z+d)}$ биш, ${rat(z)}$ квадрат бий.", f"The last row has ${rat(z)}$ squares, not ${rat(z+d)}$."))],
             (f"$a_1 = {a}$, $d = {d}$, $a_{{{n}}} = {rat(z)}$. $S_{{{n}}} = \\frac{{{n} \\cdot ({a} + {rat(z)})}}{{2}} = {rat(v)}$.",) * 2,
             ("Мөр бүрийн квадратыг тоолоод дүрмийг нь олоорой.", "Count the squares in each row and find the rule."), [f"Eq({a}+{d}*{n-1}, {z})", f"Eq({n}*({a}+{z}), {2*v})"], fig=_stairs([int(ap(a, d, i)) for i in (1, 2, 3, 4)]))


@D.kind("reverse", 3, [("2n^2 + 3n", 2, 3), ("3n^2 - 2n", 3, -2), ("20n - n^2", -1, 20)])
def _(f, A2, b):
    a1, s2 = A2 + b, 4 * A2 + 2 * b
    return P(f"Арифметик прогрессийн эхний $n$ гишүүний нийлбэр $S_n = {f}$. $a_n$ гишүүний томьёог хураангуй хэлбэрээр бичээрэй.", f"The sum of the first $n$ terms of an arithmetic sequence is $S_n = {f}$. Write the formula for $a_n$ in its simplest form.",
             f"$a_n = {lin(2*A2, b-A2, 'n')}$", [(f"$a_n = {lin(2*A2, b, 'n')}$", "first", (f"$a_1 = S_1 = {a1}$ байх ёстой. $n = 1$ орлуулж шалгаарай.", f"It should give $a_1 = S_1 = {a1}$. Put in $n = 1$ to check.")),
                                                (f"$a_n = {lin(A2, b, 'n')}$", "average", ("Энэ нь $\\frac{S_n}{n}$, эхний $n$ гишүүний дундаж.", "That is $\\frac{S_n}{n}$, the average of the first $n$ terms.")),
                                                (f"$a_n = {lin(2*A2, b+A2, 'n')}$", "position", ("Энэ нь $S_{n+1} - S_n$, дараагийн гишүүн.", "That is $S_{n+1} - S_n$, the next term."))],
             (f"$a_1 = S_1 = {a1}$, $S_2 = {s2}$, $a_2 = {s2} - {par(a1)} = {s2-a1}$. $d = {2*A2}$, $a_n = {lin(2*A2, b-A2, 'n')}$.",) * 2,
             ("$a_1 = S_1$, $a_2 = S_2 - S_1$.",) * 2, [f"Eq({2*A2}*7+{b-A2}, ({A2}*49+{b}*7)-({A2}*36+{b}*6))", f"Eq({2*A2}+{b-A2}, {a1})"])


@D.kind("multi-step", 2, [
    ("$7$-д хуваагддаг бүх хоёр оронтой тооны нийлбэрийг олоорой.", "Find the sum of all two-digit numbers divisible by $7$.", 728,
     [(735, "$7$ нь хоёр оронтой тоо биш.", "$7$ is not a two-digit number."), (630, "Сүүлийн тоо $98$-ыг нэмээгүй байна.", "The last number, $98$, was left out."), (672, "Гишүүний тоо $12$ биш, $13$.", "There are $13$ terms, not $12$.")],
     "$\\frac{98 - 14}{7} + 1 = 13$. $\\frac{13 \\cdot (14 + 98)}{2} = 728$.", ["Eq(14+12*7, 98)", "Eq(13*(14+98), 2*728)"]),
    ("$1$-ээс $100$ хүртэлх натурал тоонуудаас $5$-д хуваагддаггүй бүх тооны нийлбэрийг олоорой.", "Find the sum of the whole numbers from $1$ to $100$ that are not divisible by $5$.", 4000,
     [(5050, "$5$-д хуваагддаг тоонуудыг хасаагүй байна.", "The multiples of $5$ were not taken away."), (1050, "Энэ нь $5$-д хуваагддаг тоонуудын нийлбэр.", "That is the sum of the multiples of $5$."), (4100, "$100$ ч бас $5$-д хуваагдана.", "$100$ is a multiple of $5$ too.")],
     "$\\frac{100 \\cdot 101}{2} = 5050$. $\\frac{20 \\cdot (5 + 100)}{2} = 1050$. $5050 - 1050 = 4000$.", ["Eq(100*101, 2*5050)", "Eq(20*105, 2*1050)", "Eq(5050-1050, 4000)"]),
    ("$50$-д хуваагддаг бүх гурван оронтой тооны нийлбэрийг олоорой.", "Find the sum of all three-digit numbers divisible by $50$.", 9450,
     [(10450, "$1000$ нь гурван оронтой тоо биш.", "$1000$ is not a three-digit number."), (9500, "$50$ нь гурван оронтой тоо биш.", "$50$ is not a three-digit number."), (8925, "Гишүүний тоо $17$ биш, $18$.", "There are $18$ terms, not $17$.")],
     "$\\frac{950 - 100}{50} + 1 = 18$. $\\frac{18 \\cdot (100 + 950)}{2} = 9450$.", ["Eq(100+17*50, 950)", "Eq(18*1050, 2*9450)"])])
def _(mn, en, v, w, s, chk):
    return P(mn, en, mb(v), [(mb(x), "count", (a, b)) for x, a, b in w], (s, s),
             ("Бүх тооны нийлбэрээс $5$-д хуваагддаг тоонуудын нийлбэрийг хасаарай.", "Take the sum of the multiples of $5$ away from the sum of all the numbers.") if v == 4000 else ("Тоонуудыг арифметик прогресс болгон бичээд хэдэн гишүүнтэйг нь олоорой.", "Write the numbers as an arithmetic sequence and count its terms."), chk)


@D.kind("reverse", 2, [(15, 300), (21, 63), (9, -36)])
def _(n, s):
    k, v = (n + 1) // 2, Q(s, n)
    return P(f"Арифметик прогрессийн эхний ${n}$ гишүүний нийлбэр ${s}$. $a_{{{k}}}$ гишүүнийг олоорой.", f"The first ${n}$ terms of an arithmetic sequence add up to ${s}$. Find $a_{{{k}}}$.",
             m(v), [(m(Q(s, k)), "count", ("Байрлалын дугаарт биш, гишүүний тоонд хуваана.", "Divide by the number of terms, not by the position.")), (m(2 * v), "not-half", ("Энэ нь эхний ба сүүлийн гишүүний нийлбэр. Дундах гишүүн түүний хагас.", "That is the sum of the first and last terms. The middle term is half of it.")),
                    (m(Q(s, n - 1)), "count", ("Алхмын тоонд хуваажээ. Гишүүний тоонд хуваана.", "It was divided by the number of steps. Divide by the number of terms."))],
             (f"$a_{{{k}}}$ нь дундах гишүүн тул дундажтай тэнцүү: $\\frac{{{s}}}{{{n}}} = {rat(v)}$.", f"$a_{{{k}}}$ is the middle term, so it equals the average: $\\frac{{{s}}}{{{n}}} = {rat(v)}$."),
             (f"$a_{{{k}}}$ гишүүний өмнө ба хойно хэдэн гишүүн байгааг жишээрэй.", f"Compare how many terms stand before and after $a_{{{k}}}$."), [f"Eq({n}*{S(v)}, {s})", f"Eq({k}-1, {n}-{k})"])


@D.kind("modelling", 3, [(2000, 500, 50000), (1000, 1000, 100000), (5000, 2000, 100000)])
def _(a, d, lim):
    n = next(i for i in range(1, 200) if sa(a, d, i) > lim)
    k = next(i for i in range(1, 400) if ap(a, d, i) > lim)
    s, t = sa(a, d, n), sa(a, d, n - 1)
    f = f"$S_n = {big(d//2)}n^2 + {big(a - d//2)}n$. $S_{{{n-1}}} = {big(t)}$, $S_{{{n}}} = {big(s)}$."
    return P(f"Анударь эхний долоо хоногт ${big(a)}$ төгрөг хадгалж, дараагийн долоо хоног бүрд өмнөх долоо хоногийнхоос ${big(d)}$ төгрөгөөр илүү хийнэ. Нийт хадгаламж нь ${big(lim)}$ төгрөгөөс давахад хамгийн багадаа хэдэн долоо хоног хэрэгтэй вэ?",
             f"Anudari saves ${big(a)}$ tugrugs in the first week and then puts in ${big(d)}$ tugrugs more every week than the week before. What is the smallest number of weeks after which her total savings are more than ${big(lim)}$ tugrugs?",
             m(n), [(m(n - 1), "too-early", (f"$S_{{{n-1}}} = {big(t)}$. Хараахан даваагүй.", f"$S_{{{n-1}}} = {big(t)}$. That is not enough yet.")), (m(k), "term-not-sum", ("Энэ үед нэг долоо хоногт хийх мөнгө нь давна. Нийт хадгаламж үүнээс эрт давна.", "That is when a single deposit is more than this. The total gets there earlier.")),
                    (m(n + 1), "too-late", (f"$S_{{{n}}} = {big(s)}$ аль хэдийн давсан.", f"$S_{{{n}}} = {big(s)}$ is already more."))],
             (f"{f} Иймд ${n}$ долоо хоног.", f"{f} So it takes ${n}$ weeks."),
             ("Нийт хадгаламж нь арифметик цувааны нийлбэр.", "The total is the sum of an arithmetic series."), [f"{s} > {lim}", f"{t} <= {lim}", f"Eq({d//2}*{n}**2+{a-d//2}*{n}, {s})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Геометр цуваа", "Geometric series"),
         ("$r \\ne 1$ үед $S_n = \\frac{a_1(r^n - 1)}{r - 1}$.", "For $r \\ne 1$, $S_n = \\frac{a_1(r^n - 1)}{r - 1}$."),
         ("Геометр прогрессийн эхний $n$ гишүүний нийлбэрийг олж, урвуу бодлого, загварт хэрэглэх.", "Find the sum of the first $n$ terms of a geometric sequence, and use it backwards and in models."),
         ("$a_1$, $r$, $n$ гурвыг эхлээд тодорхойлоод нийлбэрийн томьёонд орлуулна.", "Settle $a_1$, $r$ and $n$ first, then use the sum formula."))


def sumtex(a, r, n):
    r = Q(r)
    if r > 1:
        return f"\\frac{{{rat(a)}({rat(r)}^{{{n}}} - 1)}}{{{rat(r)} - 1}}"
    return f"\\frac{{{rat(a)} \\cdot \\left(1 - {base(r)}^{{{n}}}\\right)}}{{1 - {fac(r)}}}"


@E.kind("stripped-drill", 1, [(3, 2, 7), (2, -3, 6), (54, Q(1, 3), 5)])
def _(a, r, n):
    v, z, t = sg_(a, r, n), gp(a, r, n), gsum(a, r)
    return P(f"${t}$ геометр цувааны эхний ${n}$ гишүүний нийлбэрийг олоорой.", f"For the geometric series ${t}$ find the sum of the first ${n}$ terms.",
             m(v), [(m(z), "term-not-sum"), (m(sg_(a, r, n - 1)), "short-sum", (f"Томьёонд $r^{{{n-1}}}$ биш, $r^{{{n}}}$ орно.", f"The formula has $r^{{{n}}}$, not $r^{{{n-1}}}$.")), (m(n * (a + z) / 2), "gauss")],
             (f"$r = {rat(r)}$, $S_{{{n}}} = {sumtex(a, r, n)} = {rat(v)}$.",) * 2, ("Эхлээд харьцааг олоорой.", "Find the ratio first."),
             [f"Eq({'+'.join('('+S(gp(a, r, i))+')' for i in range(1, n+1))}, {S(v)})"])


@E.kind("reverse", 2, [(3, 2, 1533, 9, "3(2^n - 1)"), (2, 3, 2186, 7, "3^n - 1"), (5, -2, -425, 8, "\\frac{5(1 - (-2)^n)}{3}")])
def _(a, r, s, n, f):
    t, pw = gsum(a, r), r ** n
    near = lambda k: (f"$S_{{{k}}} = {rat(sg_(a, r, k))}$. Орлуулж шалгаарай.", f"$S_{{{k}}} = {rat(sg_(a, r, k))}$. Substitute to check.")
    return P(f"${t}$ геометр цувааны эхний $n$ гишүүний нийлбэр ${s}$. $n$-ийг олоорой.", f"The first $n$ terms of the geometric series ${t}$ have the sum ${s}$. Find $n$.",
             m(n), [(m(n - 1), "position", near(n - 1)), (m(pw), "power", ("Энэ нь $r^n$ зэргийн утга. Илтгэгчийг нь олно.", "That is the value of $r^n$. Find the exponent.")), (m(n + 1), "position", near(n + 1))],
             (f"$S_n = {f} = {s}$, ${par(r)}^n = {pw}$, $n = {n}$.",) * 2, ("Нийлбэрийн томьёоноос $r^n$ зэргийг олоорой.", "Solve the sum formula for $r^n$."), [f"Eq({S(sg_(a, r, n))}, {s})", f"Eq(({r})**{n}, {pw})"])


@E.kind("find-the-mistake", 2, [(4, 3, 5), (7, 2, 6), (1, 5, 4)])
def _(a, r, n):
    bad, v, t = sg_(a, r, n - 1), sg_(a, r, n), gsum(a, r)
    f = lambda k: f"\\frac{{{'' if a == 1 else a}{'(' if a > 1 else ''}{r}^{{{k}}} - 1{')' if a > 1 else ''}}}{{{r} - 1}}"
    return P(f"Золзаяа ${t}$ цувааны эхний ${n}$ гишүүний нийлбэрийг ${f(n-1)} = {rat(bad)}$ гэж бодов. Алдааг засаж, зөв нийлбэрийг олоорой.",
             f"Zolzaya worked out the sum of the first ${n}$ terms of ${t}$ as ${f(n-1)} = {rat(bad)}$. Correct the mistake and find the right sum.",
             m(v), [(m(bad), "short-sum", (f"Энэ нь зөвхөн эхний ${n-1}$ гишүүний нийлбэр.", f"That is the sum of only the first ${n-1}$ terms.")), (m(gp(a, r, n)), "term-not-sum"), (m(sg_(a, r, n + 1)), "long-sum")],
             (f"Нийлбэрийн томьёонд $r^{{{n}}}$ орно: $S_{{{n}}} = {f(n)} = {rat(v)}$.", f"The sum formula has $r^{{{n}}}$: $S_{{{n}}} = {f(n)} = {rat(v)}$."),
             ("$n = 1$ үед томьёо $a_1$ өгөх ёстой. Илтгэгчийг шалгаарай.", "For $n = 1$ the formula has to give $a_1$. Check the exponent."), [f"Eq({'+'.join(str(gp(a, r, i)) for i in range(1, n+1))}, {v})"])


def _tree(r):
    pts, obj = {"o": (0, 0)}, [circle("o", 0.16, fill=True)]
    w = {2: 1.0, 3: 0.75, 4: 0.6}[r]
    for i in range(r):
        x = (i - (r - 1) / 2) * r * w
        pts[f"a{i}"] = (x, -1.1)
        obj += [seg("o", f"a{i}"), circle(f"a{i}", 0.16, fill=True)]
        for j in range(r):
            pts[f"b{i}{j}"] = (x + (j - (r - 1) / 2) * w, -2.2)
            obj += [seg(f"a{i}", f"b{i}{j}"), circle(f"b{i}{j}", 0.16, fill=True)]
    return geo_fig(pts, obj, height=150)


@E.kind("figure", 2, [(2, 8), (3, 6), (4, 5)])
def _(r, n):
    v, z = sg_(1, r, n), gp(1, r, n)
    return P(f"Сарнай нэг мэдээг ${r}$ хүнд дамжуулав. Мэдээ авсан хүн бүр хараахан мэдээгүй ${r}$ хүнд дамжуулна. Зурагт эхний гурван түвшнийг үзүүлэв. ${n}$ түвшинтэй болоход Сарнайг оруулаад нийт хэдэн хүн мэдээг мэдэх вэ?",
             f"Sarnai passes a piece of news to ${r}$ people. Everyone who hears it passes it to ${r}$ people who do not know it yet. The figure shows the first three levels. With ${n}$ levels, how many people know the news, counting Sarnai?",
             m(v), [(m(z), "term-not-sum", ("Энэ нь зөвхөн сүүлийн түвшний хүний тоо.", "That is only the last level.")), (m(v - 1), "no-first", ("Сарнайг өөрийг нь тоолоогүй байна.", "Sarnai herself was not counted.")),
                    (m(sg_(1, r, n - 1)), "short-sum", ("Сүүлийн түвшний хүмүүсийг тоолоогүй байна.", "The last level was left out."))],
             (f"$1 + {r} + {r}^2 + \\ldots + {r}^{{{n-1}}} = \\frac{{{r}^{{{n}}} - 1}}{{{r} - 1}} = {rat(v)}$.",) * 2, ("Эхний түвшинд $1$ хүн байна. Дараагийн түвшнүүдийг бичээрэй.", "The first level has $1$ person. Write down the next levels."),
             [f"Eq({'+'.join(str(r**i) for i in range(n))}, {v})"], fig=_tree(r))


FIRST = ("$a_1 = S_1$. $n = 1$ орлуулаарай.", "$a_1 = S_1$. Put in $n = 1$.")
SWAP = ("$a_1$ ба $r$-ийн утгыг сольжээ.", "The values of $a_1$ and $r$ are swapped.")
S12 = ("$\\frac{S_2}{S_1}$ биш, $\\frac{a_2}{a_1}$ харьцааг олно.", "Find the ratio $\\frac{a_2}{a_1}$, not $\\frac{S_2}{S_1}$.")


@E.kind("reverse", 3, [
    ("5(3^n - 1)", 10, 3, 40, [("5", "3", FIRST), ("3", "10", SWAP), ("10", "4", S12)]),
    ("4(2^n - 1)", 4, 2, 12, [("8", "2", ("$n = 1$ орлуулахдаа хаалтан доторх $1$-ийг хасаагүй байна.", "With $n = 1$, the $1$ in the brackets was not subtracted.")), ("2", "4", SWAP), ("4", "3", S12)]),
    ("6\\left(1 - \\left(\\frac{1}{2}\\right)^n\\right)", 3, Q(1, 2), Q(9, 2), [("6", "\\frac{1}{2}", FIRST), ("\\frac{1}{2}", "3", SWAP), ("3", "\\frac{3}{2}", S12)])])
def _(f, a, r, s2, w):
    return P(f"Геометр прогрессийн эхний $n$ гишүүний нийлбэр $S_n = {f}$. $a_1$ ба $r$-ийг олоорой.", f"The sum of the first $n$ terms of a geometric sequence is $S_n = {f}$. Find $a_1$ and $r$.",
             f"$a_1 = {a},\\ r = {rat(r)}$", [(f"$a_1 = {x},\\ r = {y}$", "formula", t) for x, y, t in w],
             (f"$a_1 = S_1 = {a}$, $S_2 = {rat(s2)}$, $a_2 = S_2 - S_1 = {rat(s2-a)}$, $r = \\frac{{a_2}}{{a_1}} = {rat(r)}$.",) * 2, ("$S_1$ ба $S_2$ нийлбэрийг бодоорой.", "Work out $S_1$ and $S_2$."),
             [f"Eq({S(s2)}, {a}+{a}*{S(r)})", f"Eq({S(sg_(a, r, 3))}, {S({10: 130, 4: 28, 3: Q(21, 4)}[a])})"])


@E.kind("explain", 3, [(5, 2, 10), (7, 2, 12), (4, 3, 8)])
def _(a, r, k):
    c = "" if r == 2 else "2"
    why = f"${c}S_{{{k-1}}} = {a}({r}^{{{k-1}}} - 1) = a_{{{k}}} - {a}$."
    return P(f"${gseq(a, r)}$ геометр прогрессийн хувьд $a_{{{k}}} - {c}S_{{{k-1}}}$ утгыг том тоо бодохгүйгээр олоорой.", f"For the geometric sequence ${gseq(a, r)}$ find $a_{{{k}}} - {c}S_{{{k-1}}}$ without working out large numbers.",
             m(a), [("$0$", "cancel", ("Хоёр хэсэг яг тэнцэхгүй. Зэрэг агуулсан хэсэг нь л хураагдана.", "The two parts are not equal. Only the part with the power cancels.")), (m(-a), "sign", ("Хаалт задлахад тэмдэг солигдоно.", "Removing the brackets changes the sign.")),
                    ("$1$", "cancel", (f"Томьёонд $a_1 = {a}$ гэсэн үржүүлэгч бий.", f"The formula has the factor $a_1 = {a}$."))],
             (f"{why} Иймд ялгавар нь ${a}$.", f"{why} So the difference is ${a}$."),
             (f"$S_{{{k-1}}}$ нийлбэрийг томьёогоор бичээд $a_{{{k}}}$ гишүүнтэй жишээрэй.", f"Write $S_{{{k-1}}}$ with the formula and compare it with $a_{{{k}}}$."), [f"Eq({gp(a, r, k)}-{r-1}*{sg_(a, r, k-1)}, {a})"])


@E.kind("modelling", 3, [(1000000, 10, 3), (100000, 20, 3), (200000, 10, 4)])
def _(p, i, n):
    q = 1 + Q(i, 100)
    v = sum(p * q ** k for k in range(1, n + 1))
    qs = f"{float(q):g}"
    body = f"{big(p)} \\cdot ({' + '.join([qs] + [f'{qs}^{k}' for k in range(2, n+1)])}) = {big(v)}"
    return P(f"Наранцэцэг жил бүрийн эхэнд банкны дансандаа ${big(p)}$ төгрөг хийнэ. Банк жилийн эцэс бүрд дансан дахь бүх мөнгөнд ${i}\\%$-ийн хүү нэмдэг. ${n}$ дахь жилийн эцэст дансанд хэдэн төгрөг байх вэ?".replace("$3$ дахь", "Гурав дахь").replace("$4$ дахь", "Дөрөв дэх"),
             f"Narantsetseg pays ${big(p)}$ tugrugs into a bank account at the start of every year. At the end of each year the bank adds ${i}\\%$ interest on all the money in the account. How many tugrugs are in the account at the end of the {({3: 'third', 4: 'fourth'})[n]} year?",
             mb(v), [(mb(p * n * q), "simple", ("Хийсэн мөнгө бүрд ганц удаа хүү бодожээ. Түрүүлж хийсэн мөнгөнд хүү олон удаа нэмэгдэнэ.", "Every payment was given interest only once. The earlier ones earn it several times.")),
                     (mb(v / q), "shift", ("Сүүлийн хүүг нэмээгүй байна. Жилийн эцэст дансан дахь бүх мөнгөнд хүү нэмэгдэнэ.", "The last interest is missing. At the end of the year all the money earns interest.")), (mb(p * q ** n), "single", ("Энэ нь зөвхөн эхний жилд хийсэн мөнгөнөөс гарсан дүн.", "That is what only the first year's payment has become."))],
             (f"${body}$ төгрөг.", f"${body}$ tugrugs."),
             ("Жил бүр хийсэн мөнгөнд хэдэн удаа хүү нэмэгдэхийг тус тусад нь бичээрэй.", "For each year's payment, write down how many times it earns interest."), [f"Eq({p}*({'+'.join(f'({S(q)})**{k}' for k in range(1, n+1))}), {v})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 3, ("Төгсгөлгүй геометр цуваа", "Infinite geometric series"),
          ("$|r| < 1$ үед цуваа нийлнэ.", "The series converges when $|r| < 1$."),
          ("Цуваа нийлэх эсэхийг шалгаж, төгсгөлгүй нийлбэрийг олох, түүнийг дүрс, бутархай, загварт хэрэглэх.", "Check whether a series converges, find its infinite sum, and use it for shapes, decimals and models."),
          ("$S = \\frac{a_1}{1 - r}$, гэхдээ эхлээд $|r| < 1$ эсэхийг шалгана.", "$S = \\frac{a_1}{1 - r}$, but check $|r| < 1$ first."))


def inftex(a, r):
    return f"\\frac{{{rat(a)}}}{{1 - {fac(r)}}}"


@G_.kind("stripped-drill", 2, [(12, Q(1, 3)), (10, Q(-1, 2)), (8, Q(3, 4))])
def _(a, r):
    v, t = inf(a, r), gsum(a, r)
    return P(f"${t}$ төгсгөлгүй геометр цувааны нийлбэрийг олоорой.", f"What is the sum of the infinite geometric series ${t}$?",
             m(v), [(m(a / (1 + r)), "sign", ("Хуваарьт $1 + r$ биш, $1 - r$ байна.", "The denominator is $1 - r$, not $1 + r$.")), (m(sg_(a, r, 3)), "partial"), (m(v - a), "no-first")],
             (f"$r = {rat(r)}$, $|r| < 1$. $S = {inftex(a, r)} = {rat(v)}$.",) * 2, ("Харьцааг олоод цуваа нийлэх эсэхийг шалгаарай.", "Find the ratio and check that the series converges."),
             [f"Eq({S(v)}*(1-{S(r)}), {a})"])


@G_.kind("compare", 3, [
    ("1 + \\frac{x}{3} + \\frac{x^2}{9} + \\ldots", "\\frac{x}{3}", "\\left|\\frac{x}{3}\\right| < 1", "-3 < x < 3", "x < 3", "-3 \\le x \\le 3", "-\\frac{1}{3} < x < \\frac{1}{3}", "Харьцаа нь $\\frac{x}{3}$, $3x$ биш.", "The ratio is $\\frac{x}{3}$, not $3x$.", ["Eq(Rational(3,1)/3, 1)", "Eq(Rational(-3,1)/3, -1)"]),
    ("1 + 2x + 4x^2 + \\ldots", "2x", "|2x| < 1", "-\\frac{1}{2} < x < \\frac{1}{2}", "x < \\frac{1}{2}", "-\\frac{1}{2} \\le x \\le \\frac{1}{2}", "-2 < x < 2", "Харьцаа нь $2x$, $\\frac{x}{2}$ биш.", "The ratio is $2x$, not $\\frac{x}{2}$.", ["Eq(2*Rational(1,2), 1)", "Eq(2*Rational(-1,2), -1)"]),
    ("1 + (x - 2) + (x - 2)^2 + \\ldots", "x - 2", "|x - 2| < 1", "1 < x < 3", "x < 3", "1 \\le x \\le 3", "-1 < x < 1", "Энэ нь $r$-ийн утгын муж. $r = x - 2$ гэдгээс $x$-ийг олно.", "That is the range of $r$. Use $r = x - 2$ to find $x$.", ["Eq(3-2, 1)", "Eq(1-2, -1)"])])
def _(t, r, c, a, w1, w2, w3, wm, we, chk):
    return P(f"$x$-ийн ямар утгуудад ${t}$ төгсгөлгүй геометр цуваа нийлэх вэ? Давхар тэнцэтгэл бишээр бичээрэй.", f"For what values of $x$ does the infinite geometric series ${t}$ converge? Write a double inequality.",
             m(a), [(m(w1), "one-side", ("Харьцаа $-1$-ээс их байх ёстой. Доод хилийг орхижээ.", "The ratio must also be greater than $-1$. The lower limit is missing.")), (m(w2), "domain", ("$r = 1$ ба $r = -1$ үед цуваа нийлэхгүй.", "The series does not converge for $r = 1$ or $r = -1$.")), (m(w3), "ratio", (wm, we))],
             (f"$r = {r}$. ${c}$ байх ёстой тул ${a}$.", f"$r = {r}$. We need ${c}$, so ${a}$."), ("Харьцааг $x$-ээр илэрхийлж, $|r| < 1$ нөхцөлийг бичээрэй.", "Write the ratio in terms of $x$ and use $|r| < 1$."), chk)


@G_.kind("reverse", 2, [(6, 15), (10, 8), (9, 12)])
def _(a, s):
    r = 1 - Q(a, s)
    return P(f"Төгсгөлгүй геометр цувааны эхний гишүүн ${a}$, нийлбэр нь ${s}$. Харьцааг олоорой.", f"An infinite geometric series has first term ${a}$ and sum ${s}$. Find its ratio.",
             m(r), [(m(1 - r), "unfinished", ("Энэ нь $1 - r$ ялгаврын утга.", "That is the value of $1 - r$.")), (m(-r), "sign"), (m(1 / (1 - r)), "upside-down", ("Нийлбэрийг эхний гишүүнд хуваажээ. $1 - r$ нь үүний урвуу тоо.", "The sum was divided by the first term. $1 - r$ is the reciprocal of that."))],
             (f"$\\frac{{{a}}}{{1 - r}} = {s}$, $1 - r = {rat(Q(a, s))}$, $r = {rat(r)}$.",) * 2, ("Нийлбэрийн томьёоноос $1 - r$ ялгаврыг олоорой.", "Solve the sum formula for $1 - r$."), [f"Eq({a}, {s}*(1-{S(r)}))", f"Abs({S(r)}) < 1"])


@G_.kind("multi-step", 2, [
    ("0.363636\\ldots", Q(4, 11), "\\frac{36}{100}", "\\frac{1}{100}", "\\frac{36}{99}", "Rational(36,99)", [(Q(9, 25), "Зөвхөн эхний $36$-г авчээ. Цифрүүд цааш давтагдана.", "Only the first $36$ was used. The digits go on."), (Q(2, 5), "Давтагдах хэсэг хоёр оронтой тул $r = \\frac{1}{100}$.", "The repeating block has two digits, so $r = \\frac{1}{100}$."), (Q(4, 111), "Давтагдах хэсэг хоёр оронтой тул хуваарь нь $999$ биш, $99$.", "The repeating block has two digits, so the denominator is $99$, not $999$.")]),
    ("0.2777\\ldots", Q(5, 18), "\\frac{7}{100}", "\\frac{1}{10}", "\\frac{2}{10} + \\frac{7}{90}", "Rational(2,10)+Rational(7,90)", [(Q(3, 11), "$2$ давтагдахгүй. Зөвхөн $7$ давтагдана.", "The $2$ does not repeat. Only the $7$ does."), (Q(277, 1000), "Цифрүүдийг гурван оронгоор таслажээ. Цааш давтагдана.", "The digits were cut off after three places. They go on."), (Q(44, 45), "Эхний $7$ нь зууны нэгийн оронд байна. $a_1 = \\frac{7}{100}$.", "The first $7$ is in the hundredths place. $a_1 = \\frac{7}{100}$.")]),
    ("0.135135135\\ldots", Q(5, 37), "\\frac{135}{1000}", "\\frac{1}{1000}", "\\frac{135}{999}", "Rational(135,999)", [(Q(27, 200), "Зөвхөн эхний $135$-ыг авчээ. Цифрүүд цааш давтагдана.", "Only the first $135$ was used. The digits go on."), (Q(3, 22), "Давтагдах хэсэг гурван оронтой тул $r = \\frac{1}{1000}$.", "The repeating block has three digits, so $r = \\frac{1}{1000}$."), (Q(15, 11), "Хариу нь $1$-ээс их гарчээ. Хуваарь нь $99$ биш, $999$.", "The result is greater than $1$. The denominator is $999$, not $99$.")])])
def _(t, v, a, r, mid, chk, w):
    pre = ("Давтагдах хэсгийн хувьд ", "For the repeating part ") if "2777" in t else ("", "")
    s = f"$a_1 = {a}$, $r = {r}$. ${t} = {mid} = {rat(v)}$."
    return P(f"${t}$ төгсгөлгүй аравтын бутархайг геометр цуваа ашиглан энгийн бутархай болгоорой. Хариуг хураагдашгүй хэлбэрээр бичээрэй.", f"Use a geometric series to write the repeating decimal ${t}$ as a fraction in lowest terms.",
             m(v), [(m(x[0]), "decimal", x[1:]) for x in w], (pre[0] + s, pre[1] + s), ("Давтагдах хэсэг бүр нь геометр прогрессийн нэг гишүүн.", "Every repeating block is one term of a geometric sequence."), [f"Eq({chk}, {S(v)})"])


def _part_fig(k):
    pts, obj = {}, []
    frame = {"A": (0, 0), "B": (8, 0), "C": (8, 8), "D": (0, 8)}
    if k == "quarter":
        x, s = 0.0, 8.0
        for i in range(5):
            h = s / 2
            pts.update({f"a{i}": (x, x), f"b{i}": (x + h, x), f"c{i}": (x + h, x + h), f"d{i}": (x, x + h), f"e{i}": (x + s, x + h), f"f{i}": (x + h, x + s)})
            obj += [polygon(f"a{i}", f"b{i}", f"c{i}", f"d{i}", fill=True), seg(f"d{i}", f"e{i}"), seg(f"b{i}", f"f{i}")]
            x, s = x + h, h
    elif k == "half":
        x, y, w, h = 0.0, 0.0, 8.0, 8.0
        for i in range(8):
            if i % 2 == 0:
                (bx, by, bw, bh), (x, w) = (x, y, w / 2, h), (x + w / 2, w / 2)
            else:
                (bx, by, bw, bh), h = (x, y + h / 2, w, h / 2), h / 2
            pts.update({f"a{i}": (bx, by), f"b{i}": (bx + bw, by), f"c{i}": (bx + bw, by + bh), f"d{i}": (bx, by + bh)})
            obj.append(polygon(f"a{i}", f"b{i}", f"c{i}", f"d{i}", **({"fill": True} if i % 2 == 0 else {})))
    else:
        c = list(frame.values())
        for i in range(8):
            pts.update({f"n{i}{j}": p for j, p in enumerate(c)})
            obj.append(polygon(*[f"n{i}{j}" for j in range(4)], fill=True if i % 2 == 0 else "paper"))
            c = [((c[j][0] + c[(j + 1) % 4][0]) / 2, (c[j][1] + c[(j + 1) % 4][1]) / 2) for j in range(4)]
        return geo_fig(pts, obj, height=170)
    pts.update(frame)
    return geo_fig(pts, obj + [polygon("A", "B", "C", "D")], height=170)


@G_.kind("figure", 3, [
    ("quarter", 48, Q(1, 4), Q(1, 4), "Квадратыг тэнцүү дөрвөн квадратад хувааж, зүүн доод квадратыг буджээ. Баруун дээд квадратад мөн ингэж, үйлдлийг төгсгөлгүй давтана.", "A square is cut into four equal squares and the lower left one is shaded. The same is done to the upper right one, and so on without end."),
    ("half", 36, Q(1, 2), Q(1, 4), "Квадратыг хоёр тэнцүү хувааж, зүүн талыг буджээ. Баруун талыг дахин хоёр тэнцүү хувааж, дээд хэсгийг будалгүй үлдээв. Доод хэсэгт энэ хоёр алхмыг төгсгөлгүй давтана.", "A square is halved and the left half is shaded. The right half is halved again and its upper part is left white. The same two steps are repeated in the lower part without end."),
    ("nest", 60, Q(1, 2), Q(1, 4), "Квадратын талуудын дундаж цэгийг холбож дотор нь дараагийн квадратыг зурна. Үйлдлийг төгсгөлгүй давтаж, дараалсан хоёр квадратын хоорондох хэсгийг нэг алгасаж буджээ. Хамгийн гадна талын хэсэг будагдсан.", "The midpoints of the sides of a square are joined to make the next square, and so on without end. The parts between neighbouring squares are shaded one by one, skipping every second part and starting with the outermost.")])
def _(k, T, first, r, mn, en):
    v, x = T * first / (1 - r), T * first
    s = f"${rat(x)} + {rat(x*r)} + \\ldots$, $r = {rat(r)}$. $S = {inftex(x, r)} = {rat(v)}$."
    return P(f"{mn} Гадна талын квадратын талбай ${T}$ бол будсан хэсгийн нийт талбайг олоорой.", f"{en} The area of the outer square is ${T}$. Find the total shaded area.",
             m(v), [(m(x), "partial", ("Энэ нь зөвхөн хамгийн том будсан хэсэг.", "That is only the largest shaded part.")), (m(T - v), "complement", ("Энэ нь будаагүй хэсгийн талбай.", "That is the white area.")),
                    (m(x * (1 + r)), "partial", ("Зөвхөн хамгийн том хоёр хэсгийг нэмжээ. Цаашид ч үргэлжилнэ.", "Only the two largest parts were added. There are more."))],
             (f"Будсан хэсгүүдийн талбай: {s}", f"The areas of the shaded parts: {s}"),
             ("Хамгийн том будсан хэсгийг дараагийн будсан хэсэгтэй жишээрэй.", "Compare the largest shaded part with the next shaded part."), [f"Eq({S(v)}*(1-{S(r)}), {S(x)})"], fig=_part_fig(k))


@G_.kind("modelling", 3, [(2, Q(3, 5)), (3, Q(1, 2)), (6, Q(1, 3))])
def _(h, r):
    b = h * r / (1 - r)
    v, un = h + 2 * b, ("м", "m")
    s = f"${rat(h*r)} + {rat(h*r*r)} + \\ldots = {rat(b)}$"
    return P(f"Бөмбөгийг ${h}$ метрийн өндрөөс унагав. Бөмбөг ойх бүрдээ өмнөх өндрийнхөө ${rat(r)}$ хэсэгт хүрнэ. Энэ нь төгсгөлгүй давтагдана гэвэл бөмбөг нийт хэдэн метр зам туулах вэ? Дээш ба доош явсан замыг хоёуланг нь тооцно.",
             f"A ball is dropped from a height of ${h}$ metres. Each bounce reaches ${rat(r)}$ of the height before. If this goes on without end, how many metres does the ball travel in all? Count the way up and the way down.",
             u(v, un), [(u(h / (1 - r), un), "half-way", ("Ойсон өндөр бүрийг бөмбөг хоёр удаа туулна: дээш, доош.", "The ball covers every bounce height twice, up and down.")), (u(2 * h / (1 - r), un), "half-way", ("Эхний өндрийг зөвхөн доош нэг удаа туулсан.", "The first height is covered only once, on the way down.")),
                        (u(h + 2 * h * r, un), "partial", ("Зөвхөн нэг ойлтыг тооцжээ.", "Only one bounce was counted.")), (u(h + 2 * h * (r + r * r), un), "partial", ("Зөвхөн хоёр ойлтыг тооцжээ.", "Only two bounces were counted."))],
             (f"Ойсон өндрүүдийн нийлбэр: {s}. Нийт зам: ${h} + 2 \\cdot {rat(b)} = {rat(v)}$ м.", f"The sum of the bounce heights: {s}. In all: ${h} + 2 \\cdot {rat(b)} = {rat(v)}$ m."),
             ("Ойсон өндрүүдийн нийлбэрийг тусад нь олоорой.", "Find the sum of the bounce heights separately."), [f"Eq({S(v)}, {h}+2*{S(h*r)}/(1-{S(r)}))"])


@G_.kind("figure", 3, [(6, Q(1, 2)), (20, Q(-1, 4)), (9, Q(2, 3))])
def _(a, r):
    s = [sg_(a, r, k) for k in (1, 2, 3, 4)]
    v, f = inf(a, r), lambda x: rat(x) if x.q in (1, 3) else f"{float(x):g}"
    t = table(["$n$", "$1$", "$2$", "$3$"], [["$S_n$"] + [f"${f(x)}$" for x in s[:3]]])
    return P("Хүснэгтэд геометр прогрессийн эхний $n$ гишүүний нийлбэр $S_n$-ийг өгчээ. Энэ прогрессийн бүх гишүүнийг нэмсэн төгсгөлгүй цувааны нийлбэрийг олоорой." + t,
             "The table gives $S_n$, the sum of the first $n$ terms of a geometric sequence. Find the sum of the infinite series made of all the terms of this sequence." + t,
             m(v), [(m(s[0] / (1 - s[1] / s[0])), "sum-as-term", ("$S_n$-ийг прогрессийн гишүүн гэж үзжээ. $a_2 = S_2 - S_1$.", "The sums $S_n$ were read as terms. $a_2 = S_2 - S_1$.")), (m(s[3]), "partial", ("Энэ нь $S_4$. Цуваа төгсгөлгүй үргэлжилнэ.", "That is $S_4$. The series goes on without end.")), (m(v - a), "no-first")],
             (f"$a_1 = {a}$, $a_2 = {f(s[1])} - {a} = {f(a*r)}$, $r = {rat(r)}$. $S = {inftex(a, r)} = {rat(v)}$.",) * 2,
             ("Нийлбэрүүдийн ялгавраар гишүүдийг олоорой.", "Find the terms from the differences of the sums."), [f"Eq({S(s[2]-s[1])}, {a}*({S(r)})**2)", f"Eq({S(v)}*(1-{S(r)}), {a})"])


NO = ("нийлэхгүй", "does not converge")


@G_.kind("find-the-mistake", 2, [
    ("2 + 3 + \\frac{9}{2} + \\ldots", Q(3, 2), NO, -4, [("$-4$", "Томьёо зөвхөн $|r| < 1$ үед хүчинтэй. Эерэг гишүүдийн нийлбэр сөрөг байж болохгүй.", "The formula works only for $|r| < 1$. Positive terms cannot add up to a negative number."), ("$\\frac{19}{2}$", "Энэ нь эхний гурван гишүүний нийлбэр. Гишүүд өссөөр байна.", "That is the sum of the first three terms. The terms keep growing."), ("$4$", "Эхний хоёр гишүүний нийлбэр ч үүнээс их.", "Even the first two terms add up to more than this.")]),
    ("6 - 4 + \\frac{8}{3} - \\ldots", Q(-2, 3), Q(18, 5), 18, [(NO, "$|r| = \\frac{2}{3} < 1$ тул цуваа нийлнэ.", "$|r| = \\frac{2}{3} < 1$, so the series converges."), ("$18$", "Харьцаа сөрөг: $r = -\\frac{2}{3}$.", "The ratio is negative: $r = -\\frac{2}{3}$."), ("$\\frac{14}{3}$", "Энэ нь эхний гурван гишүүний нийлбэр.", "That is the sum of the first three terms.")]),
    ("5 - 5 + 5 - \\ldots", -1, NO, Q(5, 2), [("$0$", "Нийлбэр $5$ ба $0$ хоёрын хооронд солигдсоор байна. Нэг тоо руу дөхөхгүй.", "The sum keeps switching between $5$ and $0$. It does not approach one number."), ("$\\frac{5}{2}$", "$r = -1$ үед томьёо хүчингүй.", "The formula does not work for $r = -1$."), ("$5$", "Дараагийн гишүүнийг нэмэхэд нийлбэр $0$ болно.", "Adding the next term makes the sum $0$.")])])
def _(t, r, v, said, w):
    end = (f"$|r| \\ge 1$ тул цуваа нийлэхгүй.", "Since $|r| \\ge 1$, the series does not converge.") if v is NO else (f"$|r| < 1$ тул $S = {inftex(6, r)} = {rat(v)}$.", f"Since $|r| < 1$, $S = {inftex(6, r)} = {rat(v)}$.")
    return P(f"Билгүүн ${t}$ төгсгөлгүй цувааны нийлбэрийг ${rat(said)}$ гэж олсон нь буруу байв. Зөв нийлбэрийг олоорой. Нийлбэр байхгүй бол «нийлэхгүй» гэж бичээрэй.", f"Bilguun says that the infinite series ${t}$ has the sum ${rat(said)}$, which is wrong. Find the correct sum, or write “does not converge” if there is none.",
             v if v is NO else m(v), [(x[0], "diverge", x[1:]) for x in w], (f"$r = {rat(r)}$. {end[0]}", f"$r = {rat(r)}$. {end[1]}"), ("Томьёо хэрэглэхийн өмнө $|r|$-ийг шалгаарай.", "Check $|r|$ before using the formula."),
             [f"Abs({S(r)}) >= 1"] if v is NO else [f"Eq({S(v)}*(1-{S(r)}), 6)", f"Abs({S(r)}) < 1"])


def _nest_fig(k):
    pts, obj = {}, []
    if k == "row":
        x, s = 0.0, 8.0
        for i in range(6):
            pts.update({f"a{i}": (x, 0), f"b{i}": (x + s, 0), f"c{i}": (x + s, s), f"d{i}": (x, s)})
            obj.append(polygon(f"a{i}", f"b{i}", f"c{i}", f"d{i}"))
            x, s = x + s, s / 2
        return geo_fig(pts, obj, height=140)
    c = [(0.0, 0.0), (8.0, 0.0), (4.0, 4 * math.sqrt(3))] if k == "tri" else [(0.0, 0.0), (8.0, 0.0), (8.0, 8.0), (0.0, 8.0)]
    for i in range(5):
        pts.update({f"n{i}{j}": p for j, p in enumerate(c)})
        obj.append(polygon(*[f"n{i}{j}" for j in range(len(c))]))
        c = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(c, c[1:] + c[:1])]
    return geo_fig(pts, obj, height=170)


@G_.kind("figure", 3, [
    ("tri", 36, Q(1, 2), Q(1, 4), ("$12$ нэгж талтай зөв гурвалжны талуудын дундаж цэгийг холбож дараагийн гурвалжныг байгуулна. Үйлдлийг төгсгөлгүй давтана. Бүх гурвалжны периметрийн нийлбэрийг олоорой.", "The midpoints of the sides of an equilateral triangle with side $12$ are joined to make the next triangle, and so on without end. Find the sum of the perimeters of all the triangles."), ("периметр", "perimeter"), ("Талбай $4$ дахин багасдаг. Периметр $2$ дахин багасна.", "It is the area that becomes $4$ times smaller. The perimeter becomes $2$ times smaller.")),
    ("sq", 25, Q(1, 2), Q(1, 4), ("$5$ нэгж талтай квадратын талуудын дундаж цэгийг холбож дараагийн квадратыг байгуулна. Үйлдлийг төгсгөлгүй давтана. Бүх квадратын талбайн нийлбэрийг олоорой.", "The midpoints of the sides of a square with side $5$ are joined to make the next square, and so on without end. Find the sum of the areas of all the squares."), ("талбай", "area"), ("Дараагийн квадратын талбай $4$ биш, $2$ дахин бага.", "The next square has half the area, not a quarter.")),
    ("row", 64, Q(1, 4), Q(1, 2), ("Нэг мөрөнд төгсгөлгүй олон квадрат зурна. Эхнийх нь $8$ нэгж талтай, дараагийнх бүрийн тал өмнөхийнхөө хагастай тэнцүү. Бүх квадратын талбайн нийлбэрийг олоорой.", "Infinitely many squares are drawn in a row. The first has side $8$, and the side of every next one is half the side before. Find the sum of the areas of all the squares."), ("талбай", "area"), ("Тал нь $2$ дахин багасахад талбай $4$ дахин багасна.", "When the side is halved, the area becomes $4$ times smaller."))])
def _(k, a, r, wr, st, nm, wt):
    v = inf(a, r)
    return P(st[0], st[1], m(v), [(m(inf(a, wr)), "ratio", wt), (m(a), "partial", ("Энэ нь зөвхөн эхний дүрс.", "That is only the first shape.")), (m(sg_(a, r, 3)), "partial", ("Энэ нь зөвхөн эхний гурван дүрсийн нийлбэр.", "That is only the first three shapes."))],
             (f"Эхний {nm[0]} ${a}$, харьцаа ${rat(r)}$. $S = {inftex(a, r)} = {rat(v)}$.", f"The first {nm[1]} is ${a}$ and the ratio is ${rat(r)}$. $S = {inftex(a, r)} = {rat(v)}$."),
             (f"Дараагийн дүрсийн {nm[0]} хэд дахин бага вэ?", f"How many times smaller is the next {nm[1]}?"), [f"Eq({S(v)}*(1-{S(r)}), {a})"], fig=_nest_fig(k))


# ---------------------------------------------------------------- G
H_ = Part("G", 3, ("Амьдрал дахь дараалал", "Sequences as models"),
          ("Тогтмол тоо нэмэгдвэл арифметик, тогтмол тоогоор үржигдвэл геометр загвар.", "Adding a constant gives an arithmetic model, multiplying by a constant a geometric one."),
          ("Өгүүлбэр, хүснэгт, графикийг дараалал болгон загварчилж, хариуг тайлбарлах.", "Turn a story, a table or a graph into a sequence and interpret the result."),
          ("$a_1$ гишүүнийг тодорхойлж, дараагийн гишүүнд нэмэх үү, үржүүлэх үү гэдгийг шийднэ.", "Settle $a_1$, then decide whether the next term is made by adding or by multiplying."))


@H_.kind("compare", 2, [((10, 16, 22), (8, 12, 18)), ((20, 30, 40), (10, 20, 40)), ((3, 12, 21), (2, 6, 18))])
def _(a, b):
    d, r = a[1] - a[0], Q(b[1], b[0])
    A5, B5 = ap(a[0], d, 5), gp(b[0], r, 5)
    t = table(["$n$", "$1$", "$2$", "$3$"], [["$a_n$"] + [f"${x}$" for x in a], ["$b_n$"] + [f"${x}$" for x in b]])
    return P("Хүснэгтэд арифметик прогресс $a_n$ ба геометр прогресс $b_n$-ийн эхний гурван гишүүнийг өгчээ. $b_5 - a_5$ ялгаврыг олоорой." + t, "The table shows the first three terms of an arithmetic sequence $a_n$ and a geometric sequence $b_n$. Find $b_5 - a_5$." + t,
             m(B5 - A5), [(m(gp(b[0], r, 4) - ap(a[0], d, 4)), "position", ("Энэ нь дөрөв дэх гишүүдийн ялгавар.", "That is the difference of the fourth terms.")), (m(b[2] + 2 * (b[2] - b[1]) - A5), "arith-geo", ("$b_n$ дараалалд сүүлийн ялгаврыг давтан нэмжээ. Геометр прогресст харьцаа тогтмол.", "The last difference was added again in $b_n$. In a geometric sequence the ratio is constant.")),
                         (m(A5 - B5), "sign", ("Ялгаврыг эсрэгээр авчээ.", "The subtraction is the wrong way round."))],
             (f"$d = {d}$, $a_5 = {rat(A5)}$. $r = {rat(r)}$, $b_5 = {rat(B5)}$. $b_5 - a_5 = {rat(B5-A5)}$.",) * 2, ("Эхлээд $d$ ба $r$-ийг олоорой.", "Find $d$ and $r$ first."), [f"Eq({b[0]}*({S(r)})**4-({a[0]}+4*{d}), {S(B5-A5)})"])


@H_.kind("modelling", 3, [(100, Q(1, 5)), (60, Q(1, 4)), (90, Q(2, 5))])
def _(d, r):
    v, p, un = inf(d, r), int(r * 100), ("мг", "mg")
    s = f"${d} + {d} \\cdot {rat(r)} + {d} \\cdot {base(r)}^2 + \\ldots = {inftex(d, r)} = {rat(v)}$"
    return P(f"Өвчтөн тогтмол хугацааны зайтай ${d}$ мг эм ууна. Дараагийн тунг уух үед биед байсан эмийн ${p}\\%$ нь үлдсэн байдаг. Маш олон тун уусны дараа, тунг дөнгөж уусан үеийн эмийн хэмжээ ямар тоо руу дөхөх вэ?",
             f"A patient takes ${d}$ mg of a medicine at regular times. By the time of the next dose, ${p}\\%$ of the medicine in the body is left. After very many doses, what number does the amount right after a dose get close to?",
             u(v, un), [(u(v - d, un), "no-first", ("Энэ нь дараагийн тунг уухын өмнөх хэмжээ.", "That is the amount just before a dose.")), (u(d / r, un), "complement", ("Хуваарьт $r$ биш, $1 - r$ байна.", "The denominator is $1 - r$, not $r$.")),
                        (u(d + d * r, un), "partial", ("Энэ нь хоёр дахь тунгийн дараах хэмжээ.", "That is the amount right after the second dose."))],
             (f"{s} мг.", f"{s} mg."), ("Өмнөх тун бүрээс одоо хэдий хэмжээ үлдсэнийг тусад нь бичээрэй.", "Write down separately how much is left of each earlier dose."), [f"Eq({S(v)}, {d}+{S(r)}*{S(v)})"])


CLOCK = ("Ханын цаг нь бүтэн цаг болох бүрд цагийн тоогоор дуугарна: $1$ цагт нэг удаа, $12$ цагт арван хоёр удаа.", "A wall clock strikes the number of the hour: once at $1$ o'clock and twelve times at $12$ o'clock.")


@H_.kind("multi-step", 2, [
    ("Нэг хоногт нийт хэдэн удаа дуугарах вэ?", "How many times does it strike in a whole day?", 156,
     [(78, "Нэг хоногт цагийн зүү хоёр бүтэн эргэнэ.", "In a day the hour hand goes round twice."), (300, "Цаг $24$ хүртэл тоолохгүй. $12$ цагийн дараа дахин нэгээс эхэлнэ.", "The clock does not count up to $24$. After $12$ it starts from one again."), (144, "$1$-ээс $12$ хүртэлх тоонуудын нийлбэр $12 \\cdot 6$ биш, $\\frac{12 \\cdot 13}{2}$.", "The numbers from $1$ to $12$ add up to $\\frac{12 \\cdot 13}{2}$, not $12 \\cdot 6$.")],
     "2 \\cdot \\frac{12 \\cdot 13}{2} = 156", ["Eq(12*13, 156)"]),
    ("Мөн цаг бүрийн $30$ минутад нэг удаа дуугарна. Нэг хоногт нийт хэдэн удаа дуугарах вэ?", "It also strikes once at $30$ minutes past every hour. How many times does it strike in a whole day?", 180,
     [(156, "Цаг бүрийн $30$ минутад гарах дууг нэмээгүй байна.", "The strikes at $30$ minutes past the hour were not added."), (168, "Цаг бүрийн $30$ минутын дуу хоногт $12$ биш, $24$ удаа гарна.", "There are $24$ strikes at $30$ minutes past the hour in a day, not $12$."), (90, "Энэ нь хагас хоногийн тоо.", "That is the number in half a day.")],
     "2 \\cdot \\frac{12 \\cdot 13}{2} + 24 = 180", ["Eq(12*13+24, 180)"]),
    ("Өглөөний $9$ цагаас оройн $5$ цаг хүртэл захын хоёр цагийг оруулаад нийт хэдэн удаа дуугарах вэ?", "How many times does it strike from $9$ in the morning to $5$ in the afternoon, counting both of these hours?", 57,
     [(117, "$12$ цагийн дараа тоо дахин нэгээс эхэлнэ.", "After $12$ o'clock the count starts from one again."), (42, "Үдээс хойших цагуудыг нэмээгүй байна.", "The afternoon hours were not added."), (15, "Өглөөний $9$ цагаас $12$ цаг хүртэлх дууг нэмээгүй байна.", "The strikes from $9$ to $12$ o'clock were not added.")],
     "(9 + 10 + 11 + 12) + (1 + 2 + 3 + 4 + 5) = 42 + 15 = 57", ["Eq(9+10+11+12+15, 57)"])])
def _(mn, en, v, w, s, chk):
    return P(f"{CLOCK[0]} {mn}", f"{CLOCK[1]} {en}", m(v), [(m(x), "count", (a, b)) for x, a, b in w], (f"${s}$.",) * 2, ("Дууны тоо хэзээ дахин нэгээс эхлэхийг бодоорой.", "Think about when the count starts again from one."), chk)


@H_.kind("modelling", 2, [
    ("Саванд $500$ литр ус байв. Өдөр бүр тухайн өдрийн эхэнд байсан усны $\\frac{1}{5}$ хэсгийг хэрэглэнэ. $n$ дүгээр өдрийн эхэнд байх усны хэмжээ $a_n$-ийн томьёог бичээрэй.", "A tank holds $500$ litres of water. Every day $\\frac{1}{5}$ of the water there at the start of the day is used. Write a formula for $a_n$, the amount at the start of day $n$.",
     "500 \\cdot \\left(\\frac{4}{5}\\right)^{n-1}", [("500 \\cdot \\left(\\frac{1}{5}\\right)^{n-1}", "$\\frac{1}{5}$ нь хэрэглэсэн хэсэг. Үлдэх нь $\\frac{4}{5}$.", "$\\frac{1}{5}$ is the part used. What is left is $\\frac{4}{5}$."), ("500 \\cdot \\left(\\frac{4}{5}\\right)^n", "$n = 1$ үед $500$ гарах ёстой.", "For $n = 1$ it has to give $500$."), ("500 - 100(n - 1)", "Хэрэглэх хэмжээ өдөр бүр багасна. Тогтмол нь харьцаа.", "The amount used gets smaller every day. It is the ratio that is constant.")],
     "Өдөр бүр $\\frac{4}{5}$ хэсэг нь үлдэнэ: $a_1 = 500$, $r = \\frac{4}{5}$.", "Every day $\\frac{4}{5}$ is left: $a_1 = 500$, $r = \\frac{4}{5}$.", ["Eq(1-Rational(1,5), Rational(4,5))"]),
    ("Тамирчин эхний өдөр $3$ км гүйж, дараагийн өдөр бүр өмнөх өдрийнхөөсөө $0.5$ км илүү гүйнэ. $n$ дүгээр өдөр гүйх зай $a_n$-ийн томьёог бичээрэй.", "A runner covers $3$ km on the first day and $0.5$ km more every day than the day before. Write a formula for $a_n$, the distance on day $n$.",
     "3 + 0.5(n - 1)", [("3 + 0.5n", "$n = 1$ үед $3$ гарах ёстой.", "For $n = 1$ it has to give $3$."), ("3 \\cdot 0.5^{n-1}", "Зай үржигдэхгүй, $0.5$ км-ээр нэмэгдэнэ.", "The distance is not multiplied. It grows by $0.5$ km."), ("0.5 + 3(n - 1)", "Эхний гишүүн ба ялгаврыг сольжээ.", "The first term and the difference are swapped.")],
     "$a_1 = 3$, $d = 0.5$ тул $a_n = 3 + 0.5(n - 1)$.", "$a_1 = 3$ and $d = 0.5$, so $a_n = 3 + 0.5(n - 1)$.", ["Eq(3+Rational(1,2)*(2-1), Rational(7,2))"]),
    ("Ажилтны сарын цалин эхний жилд $2\\,000\\,000$ төгрөг. Дараагийн жил бүр цалин өмнөх жилийнхээс $5\\%$ өснө. $n$ дүгээр жилийн сарын цалин $a_n$-ийн томьёог бичээрэй.", "A worker earns $2\\,000\\,000$ tugrugs a month in the first year. Every year the monthly pay is $5\\%$ higher than the year before. Write a formula for $a_n$, the monthly pay in year $n$.",
     "2\\,000\\,000 \\cdot 1.05^{n-1}", [("2\\,000\\,000 \\cdot 0.05^{n-1}", "$0.05$ нь зөвхөн нэмэгдэл. Шинэ цалин өмнөхөөс $1.05$ дахин их.", "$0.05$ is only the rise. The new pay is $1.05$ times the old one."), ("2\\,000\\,000 \\cdot 1.05^n", "$n = 1$ үед $2\\,000\\,000$ гарах ёстой.", "For $n = 1$ it has to give $2\\,000\\,000$."), ("2\\,000\\,000 + 100\\,000(n - 1)", "Хувийг жил бүрийн шинэ цалингаас бодно. Нэмэгдэл тогтмол биш.", "The percentage is taken of each year's new pay. The rise is not constant.")],
     "$100\\% + 5\\% = 105\\%$ тул $r = 1.05$, $a_1 = 2\\,000\\,000$.", "$100\\% + 5\\% = 105\\%$, so $r = 1.05$, and $a_1 = 2\\,000\\,000$.", ["Eq(1+Rational(5,100), Rational(105,100))"])])
def _(mn, en, a, w, wm, we, chk):
    return P(mn, en, f"$a_n = {a}$", [(f"$a_n = {x}$", "model", (b, c)) for x, b, c in w], (wm, we), ("$a_1$ ба $a_2$ гишүүнийг бодоод хооронд нь жишээрэй.", "Work out $a_1$ and $a_2$ and compare them."), chk)


@H_.kind("modelling", 3, [
    ("$1\\,000\\,000$ төгрөгийн зээл авчээ. Сар бүр үлдэгдэлд эхлээд $2\\%$-ийн хүү нэмэгдэж, дараа нь $120\\,000$ төгрөг төлнө. Хоёр сарын дараа зээлийн үлдэгдэл хэдэн төгрөг болох вэ?", "A loan is $1\\,000\\,000$ tugrugs. Every month $2\\%$ interest is added to the balance first, and then $120\\,000$ tugrugs are paid. What is the balance in tugrugs after two months?",
     1000000, Q(102, 100), -120000, 2, "1.02", (800000, "Хүүг анхны зээлээс биш, тухайн үеийн үлдэгдлээс бодно.", "The interest is taken of the current balance, not of the first amount.")),
    ("Нууранд $2000$ загас байв. Жил бүр загасны тоо эхлээд $50\\%$ өсөж, дараа нь $800$ загас барина. Гурван жилийн дараа хэдэн загас байх вэ?", "A lake has $2000$ fish. Every year their number first grows by $50\\%$, and then $800$ fish are caught. How many fish are there after three years?",
     2000, Q(3, 2), -800, 3, "1.5", (2600, "Өсөлтийг анхны тооноос биш, тухайн жилийн тооноос бодно.", "The growth is taken of that year's number, not of the first one.")),
    ("Төгөлд $600$ мод байв. Жил бүр эхлээд модны $10\\%$ нь хатаж, дараа нь $100$ мод тарина. Хоёр жилийн дараа хэдэн амьд мод байх вэ?", "A grove has $600$ trees. Every year $10\\%$ of the trees die first, and then $100$ new ones are planted. How many living trees are there after two years?",
     600, Q(9, 10), 100, 2, "0.9", (680, "Хатах модыг анхны тооноос биш, тухайн жилийн тооноос бодно.", "The loss is taken of that year's number, not of the first one."))])
def _(mn, en, a, r, c, k, rs, w):
    v, z = [Q(a)], Q(a)
    for _i in range(k):
        v.append(v[-1] * r + c)
        z = (z + c) * r
    s = f"Q: $x \\to {rs}x {'-' if c < 0 else '+'} {big(abs(c))}$. " + "$" + " \\to ".join(big(x) for x in v) + "$."
    return P(mn, en, mb(v[-1]), [(mb(v[-2]), "position", ("Нэг алхам дутуу хийжээ.", "One step is missing.")), (mb(w[0]), "constant", w[1:]), (mb(z), "order", ("Хоёр үйлдлийн дарааллыг сольжээ. Эхлээд хувийг тооцно.", "The two steps are in the wrong order. The percentage comes first."))],
             (s.replace("Q:", "Нэг алхам:"), s.replace("Q:", "One step:")), ("Нэг алхмыг рекуррент дүрмээр бичээд давтаарай.", "Write one step as a recursive rule and repeat it."),
             [f"Eq({S(v[1])}, {a}*{S(r)}+({c}))", f"Eq({S(v[-1])}, {S(v[-2])}*{S(r)}+({c}))"])


@H_.kind("figure", 3, [(4, 2, 9), (2, 4, 11), (10, -1, 11)])
def _(a, d, top):
    f, g = (lambda n: ap(a, d, n)), (lambda n: Q(2) ** (n - 1))
    n = next(i for i in range(1, 30) if g(i) > f(i))
    at = lambda k: f"$a_{{{k}}} = {rat(f(k))}$, $b_{{{k}}} = {rat(g(k))}$"
    fig = plane(x=(-1, 5), y=(-1, top), points=[(i, float(f(i))) for i in (1, 2, 3)], open=[(i, float(g(i))) for i in (1, 2, 3)])
    s = f"$a_n = {lin(d, a - d, 'n')}$, $b_n = 2^{{n-1}}$."
    return P("Зурагт хоёр прогрессийн эхний гурван гишүүнийг үзүүлэв. Будсан цэгүүд нь арифметик прогресс $a_n$, хөндий цэгүүд нь геометр прогресс $b_n$. $b_n > a_n$ байх хамгийн бага $n$-ийг олоорой.",
             "The figure shows the first three terms of two sequences. The filled points are an arithmetic sequence $a_n$, the open points a geometric sequence $b_n$. Find the smallest $n$ for which $b_n > a_n$.",
             m(n), [(m(n - 1), "too-early", (f"{at(n-1)}. Хараахан даваагүй.", f"{at(n-1)}. Not yet.")), (m(n + 1), "too-late", (f"{at(n)}. Аль хэдийн давсан.", f"{at(n)}. It is already greater.")), (m(g(n)), "value", ("Энэ нь $b_n$ гишүүний утга. Байрлалыг асуусан.", "That is the value of $b_n$. The question asks for the position."))],
             (f"{s} {at(n-1)}, харин {at(n)}.", f"{s} {at(n-1)}, but {at(n)}."),
             ("Зургаас $d$ ба $r$-ийг уншаад дараагийн гишүүдийг бодоорой.", "Read $d$ and $r$ from the figure and work out the next terms."), [f"{g(n)} > {f(n)}", f"{g(n-1)} <= {f(n-1)}"], fig=fig)


def _koch(p, q, k):
    if k == 0:
        return [p]
    dx, dy = (q[0] - p[0]) / 3, (q[1] - p[1]) / 3
    a, b = (p[0] + dx, p[1] + dy), (p[0] + 2 * dx, p[1] + 2 * dy)
    c, s = 0.5, -math.sqrt(3) / 2  # outwards for an anticlockwise triangle
    t = (a[0] + dx * c - dy * s, a[1] + dx * s + dy * c)
    return _koch(p, a, k - 1) + _koch(a, t, k - 1) + _koch(t, b, k - 1) + _koch(b, q, k - 1)


def _frac_fig(kind):
    pts, obj, h = {}, [], math.sqrt(3) / 2

    def poly(tag, c, **kw):
        pts.update({f"{tag}{j}": p for j, p in enumerate(c)})
        obj.append(polygon(*[f"{tag}{j}" for j in range(len(c))], **kw))

    def tri(x, y, s, k, tag):
        if k == 0:
            return poly(tag, [(x, y), (x + s, y), (x + s / 2, y + s * h)], fill=True)
        for i, (p, q) in enumerate(((0, 0), (s / 2, 0), (s / 4, s * h / 2))):
            tri(x + p, y + q, s / 2, k - 1, f"{tag}{i}_")

    def sq(x, y, s, tag, fill):
        poly(tag, [(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill)
    for st in (0, 1, 2):
        if kind == "koch":
            c = [(st * 4.0, 0.0), (st * 4.0 + 3, 0.0), (st * 4.0 + 1.5, 3 * h)]
            poly(f"k{st}_", [x for i in range(3) for x in _koch(c[i], c[(i + 1) % 3], st)])
        elif kind == "tri":
            tri(st * 3.6, 0.0, 3.0, st, f"t{st}_")
        else:
            x = st * 3.5
            sq(x, 0, 3, f"s{st}_", True)
            if st:
                sq(x + 1, 1, 1, f"m{st}_", "paper")
            if st == 2:
                for i in range(9):
                    if i != 4:
                        sq(x + i % 3 + 1 / 3, i // 3 + 1 / 3, 1 / 3, f"h{i}_", "paper")
    return geo_fig(pts, obj, height=140)


@H_.kind("figure", 3, [
    ("koch", 81, Q(4, 3), "$27$ нэгж талтай зөв гурвалжны хэрчим бүрийг гурван тэнцүү хуваана. Дундах хэсгийн оронд гадагш чиглэсэн зөв гурвалжны хоёр талыг тавина. Шинэ хэрчим бүрд үйлдлийг давтана. Зурагт анхны дүрс ба эхний хоёр алхмыг үзүүлэв. Гурван алхмын дараа дүрсийн периметр хэд болох вэ?",
     "Start with an equilateral triangle of side $27$. Every segment is cut into three equal parts, and the middle part is replaced by two sides of an equilateral triangle pointing outwards. This is repeated with every new segment. The figure shows the start and the first two steps. What is the perimeter after three steps?",
     "Нэг хэрчмийн оронд уртын $\\frac{1}{3}$ хэсэгтэй тэнцүү $4$ хэрчим гарна.", "Every segment is replaced by $4$ segments of $\\frac{1}{3}$ its length."),
    ("tri", 64, Q(3, 4), "$64$ нэгж талбайтай будсан гурвалжныг тэнцүү дөрвөн гурвалжинд хувааж, дундахыг нь хасна. Үлдсэн будсан гурвалжин бүрд үйлдлийг давтана. Зурагт анхны дүрс ба эхний хоёр алхмыг үзүүлэв. Гурван алхмын дараа будсан хэсгийн талбай хэд болох вэ?",
     "A shaded triangle of area $64$ is cut into four equal triangles and the middle one is removed. The same is done to every shaded triangle that is left. The figure shows the start and the first two steps. What is the shaded area after three steps?",
     "Алхам бүрд талбайн $\\frac{3}{4}$ нь үлдэнэ.", "Every step leaves $\\frac{3}{4}$ of the area."),
    ("carpet", 729, Q(8, 9), "$729$ нэгж талбайтай будсан квадратыг тэнцүү есөн квадратад хувааж, дундахыг нь хасна. Үлдсэн будсан квадрат бүрд үйлдлийг давтана. Зурагт анхны дүрс ба эхний хоёр алхмыг үзүүлэв. Гурван алхмын дараа будсан хэсгийн талбай хэд болох вэ?",
     "A shaded square of area $729$ is cut into nine equal squares and the middle one is removed. The same is done to every shaded square that is left. The figure shows the start and the first two steps. What is the shaded area after three steps?",
     "Алхам бүрд талбайн $\\frac{8}{9}$ нь үлдэнэ.", "Every step leaves $\\frac{8}{9}$ of the area.")])
def _(k, a, r, mn, en, wm, we):
    v = a * r ** 3
    s = f"${a} \\cdot {base(r)}^3 = {rat(v)}$."
    return P(mn, en, m(v), [(m(a * r ** 2), "position", ("Энэ нь хоёр алхмын дараах утга.", "That is the value after two steps.")), (m(a + 3 * (a * r - a)), "arith-geo", ("Эхний алхмын өөрчлөлтийг гурван удаа давтжээ. Өөрчлөлт тогтмол биш, харьцаа тогтмол.", "The first change was repeated three times. The change is not constant, the ratio is.")),
                            (m(a * r ** 4), "steps", ("Энэ нь дөрвөн алхмын дараах утга.", "That is the value after four steps."))],
             (f"{wm} {s}", f"{we} {s}"), ("Нэг алхмын дараа утга хэд дахин өөрчлөгдөхийг олоорой.", "Find the factor by which one step changes the value."), [f"Eq({a}*({S(r)})**3, {S(v)})"], fig=_frac_fig(k))


# ---------------------------------------------------------------- H
I_ = Part("H", 3, ("Хоёр прогрессийн холбоо", "Linking the two kinds"),
          ("Хоёр прогрессийн чанарыг нэг бодлогод хамтад нь хэрэглэнэ.", "Use the properties of both kinds of sequence in one problem."),
          ("Арифметик ба геометр прогрессийн нөхцөлөөс тэгшитгэл зохиож бодох, өгүүлбэрийг шалгах.", "Set up equations from arithmetic and geometric conditions, and test claims."),
          ("Дараалсан гурван гишүүний хувьд арифметик бол $2b = a + c$, геометр бол $b^2 = ac$.", "For three consecutive terms, arithmetic means $2b = a + c$ and geometric means $b^2 = ac$."))


@I_.kind("multi-step", 3, [(6, 2, 6), (3, 1, 4), (8, 4, 12)])
def _(a, p, q):
    d = Q(a * (q - 2 * p), p * p)
    x, y = a + p * d, a + q * d
    e = lambda k: f"{a} + {'' if k == 1 else k}d"
    s1, s2, s3 = f"$({e(p)})^2 = {a}({e(q)})$", f"${p*p if p > 1 else ''}d^2 = {a*(q-2*p)}d$, $d = {rat(d)}$", f"${a},\\ {rat(x)},\\ {rat(y)}$"
    return P(f"Арифметик прогрессийн $a_1 = {a}$, ялгавар $d \\ne 0$. $a_1$, $a_{{{p+1}}}$, $a_{{{q+1}}}$ гишүүд энэ дарааллаараа геометр прогресс үүсгэнэ. $d$-г олоорой.", f"An arithmetic sequence has $a_1 = {a}$ and difference $d \\ne 0$. The terms $a_1$, $a_{{{p+1}}}$, $a_{{{q+1}}}$, in this order, form a geometric sequence. Find $d$.",
             m(d), [("$0$", "domain", ("Бодлогод $d \\ne 0$ гэж өгсөн.", "The problem says $d \\ne 0$.")), (m(x), "value", term_is(p + 1)), (m(x / a), "ratio", ("Энэ нь геометр прогрессийн харьцаа.", "That is the ratio of the geometric sequence.")), (m(y), "value", term_is(q + 1))],
             (f"{s1}. Хураахад {s2}. Гурван гишүүн нь {s3}.", f"{s1}. This simplifies to {s2}. The three terms are {s3}."),
             ("Гурван гишүүнийг $d$-ээр илэрхийлж, дундахын квадратыг захын хоёрын үржвэртэй тэнцүүлээрэй.", "Write the three terms with $d$ and set the square of the middle one equal to the product of the others."), [f"Eq({x}**2, {a}*{y})", f"Ne({d}, 0)"])


@I_.kind("reverse", 3, [(8, 3, (6, 8, 10), (4, 10, 11)), (5, 3, (3, 5, 7), (2, 4, 10)), (10, 7, (5, 10, 15), (5, 6, 17))])
def _(b, d, w1, w2):
    s, p = 3 * b, b * (b * b - d * d)
    t = lambda x: "$" + ",\\ ".join(map(str, x)) + "$"
    assert w2[0] * w2[1] * w2[2] == p and sum(w1) == s
    eq = f"$({b} - d) \\cdot {b} \\cdot ({b} + d) = {p}$, ${b*b} - d^2 = {b*b-d*d}$, $d = \\pm {d}$."
    return P(f"Арифметик прогресс үүсгэх гурван тооны нийлбэр ${s}$, үржвэр ${p}$. Гурван тоог өсөх дарааллаар бичээрэй.", f"Three numbers form an arithmetic sequence. Their sum is ${s}$ and their product is ${p}$. Write the three numbers in increasing order.",
             t((b - d, b, b + d)), [(t(w1), "check", (f"Нийлбэр зөв, харин үржвэр нь ${w1[0]*w1[1]*w1[2]}$.", f"The sum is right, but the product is ${w1[0]*w1[1]*w1[2]}$.")), (t(w2), "check", (f"Үржвэр зөв, харин нийлбэр нь ${sum(w2)}$, ялгавар ч тогтмол биш.", f"The product is right, but the sum is ${sum(w2)}$ and the difference is not constant.")),
                                    (t((b - d, b, b + d + 1)), "check", ("Ялгавар тогтмол биш. Дундах тоо захын хоёрын дундаж байх ёстой.", "The difference is not constant. The middle number must be the average of the outer two."))],
             (f"Дундах тоо $\\frac{{{s}}}{{3}} = {b}$. {eq}", f"The middle number is $\\frac{{{s}}}{{3}} = {b}$. {eq}"),
             ("Гурван тоог $b - d$, $b$, $b + d$ гэж тэмдэглээрэй.", "Call the numbers $b - d$, $b$, $b + d$."), [f"Eq({b-d}*{b}*{b+d}, {p})", f"Eq({b-d}+{b}+{b+d}, {s})"])


@I_.kind("multi-step", 3, [("4 \\cdot 8^{n-1}", "\\log_2", 2, 4, 8, "2", 3, "5"), ("100 \\cdot \\left(\\frac{1}{10}\\right)^{n-1}", "\\log", 10, 100, Q(1, 10), "2", -1, "1"), ("5 \\cdot 9^{n-1}", "\\log_3", 3, 5, 9, "\\log_3 5", 2, "\\log_3 5 + 2")])
def _(f, L, bs, a, r, l1, d, l2):
    s = f"$b_n = {L} {a} + (n - 1) \\cdot {L} {rat(r)}$. "
    return P(f"$a_n = {f}$ геометр прогрессээс $b_n = {L} a_n$ дарааллыг байгуулахад арифметик прогресс гарна. $b_n$ прогрессийн ялгаврыг олоорой.", f"From the geometric sequence $a_n = {f}$ we make the sequence $b_n = {L} a_n$. It turns out to be arithmetic. Find the difference of $b_n$.",
             m(d), [(m(r), "ratio", ("Энэ нь $a_n$ прогрессийн харьцаа. Логарифмыг нь авна.", "That is the ratio of $a_n$. Take its logarithm.")), (m(l1), "value", ("Энэ нь $b_1$ гишүүн.", "That is the term $b_1$.")), (m(l2), "value", ("Энэ нь $b_2$ гишүүн.", "That is the term $b_2$."))],
             (s + f"Ялгавар нь ${L} {rat(r)} = {d}$.", s + f"The difference is ${L} {rat(r)} = {d}$."), ("Үржвэр ба зэргийн логарифмын чанарыг хэрэглээрэй.", "Use the laws for the logarithm of a product and of a power."), [f"Eq({bs}**({d}), {S(r)})"])


AW, SO, NV = ("үргэлж үнэн", "always true"), ("заримдаа үнэн", "sometimes true"), ("хэзээ ч үнэн биш", "never true")


@I_.kind("explain", 3, [
    ("$r > 1$ харьцаатай геометр прогресс өсдөг", "A geometric sequence with $r > 1$ is increasing", SO, "$1,\\ 2,\\ 4$ өсөж байна. $-1,\\ -2,\\ -4$ мөн $r = 2$ харьцаатай боловч буурч байна.", "$1,\\ 2,\\ 4$ is increasing. $-1,\\ -2,\\ -4$ also has $r = 2$ but is decreasing.", ["2 > 1", "-2 < -1", "Eq(Rational(-2,-1), 2)"], "Эхний гишүүн сөрөг байвал яах вэ?", "What if the first term is negative?",
     ("Бүх гишүүн сөрөг байх тохиолдлыг шалгаарай.", "Check the case where all the terms are negative."), ("$1,\\ 2,\\ 4,\\ \\ldots$ прогрессийг шалгаарай.", "Check the sequence $1,\\ 2,\\ 4,\\ \\ldots$.")),
    ("Арифметик прогрессийн гишүүн бүрийг $3$-аар үржүүлбэл дахин арифметик прогресс гарна", "If every term of an arithmetic sequence is multiplied by $3$, the result is again an arithmetic sequence", AW, "$3a_{n+1} - 3a_n = 3(a_{n+1} - a_n) = 3d$. Шинэ ялгавар нь тогтмол.", "$3a_{n+1} - 3a_n = 3(a_{n+1} - a_n) = 3d$. The new difference is constant.", ["Eq(3*7-3*5, 3*(7-5))"], "Шинэ дарааллын хөрш хоёр гишүүний ялгаврыг бичээрэй.", "Write the difference of two neighbouring terms of the new sequence.",
     ("Энэ чанар биелэхгүй арифметик прогресс байхгүй. Ялгаврыг $d$-ээр бичиж үзээрэй.", "There is no arithmetic sequence for which this fails. Write the difference with $d$."), ("$1,\\ 2,\\ 3,\\ \\ldots$ прогрессийг шалгаарай.", "Check the sequence $1,\\ 2,\\ 3,\\ \\ldots$.")),
    ("$a_1 \\ne 0$, $r \\ne 0$ геометр прогресст $0$-тэй тэнцүү гишүүн бий", "A geometric sequence with $a_1 \\ne 0$ and $r \\ne 0$ has a term equal to $0$", NV, "$a_n = a_1 \\cdot r^{n-1}$. Тэгээс ялгаатай тоонуудын үржвэр тэг болохгүй.", "$a_n = a_1 \\cdot r^{n-1}$. A product of nonzero numbers is never zero.", ["Ne(5*Rational(1,2)**20, 0)"], "Гишүүн бүр ямар тоонуудын үржвэр вэ?", "What numbers is every term a product of?",
     ("$1,\\ 2,\\ 4,\\ \\ldots$ прогресст тэг гишүүн бий юу?", "Does the sequence $1,\\ 2,\\ 4,\\ \\ldots$ have a zero term?"), ("Гишүүд тэг рүү дөхөж болно, гэвч тэгтэй тэнцэхгүй.", "The terms can get close to zero, but they never equal it."))])
def _(cm, ce, a, wm, we, chk, hm, he, f1, f2):
    rest = [x for x in (AW, SO, NV) if x != a]
    return P(f"«{cm}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"Is this always, sometimes or never true? “{ce}.”",
             a, [(rest[0], "example", f1), (rest[1], "example", f2), (("шалгах боломжгүй", "impossible to tell"), "example", ("Томьёо эсвэл жишээгээр шалгаж болно.", "It can be tested with the formula or with examples."))], (wm, we), (hm, he), chk)


@I_.kind("multi-step", 3, [
    ("last", 20, 210, [(190, "Энэ нь өмнөх мөрийн сүүлийн тоо.", "That is the last number of the row before."), (191, "Энэ нь тухайн мөрийн эхний тоо.", "That is the first number of the row."), (400, "Мөр бүрд $20$ тоо байгаа гэж үзжээ. Мөрүүд өөр өөр урттай.", "This treats every row as having $20$ numbers. The rows have different lengths.")]),
    ("first", 31, 466, [(465, "Энэ нь өмнөх мөрийн сүүлийн тоо.", "That is the last number of the row before."), (496, "Энэ нь тухайн мөрийн сүүлийн тоо.", "That is the last number of the row."), (436, "Энэ нь өмнөх мөрийн эхний тоо.", "That is the first number of the row before.")]),
    ("sum", 10, 505, [(1540, "Энэ нь эхний $10$ мөрийн бүх тооны нийлбэр.", "That is the sum of all the numbers in the first $10$ rows."), (55, "Энэ нь тухайн мөрийн сүүлийн тоо.", "That is the last number of the row."), (46, "Энэ нь тухайн мөрийн эхний тоо.", "That is the first number of the row.")])])
def _(k, n, v, w):
    q = {"last": ("сүүлийн тоог", "last number"), "first": ("эхний тоог", "first number"), "sum": ("тоонуудын нийлбэрийг", "sum of the numbers")}[k]
    T = n * (n + 1) // 2
    t = lambda h: table(h, [["$1$", "$1$"], ["$2$", "$2,\\ 3$"], ["$3$", "$4,\\ 5,\\ 6$"], ["$4$", "$7,\\ 8,\\ 9,\\ 10$"]])
    why = {"last": (f"Эхний ${n}$ мөрөнд $\\frac{{{n} \\cdot {n+1}}}{{2}} = {T}$ тоо бий. Сүүлийнх нь ${T}$.", f"The first ${n}$ rows hold $\\frac{{{n} \\cdot {n+1}}}{{2}} = {T}$ numbers. The last one is ${T}$."),
           "first": (f"Эхний ${n-1}$ мөрөнд $\\frac{{{n-1} \\cdot {n}}}{{2}} = {T-n}$ тоо бий. Дараагийнх нь ${T-n+1}$.", f"The first ${n-1}$ rows hold $\\frac{{{n-1} \\cdot {n}}}{{2}} = {T-n}$ numbers. The next one is ${T-n+1}$."),
           "sum": (f"Эхний тоо ${T-n+1}$, сүүлийн тоо ${T}$, нийт ${n}$ тоо. $\\frac{{{n} \\cdot ({T-n+1} + {T})}}{{2}} = {v}$.", f"The first number is ${T-n+1}$, the last is ${T}$, and there are ${n}$ numbers. $\\frac{{{n} \\cdot ({T-n+1} + {T})}}{{2}} = {v}$.")}[k]
    chk = {"last": f"Eq({n}*{n+1}, 2*{v})", "first": f"Eq({n-1}*{n}+2, 2*{v})", "sum": f"Eq({n}*({T-n+1}+{T}), 2*{v})"}[k]
    return P(f"Натурал тоонуудыг хүснэгтэд үзүүлсэнчлэн мөр мөрөөр бичнэ. $k$ дугаартай мөрөнд $k$ тоо байна. $k = {n}$ дугаартай мөрийн {q[0]} олоорой." + t(["Мөр", "Тоонууд"]), f"The natural numbers are written in rows as the table shows. Row $k$ has $k$ numbers. Find the {q[1]} in row $k = {n}$." + t(["Row", "Numbers"]),
             m(v), [(m(x[0]), "count", x[1:]) for x in w], why, ("Өмнөх мөрүүдэд нийт хэдэн тоо байгааг олоорой.", "Find how many numbers there are in the rows before."), [chk])


@I_.kind("reverse", 3, [(2, 12, 2), (3, 18, 2), (1, 15, 3)])
def _(a, b, r):
    x, y, r2, h = a * r, a * r * r, Q(1, 2) - r, Q(b - a, 3)
    o = lambda p, q: f"$x = {rat(p)},\\ y = {rat(q)}$"
    c = "" if a == 1 else str(a)
    s = f"$x = {c}r$, $y = {c}r^2$. $2y = x + {b}$, ${2*a}r^2 - {c}r - {b} = 0$, $r = {r}$"
    return P(f"${a},\\ x,\\ y$ нь геометр прогресс, $x,\\ y,\\ {b}$ нь арифметик прогресс, $x > 0$. $x$ ба $y$-ийг олоорой.", f"${a},\\ x,\\ y$ is a geometric sequence, $x,\\ y,\\ {b}$ is an arithmetic sequence, and $x > 0$. Find $x$ and $y$.",
             o(x, y), [(o(a + h, a + 2 * h), "arith-geo", ("Дөрвөн тоог бүгдийг арифметик прогресс гэж үзжээ. Эхний гурав нь геометр.", "All four numbers were taken as arithmetic. The first three are geometric.")), (o(a * r2, a * r2 * r2), "sign", ("Нөхцөлд $x > 0$ гэж өгсөн.", "The problem says $x > 0$.")), (o(y, x), "swap", ("$x$ ба $y$-ийн утгыг сольжээ.", "The values of $x$ and $y$ are swapped."))],
             (f"{s} эсвэл $r = {rat(r2)}$. $x > 0$ тул $x = {x}$, $y = {y}$.", f"{s} or $r = {rat(r2)}$. Since $x > 0$, $x = {x}$, $y = {y}$."),
             ("$x$ ба $y$-ийг харьцаа $r$-ээр илэрхийлээрэй.", "Write $x$ and $y$ with the ratio $r$."), [f"Eq({x}**2, {a}*{y})", f"Eq(2*{y}, {x}+{b})"])


@I_.kind("multi-step", 3, [(3, 4, 2, 5, 4, 9), (5, 6, 3, 4, 5, 24), (1, 9, 4, 6, 6, 54)])
def _(a, d, b, e, k, bad):
    c = next(v for v in range(max(a, b), 500) if (v - a) % d == 0 and (v - b) % e == 0)
    L = d * e // math.gcd(d, e)
    v, p, q = c + (k - 1) * L, aseq(a, d), aseq(b, e)
    s = f"${c} + {k-1} \\cdot {L} = {v}$"
    return P(f"${p}$ ба ${q}$ хоёр арифметик прогресст хоёуланд нь байдаг тоонуудыг өсөх дарааллаар бичив. Тэдгээрийн {({4: 'дөрөв дэхийг', 5: 'тав дахийг', 6: 'зургаа дахийг'})[k]} олоорой.", f"The numbers that are in both of the arithmetic sequences ${p}$ and ${q}$ are written in increasing order. Find the {({4: 'fourth', 5: 'fifth', 6: 'sixth'})[k]} of them.",
             m(v), [(m(c + (k - 1) * bad), "step", (f"Нийтлэг тоонуудын ялгавар нь ${bad}$ биш, ${L}$. Энэ нь ${d}$ ба ${e}$ хоёрын хамгийн бага ерөнхий хуваагдагч.", f"The common numbers are ${L}$ apart, not ${bad}$. That is the least common multiple of ${d}$ and ${e}$.")), (m(c + k * L), "steps", (f"Эхний нийтлэг тооноос ${k}$ биш, ${k-1}$ алхам хийнэ.", f"Take ${k-1}$ steps from the first common number, not ${k}$.")),
                    (m(ap(a, d, k)), "position", (f"Энэ нь эхний прогрессийн $a_{k}$ гишүүн.", f"That is the term $a_{k}$ of the first sequence."))],
             (f"Эхний нийтлэг тоо ${c}$, дараагийнх нь ${c+L}$. Нийтлэг тоонууд ${L}$ ялгавартай арифметик прогресс үүсгэнэ: {s}.", f"The first common number is ${c}$ and the next is ${c+L}$. They form an arithmetic sequence with difference ${L}$: {s}."),
             ("Эхний хоёр нийтлэг тоог олоорой.", "Find the first two common numbers."), [f"Eq(Mod({v}-{a}, {d}), 0)", f"Eq(Mod({v}-{b}, {e}), 0)", f"Eq({c}+{k-1}*{L}, {v})"])


@I_.kind("multi-step", 3, [(10, 100, 300), (5, 40, 65), (8, 24, 80)])
def _(n, s, t):
    b = t - s
    c = 2 * b - s
    d = Q(b - s, n * n)
    a = Q(s, n) - (n - 1) * d / 2
    end = f"$S_{{{3*n}}} = {t} + {c} = {t+c}$."
    return P(f"$S_n$ нь арифметик прогрессийн эхний $n$ гишүүний нийлбэр. $S_{{{n}}} = {s}$, $S_{{{2*n}}} = {t}$. $S_{{{3*n}}}$ нийлбэрийг олоорой.", f"$S_n$ is the sum of the first $n$ terms of an arithmetic sequence, $S_{{{n}}} = {s}$ and $S_{{{2*n}}} = {t}$. Find $S_{{{3*n}}}$.",
             m(t + c), [(m(t + b), "constant", (f"Гурав дахь ${n}$ гишүүний нийлбэр хоёр дахь ${n}$ гишүүнийхтэй тэнцэхгүй.", f"The third group of ${n}$ terms does not have the same sum as the second group of ${n}$.")), (m(s + t), "constant", (f"$S_{{{n}}}$ ба $S_{{{2*n}}}$ хоёрыг нэмбэл эхний ${n}$ гишүүнийг хоёр удаа тооцно.", f"Adding $S_{{{n}}}$ and $S_{{{2*n}}}$ counts the first ${n}$ terms twice.")),
                        (m(c), "short-sum", (f"Энэ нь зөвхөн сүүлийн ${n}$ гишүүний нийлбэр.", f"That is the sum of only the last ${n}$ terms."))],
             (f"Гишүүдийг ${n}$-аар бүлэглэхэд нийлбэрүүд нь арифметик прогресс үүсгэнэ: ${s},\\ {b},\\ {c}$. {end}".replace(f"${n}$-аар", W(n, "ins")), f"In groups of ${n}$ terms the sums form an arithmetic sequence: ${s},\\ {b},\\ {c}$. {end}"),
             (f"Эхний ${n}$ ба дараагийн ${n}$ гишүүний нийлбэрийг жишээрэй.", f"Compare the sum of the first ${n}$ terms with the sum of the next ${n}$."),
             [f"Eq({S(sa(a, d, n))}, {s})", f"Eq({S(sa(a, d, 2*n))}, {t})", f"Eq({S(sa(a, d, 3*n))}, {t+c})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санаа нэгтгэсэн бодлогууд.", "Problems that join several ideas."),
         ("Дараалал дахь далд зүй тогтлыг олж хэрэглэх.", "Find a hidden pattern in a sequence and use it."),
         ("Эхний хэдэн гишүүнийг бичээд зүй тогтлыг ажиглана.", "Write out a few terms and look for a pattern."))


@Z.kind("multi-step", 3, [(2, "1 - \\frac{1}{a_{n-1}}", lambda a: 1 - 1 / a, 100), (3, "\\frac{1}{1 - a_{n-1}}", lambda a: 1 / (1 - a), 50), (2, "\\frac{a_{n-1} - 1}{a_{n-1} + 1}", lambda a: (a - 1) / (a + 1), 2023)])
def _(a, rule, g, k):
    c = [Q(a)]
    while g(c[-1]) != a:
        c.append(g(c[-1]))
    n = len(c)
    j = (k - 1) % n
    v, ts = c[j], ",\\ ".join(rat(x) for x in c + [c[0]])
    s = f"${k} = {n} \\cdot {(k-1)//n} + {j+1}$"
    other = [(m(x), "cycle", (f"Энэ утга давталтын өөр байрлалд байна. ${k}$-ийг {W(n, 'dat')} хуваахад гарах үлдэгдлийг шалгаарай.".replace(f"${k}$-ийг", W(k, "acc")), f"That value stands at another place in the cycle. Check the remainder when ${k}$ is divided by ${n}$.")) for i, x in enumerate(c) if i != j]
    return P(f"$a_1 = {a}$, $a_n = {rule}$ рекуррент дүрмээр өгсөн дарааллын $a_{{{k}}}$ гишүүнийг олоорой.", f"A sequence has $a_1 = {a}$ and $a_n = {rule}$. Find $a_{{{k}}}$.",
             m(v), other + [(m(-v), "sign", ("Ийм утга энэ дараалалд байхгүй. Тэмдгийг шалгаарай.", "This value is not in the sequence. Check the sign."))],
             (f"Гишүүд нь ${ts},\\ \\ldots$. Давталт ${n}$ гишүүнтэй. {s} тул $a_{{{k}}} = a_{{{j+1}}} = {rat(v)}$.", f"The terms are ${ts},\\ \\ldots$. They repeat in blocks of ${n}$. {s}, so $a_{{{k}}} = a_{{{j+1}}} = {rat(v)}$."),
             ("Эхний таван гишүүнийг бодоод давталтыг хайгаарай.", "Work out the first five terms and look for a repetition."), [f"Eq({k}, {n}*{(k-1)//n}+{j+1})", f"Eq({S(g(c[-1]))}, {a})"])


@Z.kind("multi-step", 3, [(1, 1, 99), (1, 2, 19), (2, 3, 29)])
def _(a, h, z):
    v = Q(1, h) * (Q(1, a) - Q(1, z + h))
    fr = lambda p: f"\\frac{{1}}{{{p} \\cdot {p+h}}}"
    pre, one = "" if h == 1 else f"\\frac{{1}}{{{h}}}", rat(Q(1, a))
    wrap = lambda x: x if h == 1 else f"{pre}\\left({x}\\right)"
    idn = f"\\frac{{1}}{{k(k + {h})}} = " + wrap(f"\\frac{{1}}{{k}} - \\frac{{1}}{{k + {h}}}")
    t = f"{fr(a)} + {fr(a+h)} + \\ldots + {fr(z)}"
    end = f"${wrap(f'{one} - {F(1, z+h)}')} = {rat(v)}$"
    w = [(m(v * h), "factor", (f"Хаалтны өмнөх ${pre}$ үржүүлэгчийг орхижээ.", f"The factor ${pre}$ in front of the brackets was left out."))] if h > 1 else []
    return P(f"${idn}$ тэнцэтгэлийг ашиглан ${t}$ нийлбэрийг олоорой.", f"Use ${idn}$ to find the sum ${t}$.",
             m(v), w + [(m(Q(1, h * a)), "cancel", ("Сүүлийн бутархай хураагдахгүй үлдэнэ.", "The last fraction does not cancel.")), (m(Q(1, h * (z + h))), "cancel", ("Эхний бутархай ч хураагдахгүй үлдэнэ. Хоёр захын ялгаврыг авна.", "The first fraction does not cancel either. Take the difference of the two ends.")),
                        (m(Q(1, h) * (Q(1, a) - Q(1, z))), "short-sum", ("Нийлбэрийн сүүлийн нэмэгдэхүүнийг орхижээ.", "The last fraction in the sum was left out."))],
             (f"Дундах бутархайнууд хураагдана: {end}.", f"The fractions in the middle cancel: {end}."), ("Эхний гурван нэмэгдэхүүнийг ялгавар болгож бичээд юу хураагдахыг хараарай.", "Write the first three fractions as differences and see what cancels."),
             [f"Eq({S(sum(Q(1, p*(p+h)) for p in range(a, z+1, h)))}, {S(v)})"])


@Z.kind("multi-step", 3, [(9, 5), (1, 6), (2, 5)])
def _(d, n):
    t = [int(str(d) * k) for k in range(1, n + 1)]
    v, ten, c = sum(t), Q(10 * (10 ** n - 1), 9), Q(d, 9)
    body = f"(10 + 10^2 + \\ldots + 10^{n}) - {n}"
    body = body if d == 9 else f"{rat(c)}\\left({body}\\right)"
    two = f"${t[0]} = {'' if d == 9 else rat(c)}{'10 - 1' if d == 9 else '(10 - 1)'}$", f"${t[1]} = {'10^2 - 1' if d == 9 else rat(c) + '(10^2 - 1)'}$"
    st = f"{' + '.join(big(x) for x in t[:3])} + \\ldots + {big(t[-1])}"
    return P(f"${st}$ нийлбэрийг олоорой. Сүүлийн нэмэгдэхүүн ${n}$ цифртэй.", f"Find the sum ${st}$. The last number has ${n}$ digits.",
             mb(v), [(mb(c * ten), "short", ("Нэмэгдэхүүн бүрд хасах нэг байгааг орхижээ.", "The one that is subtracted in every number was left out.")), (mb(c * (ten + n)), "sign", ("Хасах ёстой хэсгийг нэмжээ.", "The part to be subtracted was added.")), (mb(v - t[-1]), "short-sum", ("Сүүлийн нэмэгдэхүүнийг орхижээ.", "The last number was left out."))],
             (f"${body} = {big(v)}$.",) * 2, (f"{two[0]}, {two[1]} гэж бичээрэй.", f"Write {two[0]}, {two[1]}."), [f"Eq({'+'.join(map(str, t))}, {v})", f"Eq({S(c)}*({ten}-{n}), {v})"])


@Z.kind("reverse", 3, [
    (1, "нийлбэртэй тэнцүү", "equal to the sum"), (3, "нийлбэрээс $3$ дахин их", "$3$ times the sum"), (Q(1, 2), "нийлбэрийн хагастай тэнцүү", "half the sum")])
def _(k, mn, en):
    r, one = 1 / (Q(k) + 1), k == 1
    ks = "" if one else rat(k) + " \\cdot "
    test = ("Эхний гишүүнийг $1$ гэж аваад нөхцөлийг шалгаарай.", "Take $1$ as the first term and test the condition.")
    return P(f"Эерэг гишүүдтэй төгсгөлгүй геометр цувааны гишүүн бүр түүнээс хойших бүх гишүүний {mn}. Харьцааг олоорой.", f"In an infinite geometric series with positive terms, every term is {en} of all the terms after it. Find the ratio.",
             m(r), [(m(1 / Q(k)), "next-only", ("$r = 1$ үед цуваа нийлэхгүй.", "For $r = 1$ the series does not converge.") if one else ("Зөвхөн дараагийн нэг гишүүнтэй жишжээ. Хойших бүх гишүүний нийлбэрийг авна.", "It was compared with the next term only. Take the sum of all the later terms.")),
                    (m(1 / r), "upside-down", ("Харьцааг урвуу авчээ. Нийлэхийн тулд $r < 1$ байх ёстой.", "The ratio is upside down. For the series to converge, $r < 1$.")), (m(1 / (Q(k) + 2)), "check", test), (m(Q(1, 4)), "check", test)],
             (f"$a = {ks}\\frac{{ar}}{{1 - r}}$, $1 - r = {'' if one else rat(k)}r$, $r = {rat(r)}$.",) * 2, ("$a$ гишүүний дараах цуваа $ar$ гишүүнээс эхэлнэ.", "The series after the term $a$ starts with $ar$."), [f"Eq(1, {S(k)}*{S(r)}/(1-{S(r)}))"])


@Z.kind("reverse", 3, [(9, 2), (7, 3), (5, 10)])
def _(n, x):
    k = (n + 1) // 2
    s1 = f"$a_1 \\cdot a_{n} = a_2 \\cdot a_{n-1} = a_{k}^2$" if n == 5 else f"$a_1 \\cdot a_{n} = a_2 \\cdot a_{n-1} = \\ldots = a_{k}^2$"
    s2 = f"${x}^{n-1} \\cdot {x} = {x}^{n} = {big(x**n)}$"
    return P(f"Эерэг гишүүдтэй геометр прогрессийн $a_{k} = {x}$. Эхний ${n}$ гишүүний үржвэрийг олоорой.", f"A geometric sequence with positive terms has $a_{k} = {x}$. Find the product of its first ${n}$ terms.",
             mb(x ** n), [(mb(n * x), "sum", ("Дундах гишүүнийг гишүүний тоогоор үржүүлжээ. Энэ нь нийлбэрийн арга.", "The middle term was multiplied by the number of terms. That is a method for sums.")), (mb(x ** (n - 1)), "short", ("Дундах гишүүнийг өөрийг нь үржүүлээгүй байна.", "The middle term itself was left out.")), (mb(x ** (n + 1)), "long", ("Дундах гишүүнийг хоёр удаа үржүүлжээ. Түүнд хос байхгүй.", "The middle term was used twice. It has no partner."))],
             (f"{s1}. ${(n-1)//2}$ хос ба дундах гишүүн: {s2}.", f"{s1}. There are ${(n-1)//2}$ pairs and the middle term: {s2}."),
             (f"$a_1$ ба $a_{n}$, $a_2$ ба $a_{n-1}$ гишүүдийг хосолж үржүүлээрэй.", f"Pair $a_1$ with $a_{n}$ and $a_2$ with $a_{n-1}$ and multiply."), [f"Eq({x}**{n}, {x**n})", f"Eq(1+{n}, 2*{k})"])


PARTS = [A, B_, C, D, E, G_, H_, I_, Z]
