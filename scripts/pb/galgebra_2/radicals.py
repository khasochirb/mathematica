# -*- coding: utf-8 -*-
"""Algebra 2 · Radicals and rational exponents.

Skill: read a rational exponent as a root and a power and use every exponent
law on it, simplify and combine radicals, clear a denominator, solve equations
with one root, two roots or a repeated part, and undo a function.
What goes wrong: the two numbers of m/n change places, a negative exponent
makes the answer negative, an even root loses its absolute value, a square is
taken term by term, a root brought in by squaring is kept, a root lost by
dividing is never missed, the plus-minus of an even power is forgotten, and an
inverse keeps the wrong branch or the wrong domain.
Can do it: sees the structure (a conjugate, a repeated root, a symmetry) that
shortens the work, says which candidates are real solutions and why, and turns
a drawing or a story into an equation with a root.
"""
from math import atan, cos, isqrt, sin

from bank_kit import F, P, Part, Q, R, S, W, WHY, big, curve, dec, lin, plane, rat, seg, sg, table
from galgebra_1.factoring import drawing, grid_rect

UNIT, PREFIX = "radicals-and-rational-exponents", "alg2-ra"
TITLE = ("Язгуур ба рационал илтгэгч", "Radicals & Rational Exponents")
BLURB = ("Рационал илтгэгч ба зэргийн хууль, язгуурт үйлдэл, хуваарийг иррационалаас чөлөөлөх, нэг ба хоёр язгууртай тэгшитгэл, орлуулга, урвуу функц, загварчлал.",
         "Rational exponents and their laws, operations with radicals, rationalising, equations with one and two radicals, substitution, inverse functions and models.")
MASTERY = {
    "skill": ("Рационал илтгэгчийг язгуураар уншиж, зэргийн хуулиар хялбарчилж, хуваарийг иррационалаас чөлөөлж, язгуурт тэгшитгэлийг шалгалттай бодож, урвуу функцийг тодорхойлогдох мужтай нь олно.",
              "Read rational exponents as roots, simplify with the exponent laws, rationalise denominators, solve radical equations with a check, and find an inverse together with its domain."),
    "mistakes": [
        ("$a^{m/n}$ зэргийн хүртвэр, хуваарийн үүргийг солих.", "Swapping the roles of the top and the bottom of $a^{m/n}$."),
        ("Сөрөг илтгэгчээс болж хариуг сөрөг болгох.", "Letting a negative exponent make the answer negative."),
        ("$\\sqrt{x^2}$-ийг үргэлж $x$ гэж бичих.", "Always writing $x$ for $\\sqrt{x^2}$."),
        ("Квадрат зэрэгт дэвшүүлснээр орж ирсэн гадны шийдийг үлдээх.", "Keeping an extraneous solution that squaring brought in."),
        ("Язгуурт илэрхийлэлд хуваагаад шийд алдах.", "Losing a solution by dividing by a radical."),
        ("Хязгаарласан функцийн урвууд буруу тэмдэгтэй язгуур авах.", "Taking the root with the wrong sign in the inverse of a restricted function."),
    ],
    "canDo": ("Хосмог, давтагдсан хэсэг, тэгш хэмийг ашиглаж бодолтыг товчилж, гарсан шийд бүрийг шалгаж, зураг, өгүүлбэрээс язгуурт тэгшитгэл зохиож бодно.",
              "Use a conjugate, a repeated part or a symmetry to shorten the work, check every candidate, and turn a drawing or a story into a radical equation."),
}
WHY.update({
    "ra-flip-exp": ("Илтгэгчийн хүртвэр, хуваарийг сольжээ. Хуваарь нь язгуурын индекс, хүртвэр нь зэрэг.", "The top and the bottom of the exponent are swapped. The bottom is the root and the top is the power."),
    "ra-neg-lost": ("Илтгэгчийн хасах тэмдгийг орхижээ.", "The minus sign of the exponent was ignored."),
    "ra-neg-exp": ("Сөрөг илтгэгч урвуу тоог заана. Хариу сөрөг болохгүй.", "A negative exponent means a reciprocal. It does not make the answer negative."),
    "ra-coef": ("Өмнөх тоог бас тэр зэрэгт дэвшүүлнэ.", "The number in front is raised to that power as well."),
    "ra-coef-times": ("Өмнөх тоог илтгэгчээр үржүүлжээ. Түүнийг тэр зэрэгт дэвшүүлэх ёстой.", "The number in front was multiplied by the exponent. It has to be raised to that power."),
    "ra-middle": ("Дундах гишүүнийг орхижээ.", "The middle term was left out."),
    "ra-sign": ("Тэмдэг буруу байна. Дахин шалгаарай.", "A sign is wrong. Check it again."),
    "ra-halfway": ("Энэ нь завсрын утга. Асуусан зүйл хараахан биш.", "That is a value from the middle of the work, not yet what is asked."),
    "ra-under-root": ("Язгуур доорх тоонуудыг нэмж, хасаж болохгүй.", "Numbers under roots cannot be added or subtracted."),
    "ra-extraneous": ("Гадны шийд үлджээ. Утга бүрийг анхны тэгшитгэлд тавьж шалгаарай.", "An extraneous solution was kept. Test every value in the original equation."),
    "ra-missed": ("Нэг шийдийг орхижээ.", "A solution is missing."),
    "ra-flip": ("Тэнцэтгэл бишийн тэмдэг эсрэг байна.", "The inequality points the wrong way."),
    "ra-strict": ("Захын утга өөрөө тохирох эсэхийг шалгаарай.", "Check whether the end value itself fits."),
    "ra-linear": ("Энд пропорциональ хамаарал алга. Язгуур эсвэл зэргийг анхаараарай.", "The quantities are not proportional. Mind the root or the power."),
    "ra-not-squared": ("Язгуурыг арилгахдаа нөгөө талыг квадрат зэрэгт дэвшүүлээгүй байна.", "The root was removed but the other side was not squared."),
    "ra-forward": ("Энэ нь $f$-ийн утга. Урвуу функц гаралтаас оролт руу явна.", "That is a value of $f$. The inverse goes from the output to the input."),
    "ra-domain": ("Энэ тоон дээр анхны тэгшитгэлийн нэг язгуур утгагүй болно.", "For this number a root in the original equation has no value."),
    "ra-count": ("Тооллогоо шалгаарай. Захын тоонууд орсон эсэхийг хараарай.", "Check the count, and look at the numbers at the ends."),
    "ra-order": ("Ялгавар бүрийг хосмогоор нь үржүүлж, хуваарийг нь жишээрэй.", "Multiply each difference by its conjugate and compare the denominators."),
    "ra-ends": ("Энэ нь оролтын завсар. Урвуу функцийн оролт нь $f$-ийн гаралт.", "That is the interval of inputs. The inputs of the inverse are the outputs of $f$."),
    "ra-claim": ("Эерэг, сөрөг хэд хэдэн тоо тавьж шалгаарай.", "Test it with several positive and negative numbers."),
})
ASN = {"A": ("үргэлж", "always"), "S": ("заримдаа", "sometimes"), "N": ("хэзээ ч үгүй", "never")}


# --- helpers ----------------------------------------------------------------
def m(t):
    return f"${t}$"


def n(v):
    return m(rat(v))


def e(p):
    p = Q(p)
    return f"{p.p}/{p.q}" if p.q > 1 else str(p.p)


def pw(b, p):
    """A power with its exponent on one line: x^{2/3}, x, 1."""
    p = Q(p)
    if p == 1:
        return str(b)
    t = e(p)
    return f"{b}^{t}" if len(t) == 1 else f"{b}^{{{t}}}"


def cr(c, r, i=2):
    """c times the i-th root of r."""
    c = Q(c)
    if r == 1:
        return rat(c)
    return ("" if c == 1 else "-" if c == -1 else rat(c)) + R(r, i)


def sq(k):
    """k^2 r -> (k, r), r with no square factor."""
    d = max(d for d in range(1, isqrt(k) + 1) if k % (d * d) == 0)
    return d, k // (d * d)


def rt(k):
    """The square root of a whole number in simplest form."""
    return cr(*sq(k))


def xs(*v):
    return "$" + ",\\ ".join(f"x = {rat(a)}" for a in v) + "$"


def near(a, b):
    return f"Abs(N(({a}) - ({b}), 30)) < 10**-15"


def cb(v):
    return -((-v) ** (1 / 3)) if v < 0 else v ** (1 / 3)


def rc(s):
    """The real cube root for a check."""
    return f"real_root({s}, 3)"


def quad(b, c):
    """x^2 + bx + c."""
    t = "x^2"
    if b:
        t += f" {'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}x"
    return t + (f" {sg(c)}" if c else "")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Рационал илтгэгч гэж юу вэ", "What a rational exponent means"),
         ("Илтгэгчийн хуваарь нь язгуур, хүртвэр нь зэрэг. Язгуурыг эхэлж авбал тоо бага байна.", "The bottom of the exponent is the root, the top is the power. Taking the root first keeps the numbers small."),
         ("Рационал зэргийн утгыг олох, график ба язгуураас илтгэгчийг таних.", "Evaluate rational powers and find the exponent from a graph or a root."),
         ("$a^{m/n} = \\left(\\sqrt[n]{a}\\right)^m$, $a^{-p} = \\frac{1}{a^p}$.",) * 2)


@A.kind("stripped-drill", 1, [((2, 5), (4, 3)), ((3, 4), (5, 2)), ((4, 7), (3, 5))])
def _(u, v):
    (a, b), (c, d) = u, v
    rr = lambda i, k: R(pw("x", k), i)
    A_ = lambda p, q: f"$p = {rat(p)},\\ q = {rat(q)}$"
    return P(f"$x > 0$. Хүснэгтийн доод мөрөнд дээд мөрийн илэрхийллийг $x$-ийн зэргээр бичсэн. $p$, $q$ тоог олоорой.{table([m(rr(b, a)), m(F(1, rr(d, c)))], [['$x^p$', '$x^q$']])}",
             f"Let $x > 0$. The bottom row of the table writes each expression of the top row as a power of $x$. Find the numbers $p$ and $q$.{table([m(rr(b, a)), m(F(1, rr(d, c)))], [['$x^p$', '$x^q$']])}",
             A_(Q(a, b), -Q(c, d)), [(A_(Q(b, a), -Q(d, c)), "ra-flip-exp"), (A_(Q(a, b), Q(c, d)), "ra-neg-lost", ("$x$-ийн зэрэг хуваарьт байгаа тул илтгэгч сөрөг болно.", "The power of $x$ is in the denominator, so its exponent is negative.")), (A_(Q(a, b), -Q(d, c)), "ra-flip-exp", ("Хоёр дахь илтгэгчийн хүртвэр, хуваарь солигджээ.", "The top and the bottom of the second exponent are swapped."))],
             (f"${rr(b, a)} = {pw('x', Q(a, b))}$ ба ${F(1, rr(d, c))} = {F(1, pw('x', Q(c, d)))} = {pw('x', -Q(c, d))}$.", f"${rr(b, a)} = {pw('x', Q(a, b))}$ and ${F(1, rr(d, c))} = {F(1, pw('x', Q(c, d)))} = {pw('x', -Q(c, d))}$."),
             ("Язгуурын индекс илтгэгчийн аль хэсэгт очих вэ?", "Which part of the exponent does the index of the root go to?"),
             [near(f"root(3**{a}, {b})", f"3**({S(Q(a, b))})"), near(f"1/root(3**{c}, {d})", f"3**({S(-Q(c, d))})")])


@A.kind("direct", 1, [(64, 2, 3, 32, 3, 5), (125, 4, 3, 25, 3, 2), (81, 3, 4, 27, 2, 3)])
def _(a, p, q, b, r, s):
    x, y = round(a ** (1 / q)), round(b ** (1 / s))
    u, v = x ** p, y ** r
    return P(f"Утгыг олоорой: ${pw(a, Q(p, q))} \\cdot {pw(b, -Q(r, s))}$", f"Evaluate ${pw(a, Q(p, q))} \\cdot {pw(b, -Q(r, s))}$.",
             n(Q(u, v)), [(n(u * v), "ra-neg-lost"), (n(-u * v), "ra-neg-exp"), (n(Q(v, u)), "ra-halfway", ("Урвууг буруу тооноос авчээ. Сөрөг илтгэгч зөвхөн хоёр дахь тоонд байна.", "The reciprocal was taken of the wrong number. Only the second number has a negative exponent."))],
             (f"${pw(a, Q(p, q))} = {x}^{p} = {u}$, ${pw(b, -Q(r, s))} = {F(1, f'{y}^{r}')} = {F(1, v)}$. Үржвэр нь ${rat(Q(u, v))}$.", f"${pw(a, Q(p, q))} = {x}^{p} = {u}$ and ${pw(b, -Q(r, s))} = {F(1, f'{y}^{r}')} = {F(1, v)}$. The product is ${rat(Q(u, v))}$."),
             ("Хоёр зэргийг тус тусад нь, язгуураас нь эхэлж бодоорой.", "Work out the two powers separately, the root first."), [f"Eq({a}**({S(Q(p, q))})*{b}**({S(-Q(r, s))}), {S(Q(u, v))})"])


@A.kind("figure", 2, [(Q(2, 3), 8, 4, 64, 16, (0, 9), (0, 6)), (Q(3, 2), 4, 8, 25, 125, (0, 6), (0, 9)), (Q(1, 3), 8, 2, 125, 5, (0, 9), (0, 4))])
def _(p, a, b, x, y, wx, wy):
    return P(f"Зурагт $y = x^p$ функцийн графикийг өгчээ. График $A$ цэгийг дайрна. $x = {x}$ үеийн $y$-ийн утгыг олоорой.", f"The figure shows the graph of $y = x^p$. It passes through point $A$. Find $y$ when $x = {x}$.",
             n(y), [(n(Q(x * b, a)), "ra-linear"), (n(p), "ra-halfway", ("Энэ нь илтгэгч $p$. Одоо $y$-ийг олоорой.", "That is the exponent $p$. Now find $y$.")), (n(x + b - a), "ra-linear", ("$x$ ба $y$-ийн зөрөө тогтмол биш.", "The difference between $x$ and $y$ is not constant."))],
             (f"$A({a},\\ {b})$ тул ${a}^p = {b}$, эндээс $p = {e(p)}$. Иймд $y = {pw(x, p)} = {y}$.", f"$A({a},\\ {b})$ gives ${a}^p = {b}$, so $p = {e(p)}$. Then $y = {pw(x, p)} = {y}$."),
             ("$A$ цэгийн координатаас эхлээд $p$-г олоорой.", "First find $p$ from the coordinates of $A$."), [f"Eq({a}**({S(p)}), {b})", f"Eq({x}**({S(p)}), {y})"],
             fig=plane(x=wx, y=wy, paths=curve(lambda t: t ** float(p), wx, wy), points=[(a, b, "A")]))


@A.kind("modelling", 2, [("\\sqrt[3]{4}", Q(2, 3)), ("\\sqrt{2}", Q(1, 2)), ("\\sqrt[4]{8}", Q(3, 4))])
def _(t, p):
    k = 12 * p
    return P(f"Төгөлдөр хуурын товчлууруудыг цагаан, хар гэж ялгалгүй зүүнээс баруун тийш дараалуулахад дараагийн товчлуур бүрийн дууны давтамж өмнөхөөсөө $2^{{1/12}}$ дахин их. Хэдэн товчлуураар баруун тийш шилжихэд давтамж ${t}$ дахин ихсэх вэ?",
             f"Take the keys of a piano from left to right, black and white alike. The frequency of each key is $2^{{1/12}}$ times that of the key before it. How many keys to the right must you move for the frequency to become ${t}$ times as large?",
             n(k), [(n(12), "ra-halfway", ("$12$ товчлуур шилжихэд давтамж яг $2$ дахин ихэснэ.", "A move of $12$ keys makes the frequency exactly $2$ times as large.")), (n(12 / p), "ra-flip-exp"), (n(k + 1), "ra-count", ("Эхний товчлуурыг өөрийг нь тоолохгүй, зөвхөн шилжсэн алхмыг тоолно.", "Do not count the starting key, only the moves."))],
             (f"${t} = {pw(2, p)}$. $n$ товчлуур шилжихэд $2^{{n/12}}$ дахин ихэснэ. $\\frac{{n}}{{12}} = {rat(p)}$, $n = {k}$.", f"${t} = {pw(2, p)}$. A move of $n$ keys multiplies by $2^{{n/12}}$. $\\frac{{n}}{{12}} = {rat(p)}$, so $n = {k}$."),
             ("Өгсөн язгуурыг $2$-ын зэрэг болгож бичээрэй.", "Write the given root as a power of $2$."), [near(f"(2**Rational(1,12))**{k}", {Q(2, 3): "root(4,3)", Q(1, 2): "sqrt(2)", Q(3, 4): "root(8,4)"}[p])])


@A.kind("compare", 3, [(Q(3, 4), Q(1, 2)), (Q(1, 3), Q(1, 2)), (Q(1, 2), Q(-1, 2))])
def _(p, q):
    lt = p > q
    ans, bad = ("$0 < a < 1$", "$a > 1$") if lt else ("$a > 1$", "$0 < a < 1$")
    return P(f"$a$ эерэг тоо. ${pw('a', p)} < {pw('a', q)}$ байх $a$-гийн бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"The number $a$ is positive. Write all values of $a$ with ${pw('a', p)} < {pw('a', q)}$ as an inequality.",
             ans, [(bad, "ra-flip", ("$a = 16$ ба $a = \\frac{1}{16}$ гэж авч шалгаарай.", "Test $a = 16$ and $a = \\frac{1}{16}$.")), ("$a > 0$", "ra-claim", ("$1$-ээс бага ба $1$-ээс их тоо авч үзээрэй. Нэг нь тохирохгүй.", "Try a number below $1$ and a number above $1$. One of them fails.")), ("$0 < a \\le 1$" if lt else "$a \\ge 1$", "ra-strict", ("$a = 1$ үед хоёр тал тэнцүү.", "At $a = 1$ the two sides are equal."))],
             ((f"Хоёр талыг эерэг ${pw('a', q)}$ зэрэгт хуваавал ${pw('a', p - q)} < 1$. Илтгэгч эерэг тул $0 < a < 1$.", f"Divide by the positive number ${pw('a', q)}$: ${pw('a', p - q)} < 1$. The exponent is positive, so $0 < a < 1$.") if lt else
              (f"Хоёр талыг эерэг ${pw('a', p)}$ зэрэгт хуваавал $1 < {pw('a', q - p)}$. Илтгэгч эерэг тул $a > 1$.", f"Divide by the positive number ${pw('a', p)}$: $1 < {pw('a', q - p)}$. The exponent is positive, so $a > 1$.")),
             ("$1$-ээс бага эерэг тооны зэрэг илтгэгч нь ихсэхэд өсөх үү, буурах уу?", "Do the powers of a positive number below $1$ grow or shrink as the exponent grows?"),
             [f"({S(Q(1, 16) if lt else 16)})**({S(p)}) < ({S(Q(1, 16) if lt else 16)})**({S(q)})", f"({S(16 if lt else Q(1, 16))})**({S(p)}) > ({S(16 if lt else Q(1, 16))})**({S(q)})"])


@A.kind("find-the-mistake", 3, [(64, 2, 3, 2, 6, ("Билгүүн", "Bilguun")), (729, 2, 3, 3, 6, ("Сараа", "Saraa")), (4096, 3, 4, 2, 12, ("Тэмүүлэн", "Temuulen"))])
def _(a, p, q, b, k, nm):
    good, bad = b ** (k * p // q), b ** (k * q // p)
    w = f"\\left({R(a, p)}\\right)^{q}"
    return P(f"{nm[0]} ${pw(a, Q(p, q))}$ зэргийг ${w}$ гэж буруу бодов. Түүний хариу зөв утгаас хэд дахин их вэ?", f"{nm[1]} worked out ${pw(a, Q(p, q))}$ as ${w}$, which is wrong. How many times as large as the correct value is this result?",
             n(bad // good), [(n(good), "ra-halfway", ("Энэ нь зөв утга өөрөө. Хоёр утгын харьцааг олно.", "That is the correct value itself. Find the ratio of the two values.")), (n(bad), "ra-halfway", ("Энэ нь буруу бодсон утга. Түүнийг зөв утгад хуваана.", "That is the wrong result. Divide it by the correct value.")), (n(Q(q, p) / Q(p, q)), "ra-linear", ("Илтгэгчүүдийг хуваажээ. Зэргүүдийн өөрсдийн утгыг хуваана.", "The exponents were divided. Divide the values of the powers instead."))],
             (f"${a} = {b}^{{{k}}}$ тул зөв утга ${b}^{{{k*p//q}}} = {good}$, буруу утга ${b}^{{{k*q//p}}} = {bad}$. Харьцаа нь ${b}^{{{k*q//p - k*p//q}}} = {bad//good}$.", f"${a} = {b}^{{{k}}}$, so the correct value is ${b}^{{{k*p//q}}} = {good}$ and the wrong one is ${b}^{{{k*q//p}}} = {bad}$. The ratio is ${b}^{{{k*q//p - k*p//q}}} = {bad//good}$."),
             (f"{W(a, 'acc')} {W(b, 'gen')} зэргээр бичээрэй.", f"Write ${a}$ as a power of ${b}$."), [f"Eq({a}**Rational({q},{p})/{a}**Rational({p},{q}), {bad//good})"])


@A.kind("reverse", 3, [(3, 2, 100), (2, 3, 500), (3, 4, 1000)])
def _(p, q, N):
    f = lambda k: len([1 for i in range(1, N + 1) if i ** k <= N])
    c = f(q)
    name = {2: ("гүйцэд квадрат", "a perfect square"), 3: ("гүйцэд куб", "a perfect cube"), 4: ("бүхэл тооны дөрөвдүгээр зэрэг", "a fourth power")}[q]
    big_ = max(i for i in range(1, N) if i ** q <= N)
    return P(f"$1$-ээс ${N}$ хүртэлх натурал $n$ тоонуудын хэдэд нь ${pw('n', Q(p, q))}$ бүхэл тоо байх вэ?", f"For how many natural numbers $n$ from $1$ to ${N}$ is ${pw('n', Q(p, q))}$ a whole number?",
             n(c), [(n(f(p)), "ra-flip-exp"), (n(c - 1), "ra-count", ("$n = 1$ бас тохирно.", "$n = 1$ works as well.")), (n(c + 1), "ra-count", (f"Нэгээр илүү байна. ${big_+1}^{q} = {(big_+1)**q}$ нь {W(N, 'abl')} их.", f"That is one too many. ${big_+1}^{q} = {(big_+1)**q}$ is greater than ${N}$."))],
             (f"$n$ нь {name[0]} байх үед л бүхэл гарна. ${big_}^{q} = {big_**q} \\le {N} < {(big_+1)**q} = {big_+1}^{q}$ тул ${c}$ тоо байна.", f"It is whole only when $n$ is {name[1]}. Since ${big_}^{q} = {big_**q} \\le {N} < {(big_+1)**q} = {big_+1}^{q}$, there are ${c}$ such numbers."),
             (f"${pw('n', Q(p, q))} = \\left({R('n', q)}\\right)^{p}$ гэж бичээрэй. $n$ ямар тоо байх ёстой вэ?", f"Write ${pw('n', Q(p, q))} = \\left({R('n', q)}\\right)^{p}$. What kind of number must $n$ be?"),
             [f"{c}**{q} <= {N}", f"({c}+1)**{q} > {N}"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Илэрхийллийг зэргийн хуулиар хувиргах", "Exponent laws at work"),
         ("Рационал илтгэгчид бүх хууль хэвээр үйлчилнэ. Энд бүх үсэг эерэг тоо.", "Every exponent law still holds. All letters here stand for positive numbers."),
         ("Рационал илтгэгчтэй илэрхийллийг үржүүлэх, задлах, хялбарчлах.", "Multiply out, factor and simplify expressions with rational exponents."),
         ("$x^p x^q = x^{p+q}$, $(x^p)^q = x^{pq}$. $x = (\\sqrt{x})^2$ гэж хараарай.", "$x^p x^q = x^{p+q}$, $(x^p)^q = x^{pq}$. Look at $x$ as $(\\sqrt{x})^2$."))


@B.kind("direct", 1, [(16, 8, -4, 3, 4), (27, -6, 9, 2, 3), (25, 4, -2, 3, 2)])
def _(c, a, b, p, q):
    k = round(c ** (1 / q)) ** p
    A_, B_ = a * p // q, b * p // q

    def w(co, u, v):
        top = "".join(pw(l, i) for l, i in (("x", u), ("y", v)) if i > 0)
        bot = "".join(pw(l, -i) for l, i in (("x", u), ("y", v)) if i < 0)
        co = Q(co)
        t = ("" if co.p == 1 and top else str(co.p)) + top
        bo = ("" if co.q == 1 else str(co.q)) + bot
        return m(F(t, bo) if bo else t)
    return P(f"Хялбарчилж, эерэг илтгэгчээр бичээрэй: $\\left({c}{pw('x', a)}{pw('y', b)}\\right)^{{{p}/{q}}}$", f"Simplify $\\left({c}{pw('x', a)}{pw('y', b)}\\right)^{{{p}/{q}}}$ and write it with positive exponents.",
             w(k, A_, B_), [(w(c, A_, B_), "ra-coef"), (w(Q(c * p, q), A_, B_), "ra-coef-times"), (w(k, abs(A_), abs(B_)), "ra-neg-lost", ("Сөрөг илтгэгчтэй зэрэг хуваарьт шилжинэ.", "A power with a negative exponent moves to the denominator."))],
             (f"${pw(c, Q(p, q))} = {k}$, $x$-ийн илтгэгч ${a} \\cdot {F(p, q)} = {A_}$, $y$-ийн илтгэгч ${b} \\cdot {F(p, q)} = {B_}$.", f"${pw(c, Q(p, q))} = {k}$, the exponent of $x$ is ${a} \\cdot {F(p, q)} = {A_}$ and the exponent of $y$ is ${b} \\cdot {F(p, q)} = {B_}$."),
             ("Гурван үржигдэхүүн тус бүрийг зэрэгт дэвшүүлээрэй.", "Raise each of the three factors to the power."), [f"Eq({c}**Rational({p},{q}), {k})", f"Eq(({a})*Rational({p},{q}), {A_})", f"Eq(({b})*Rational({p},{q}), {B_})"])


@B.kind("figure", 1, [(5, 2), (4, 3), (6, 3)])
def _(a, b):
    return P("Тэгш өнцөгтийг дөрвөн хэсэгт хуваажээ. Гурван хэсгийнх нь талбайг зурагт бичсэн, зүүн дээд хэсэг нь квадрат. Дөрөв дэх хэсгийн талбайг олоорой.", "A rectangle is cut into four parts. The areas of three parts are written in the figure, and the top left part is a square. Find the area of the fourth part.",
             n(a * b), [(n(a + b), "ra-sign", ("Талуудыг нэмжээ. Талбай олохдоо үржүүлнэ.", "The sides were added. An area needs a product.")), (m(f"{a*b}\\sqrt{{x}}"), "ra-halfway", (f"Энэ хэсгийн талууд нь ${a}$ ба ${b}$. Тэдгээрт $\\sqrt{{x}}$ байхгүй.", f"The sides of this part are ${a}$ and ${b}$. They contain no $\\sqrt{{x}}$.")), (m(f"{a*b}x"), "ra-halfway", ("Хөрш хоёр талбайг үржүүлжээ. Дөрөв дэх хэсгийн талуудыг олж үржүүлнэ.", "The two neighbouring areas were multiplied. Find the sides of the fourth part and multiply those."))],
             (f"Квадратын тал $\\sqrt{{x}}$. Зэргэлдээ хоёр хэсгийн нөгөө тал ${a}\\sqrt{{x}} : \\sqrt{{x}} = {a}$ ба ${b}\\sqrt{{x}} : \\sqrt{{x}} = {b}$. Талбай ${a} \\cdot {b} = {a*b}$.", f"The side of the square is $\\sqrt{{x}}$. The other sides of the two neighbouring parts are ${a}\\sqrt{{x}} : \\sqrt{{x}} = {a}$ and ${b}\\sqrt{{x}} : \\sqrt{{x}} = {b}$. The area is ${a} \\cdot {b} = {a*b}$."),
             ("Квадратын талыг $x$-ээр илэрхийлээрэй.", "Write the side of the square in terms of $x$."), [f"Eq(simplify({a}*sqrt(y)*{b}*sqrt(y)/y), {a*b})"],
             fig=grid_rect([2.6, 3.6], [2.6, 1.7], [["x", f"{a}√x"], [f"{b}√x", "?"]], weight=3))


@B.kind("direct", 2, [(-3,), (2,), (-5,)])
def _(c):
    E_ = lambda k, d, t="": f"$x {sg(k)}{t} + \\frac{{{d}}}{{x}}$"
    return P(f"Хаалт нээж хялбарчлаарай: $\\left(x^{{1/2}} {sg(c)}x^{{-1/2}}\\right)^2$", f"Expand and simplify $\\left(x^{{1/2}} {sg(c)}x^{{-1/2}}\\right)^2$.",
             E_(2 * c, c * c), [(f"$x + \\frac{{{c*c}}}{{x}}$", "ra-middle"), (E_(2 * c, abs(c)), "ra-coef", (f"Хоёр дахь гишүүний ${abs(c)}$ тоог бас квадрат зэрэгт дэвшүүлнэ.", f"The number ${abs(c)}$ in the second term is squared as well.")), (E_(2 * c, c * c, "x"), "ra-middle", ("$x^{1/2} \\cdot x^{-1/2} = x^0 = 1$ тул дундах гишүүнд $x$ үлдэхгүй.", "$x^{1/2} \\cdot x^{-1/2} = x^0 = 1$, so no $x$ is left in the middle term."))],
             (f"$x {sg(2*c)} \\cdot x^{{1/2}} \\cdot x^{{-1/2}} + {c*c}x^{{-1}} = x {sg(2*c)} + \\frac{{{c*c}}}{{x}}$.",) * 2,
             ("Нийлбэрийн эсвэл ялгаврын квадратын томьёо хэрэглээрэй.", "Use the formula for the square of a sum or a difference."), [f"Eq(simplify(expand((sqrt(x)+({c})/sqrt(x))**2) - (x+({2*c})+{c*c}/x)), 0)"])


@B.kind("direct", 2, [("\\sqrt{x\\sqrt{x\\sqrt{x}}}", Q(7, 8), Q(1, 8), Q(3, 2), 2, "sqrt(x*sqrt(x*sqrt(x)))"),
                      ("\\sqrt[3]{x\\sqrt[3]{x\\sqrt[3]{x}}}", Q(13, 27), Q(1, 27), Q(1), 3, "root(x*root(x*root(x,3),3),3)"),
                      ("\\sqrt{x\\sqrt[3]{x\\sqrt{x}}}", Q(3, 4), Q(1, 12), Q(4, 3), 2, "sqrt(x*root(x*sqrt(x),3))")])
def _(t, p, pr, su, o, s):
    x = lambda v: m(pw("x", v))
    steps = {Q(7, 8): "x\\sqrt{x} = x^{3/2},\\ x \\cdot x^{3/4} = x^{7/4}", Q(13, 27): "x\\sqrt[3]{x} = x^{4/3},\\ x \\cdot x^{4/9} = x^{13/9}", Q(3, 4): "x\\sqrt{x} = x^{3/2},\\ x \\cdot x^{1/2} = x^{3/2}"}[p]
    return P(f"${t}$ илэрхийллийг $x$-ийн нэг зэрэг болгож бичээрэй.", f"Write ${t}$ as a single power of $x$.",
             x(p), [(x(pr), "ra-halfway", ("Гурван язгуурыг зөвхөн хамгийн доторх $x$-д хэрэглэжээ. Язгуур бүрийн доор бас нэг $x$ үржигдэхүүн байна.", "All three roots were used on the innermost $x$ only. There is one more factor $x$ under every root.")), (x(su), "ra-linear", ("Язгуур доторх язгуурын илтгэгчүүдийг шууд нэмж болохгүй. Дотроос нь эхлээрэй.", "The exponents of nested roots cannot simply be added. Start from the inside.")), (x(p * o), "ra-halfway", ("Хамгийн гадна талын язгуурыг орхижээ.", "The outermost root was left out."))],
             (f"Дотроос нь: ${steps}$. Гадна талын язгуурыг авахад ${pw('x', p)}$.", f"From the inside: ${steps}$. The outer root gives ${pw('x', p)}$."),
             ("Хамгийн доторх язгуураас эхэлж, алхам бүрд нэг зэрэг болгоорой.", "Start with the innermost root and write one power at each step."), [near(f"({s}).subs(x, 5)", f"5**({S(p)})")])


@B.kind("recall", 2, [(Q(5, 2), Q(1, 2), 3), (Q(7, 3), Q(1, 3), 2), (Q(3, 2), Q(-1, 2), 5)])
def _(a, b, k):
    g = lambda p, t: m(pw("x", p) + t)
    return P(f"Гурван үржигдэхүүн болгон задлаарай: ${pw('x', a)} - {k*k}{pw('x', b)}$", f"Factor into three factors: ${pw('x', a)} - {k*k}{pw('x', b)}$",
             g(b, f"(x - {k})(x + {k})"), [(g(b, f"(x - {k})^2"), "ra-middle", (f"$(x - {k})^2$ нээхэд дундах гишүүн гарна. Квадратуудын ялгаврын томьёо хэрэглэнэ.", f"$(x - {k})^2$ has a middle term. Use the difference of squares.")), (g(a, f"(x - {k})(x + {k})"), "ra-halfway", ("Хамгийн бага илтгэгчтэй зэргийг хаалтын гадна гаргана.", "Take out the power with the smallest exponent.")), (g(b, f"(x - {k*k})(x + {k*k})"), "ra-coef", (f"${k*k}$ биш, түүний квадрат язгуурыг хаалтад бичнэ.", f"The brackets need the square root of ${k*k}$, not ${k*k}$ itself."))],
             (f"${pw('x', b)}$ зэргийг хаалтын гадна гаргахад ${e(a)} - {'(' + e(b) + ')' if b < 0 else e(b)} = 2$ тул ${pw('x', b)}(x^2 - {k*k})$. Дараа нь $x^2 - {k*k} = (x - {k})(x + {k})$.", f"Take out ${pw('x', b)}$. Since ${e(a)} - {'(' + e(b) + ')' if b < 0 else e(b)} = 2$, this gives ${pw('x', b)}(x^2 - {k*k})$, and $x^2 - {k*k} = (x - {k})(x + {k})$."),
             ("Хамгийн бага илтгэгчтэй зэргийг хаалтын гадна гаргаарай.", "Take the power with the smallest exponent out of the brackets."), [f"Eq(expand(x**({S(b)})*(x-{k})*(x+{k})), x**({S(a)}) - {k*k}*x**({S(b)}))"])


@B.kind("multi-step", 3, [(-3,), (4,), (-5,)])
def _(c):
    k = abs(c)
    o = "-" if c > 0 else "+"
    return P(f"Бутархайг хялбарчлаарай. Хариунд хуваарь үлдэхгүй: $\\frac{{x\\sqrt{{x}} - {k*k}\\sqrt{{x}}}}{{x {sg(c)}\\sqrt{{x}}}}$", f"Simplify the fraction. The answer has no denominator: $\\frac{{x\\sqrt{{x}} - {k*k}\\sqrt{{x}}}}{{x {sg(c)}\\sqrt{{x}}}}$",
             f"$\\sqrt{{x}} {o} {k}$", [(f"$\\sqrt{{x}} {'+' if o == '-' else '-'} {k}$", "ra-sign", ("Хуваарьт байгаа үржигдэхүүн хураагдаж, нөгөө нь үлдэнэ.", "The factor that is in the denominator cancels and the other one stays.")), (f"$x {o} {k}$", "ra-halfway", (f"$x - {k*k}$ нь $\\sqrt{{x}}$-ийн хувьд квадратуудын ялгавар: $(\\sqrt{{x}})^2 - {k}^2$.", f"$x - {k*k}$ is a difference of squares in $\\sqrt{{x}}$: $(\\sqrt{{x}})^2 - {k}^2$.")), (f"$\\sqrt{{x}} {o} {k*k}$", "ra-coef", (f"$(\\sqrt{{x}})^2 - {k}^2$ задаргаанд ${k*k}$ биш, ${k}$ орно.", f"The factors of $(\\sqrt{{x}})^2 - {k}^2$ contain ${k}$, not ${k*k}$."))],
             (f"$\\frac{{\\sqrt{{x}}(x - {k*k})}}{{\\sqrt{{x}}(\\sqrt{{x}} {sg(c)})}} = \\frac{{(\\sqrt{{x}} - {k})(\\sqrt{{x}} + {k})}}{{\\sqrt{{x}} {sg(c)}}} = \\sqrt{{x}} {o} {k}$.",) * 2,
             ("Хүртвэр, хуваарь хоёроос $\\sqrt{x}$-ийг хаалтын гадна гаргаарай.", "Take $\\sqrt{x}$ out of both the numerator and the denominator."), [f"Eq(expand((sqrt(x)+({-c}))*(x+({c})*sqrt(x))), x*sqrt(x)-{k*k}*sqrt(x))"])


@B.kind("multi-step", 4, [(3,), (4,), (5,)])
def _(s):
    v = s ** 3 - 3 * s
    return P(f"$x^{{1/2}} + x^{{-1/2}} = {s}$ бол $x^{{3/2}} + x^{{-3/2}}$ илэрхийллийн утгыг олоорой.", f"Given $x^{{1/2}} + x^{{-1/2}} = {s}$, find the value of $x^{{3/2}} + x^{{-3/2}}$.",
             n(v), [(n(s ** 3), "ra-middle", ("Нийлбэрийн кубыг нээхэд дундах гишүүд гарна. Тэдгээрийг хасаарай.", "The cube of a sum has middle terms. Take them away.")), (n(s * s - 2), "ra-halfway", ("Энэ нь $x + \\frac{1}{x}$-ийн утга.", "That is the value of $x + \\frac{1}{x}$.")), (n(s ** 3 + 3 * s), "ra-sign", ("Дундах гишүүдийг нэмэх биш, хасна.", "The middle terms are subtracted, not added."))],
             (f"$t = x^{{1/2}}$ гэвэл $\\left(t + \\frac{{1}}{{t}}\\right)^3 = t^3 + \\frac{{1}}{{t^3}} + 3\\left(t + \\frac{{1}}{{t}}\\right)$. Иймд хариу ${s}^3 - 3 \\cdot {s} = {v}$.", f"Let $t = x^{{1/2}}$. Then $\\left(t + \\frac{{1}}{{t}}\\right)^3 = t^3 + \\frac{{1}}{{t^3}} + 3\\left(t + \\frac{{1}}{{t}}\\right)$, so the value is ${s}^3 - 3 \\cdot {s} = {v}$."),
             ("$t = x^{1/2}$ гэж тэмдэглээд нийлбэрийн кубыг бичээрэй.", "Let $t = x^{1/2}$ and write out the cube of the sum."), [f"Eq(expand((t+1/t)**3 - 3*(t+1/t)), expand(t**3+1/t**3))", near(f"(((({s}+sqrt({s*s-4}))/2))**3 + (((({s}+sqrt({s*s-4}))/2))**(-3)))", v)])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Язгуурт үйлдэл", "Operations with radicals"),
         ("Язгуур бүрийг эхлээд хялбарчилна. Тэгш зэргийн язгуур хэзээ ч сөрөг биш.", "Simplify each root first. An even root is never negative."),
         ("Язгуурыг үржүүлэх, индекс нь өөр язгууруудыг нэгтгэх, тэмдгийг зөв тогтоох.", "Multiply roots, combine roots of different index and get the sign right."),
         ("$\\sqrt{a} \\cdot \\sqrt{b} = \\sqrt{ab}$ ($a, b \\ge 0$), $\\sqrt{x^2} = |x|$.",) * 2)


@C.kind("figure", 1, [(6, 3, 10, 15), (10, 2, 15, 6), (14, 7, 6, 21)])
def _(c, r1, r2, p):
    q = rt(c * r2)
    A_ = lambda a, b: f"$p = {a},\\ q = {b}$"
    T = table(["$\\cdot$", m(R(c)), "$p$"], [[m(R(r1)), m(rt(c * r1)), m(rt(r1 * p))], [m(R(r2)), "$q$", m(rt(r2 * p))]])
    return P(f"Үржвэрийн хүснэгтийг язгууруудаар бөглөжээ. $p$, $q$-г олж, хамгийн энгийн язгуур хэлбэрээр бичээрэй.{T}", f"A multiplication table is filled with radicals. Find $p$ and $q$ in simplest radical form.{T}",
             A_(R(p), q), [(A_(p, q), "ra-not-squared", ("$p$-ийн язгуурын тэмдэг алга болжээ.", "The root sign of $p$ was lost.")), (A_(R(p), rt(c + r2)), "ra-under-root", ("$q$ дээр язгуур доорх тоонуудыг нэмжээ. Үржүүлэх ёстой.", "For $q$ the numbers under the roots were added. They have to be multiplied.")), (A_(R(r1 * p - r1), q), "ra-under-root", ("$p$ дээр язгуур доорх тоонуудыг хасжээ. Хуваах ёстой.", "For $p$ the numbers under the roots were subtracted. They have to be divided."))],
             (f"$p = {F(rt(r1*p), R(r1))} = {R(p)}$, $q = {R(c)} \\cdot {R(r2)} = {R(c*r2)} = {q}$.",) * 2,
             (f"$p$-г олохын тулд түүний баганын ${rt(r1*p)}$ үржвэрийг ${R(r1)}$ үржигдэхүүнд хуваагаарай.", f"To find $p$, divide the product ${rt(r1*p)}$ in its column by the factor ${R(r1)}$."), [f"Eq(sqrt({r1})*sqrt({p}), {sq(r1*p)[0]}*sqrt({sq(r1*p)[1]}))", f"Eq(sqrt({r2})*sqrt({p}), {sq(r2*p)[0]}*sqrt({sq(r2*p)[1]}))", f"Eq(sqrt({c})*sqrt({r2}), {sq(c*r2)[0]}*sqrt({sq(c*r2)[1]}))"])


@C.kind("figure", 2, [(5, 2, 3), (6, 2, 2), (4, 1, 5)])
def _(k, j, r):
    a, b = k * k * r, j * j * r
    v = k * (k - j) * r
    H, w = 4.0, 4.0 * j / k
    fig = drawing({"A": (0, 0), "B": (H - w, 0), "C": (H, 0), "D": (H, H), "E": (H - w, H), "G": (0, H)},
                  [{"kind": "polygon", "points": ["A", "B", "E", "G"], "fill": True}, seg("A", "B"), seg("B", "C", f"√{b}"), seg("C", "D", f"√{a}"), seg("D", "E"), seg("E", "G"), seg("G", "A"), seg("B", "E")])
    return P(f"${R(a)}$ см талтай квадратаас ${R(b)}$ см өргөн зурвас хайчилж авав. Зурагт үлдсэн хэсгийг будсан. Түүний талбайг олоорой.", f"A strip ${R(b)}$ cm wide is cut off a square of side ${R(a)}$ cm. The rest is shaded in the figure. Find the area of the shaded part.",
             (f"${v}$ см²", f"${v}$ cm²"), [((f"${a-b}$ см²", f"${a-b}$ cm²"), "ra-under-root", (f"Зурвасын талбайг ${b}$ гэж авчээ. Зурвас нь ${R(b)}$ см талтай квадрат биш, урт нь ${R(a)}$ см.", f"The strip was given area ${b}$. It is not a square of side ${R(b)}$ cm: its length is ${R(a)}$ cm.")), ((f"${k*j*r}$ см²", f"${k*j*r}$ cm²"), "ra-halfway", ("Энэ нь хайчилж авсан зурвасын талбай.", "That is the area of the strip that was cut off.")), ((f"${k*(k-j)}{R(r)}$ см²", f"${k*(k-j)}{R(r)}$ cm²"), "ra-not-squared", (f"${R(r)} \\cdot {R(r)} = {r}$ гэдгийг анхаараарай.", f"Remember that ${R(r)} \\cdot {R(r)} = {r}$."))],
             (f"Үлдсэн өргөн ${R(a)} - {R(b)} = {cr(k, r)} - {cr(j, r)} = {cr(k-j, r)}$. Талбай ${cr(k, r)} \\cdot {cr(k-j, r)} = {v}$ см².", f"The remaining width is ${R(a)} - {R(b)} = {cr(k, r)} - {cr(j, r)} = {cr(k-j, r)}$. The area is ${cr(k, r)} \\cdot {cr(k-j, r)} = {v}$ cm²."),
             ("Үлдсэн хэсгийн өргөнийг нэг язгуураар бичээрэй.", "Write the width of the shaded part with a single root."), [f"Eq(expand(sqrt({a})*(sqrt({a})-sqrt({b}))), {v})"], fig=fig)


@C.kind("direct", 2, [(3, 4, 2), (5, 4, 2), (3, 6, 4)])
def _(r, i, k):
    a, b = r ** (i // 2), k * k * r
    v = k * r
    return P(f"Утгыг олоорой: ${R(a, i)} \\cdot {R(b)}$", f"Evaluate ${R(a, i)} \\cdot {R(b)}$.",
             n(v), [(m(rt(a * b)), "ra-halfway", (f"${R(a, i)}$ язгуурыг квадрат язгуур гэж үзжээ. Индекс нь өөр үед язгуур доорх тоонуудыг шууд үржүүлж болохгүй.", f"${R(a, i)}$ was treated as a square root. With different indices the numbers cannot be multiplied directly.")), (n(k), "ra-halfway", (f"${R(r)} \\cdot {R(r)}$ үржвэрийг орхижээ.", f"The product ${R(r)} \\cdot {R(r)}$ was left out.")), (m(R(a * b, 2 * i)), "ra-linear", ("Язгууруудын индексийг үржүүлж болохгүй. Ижил индекстэй болгож бичнэ.", "The indices cannot be multiplied. Bring the roots to the same index."))],
             (f"${R(a, i)} = {r}^{{{i//2}/{i}}} = {R(r)}$, ${R(b)} = {cr(k, r)}$. Үржвэр ${R(r)} \\cdot {cr(k, r)} = {v}$.", f"${R(a, i)} = {r}^{{{i//2}/{i}}} = {R(r)}$ and ${R(b)} = {cr(k, r)}$. The product is ${R(r)} \\cdot {cr(k, r)} = {v}$."),
             (f"{W(a, 'acc')} {W(r, 'gen')} зэрэг болгож, эхний язгуурыг квадрат язгуур болгоорой.", f"Write ${a}$ as a power of ${r}$ and turn the first root into a square root."), [f"Eq(simplify(root({a},{i})*sqrt({b})), {v})"])


@C.kind("recall", 2, [(3, 2), (5, 3), (2, 4)])
def _(a, b):
    L = lambda k: m(lin(k, 0))
    return P(f"$x < 0$ бол ${R(f'{a*a}x^2')} - {R(f'{b**3}x^3', 3)}$ илэрхийллийг хялбарчлаарай.", f"For $x < 0$, simplify ${R(f'{a*a}x^2')} - {R(f'{b**3}x^3', 3)}$.",
             L(-a - b), [(L(a - b), "ra-claim", (f"$x < 0$ үед ${R(f'{a*a}x^2')}$ нь ${a}x$ биш, учир нь ${a}x$ сөрөг.", f"For $x < 0$, ${R(f'{a*a}x^2')}$ is not ${a}x$, because ${a}x$ is negative.")), (L(b - a), "ra-claim", ("Куб язгуур сөрөг утга авч чадна. Түүний тэмдгийг солих шаардлагагүй.", "A cube root may be negative. Its sign does not need changing.")), (L(a + b), "ra-sign", ("$x$ сөрөг тул энэ илэрхийлэл сөрөг. Харин өгсөн илэрхийллийн хоёр гишүүн хоёулаа эерэг дүн өгнө.", "Since $x$ is negative, this is negative. But both parts of the given expression add something positive."))],
             (f"$x < 0$ тул ${R(f'{a*a}x^2')} = {a}|x| = -{a}x$, харин ${R(f'{b**3}x^3', 3)} = {b}x$. Иймд $-{a}x - {b}x = -{a+b}x$.", f"Since $x < 0$, ${R(f'{a*a}x^2')} = {a}|x| = -{a}x$, while ${R(f'{b**3}x^3', 3)} = {b}x$. So $-{a}x - {b}x = -{a+b}x$."),
             ("$x = -1$ гэж тавиад хоёр язгуурын тэмдгийг хараарай.", "Put $x = -1$ and look at the signs of the two roots."), [f"Eq(sqrt({a*a}*(-2)**2) - {rc(f'{b**3}*(-2)**3')}, {(-a-b)*(-2)})"])


@C.kind("reverse", 3, [(3, 15), (2, 14), (5, 10)])
def _(a, b):
    j, r = sq(a * b)
    A_ = lambda u, v: f"$n = {u},\\ k = {v}$"
    return P(f"$n$, $k$ натурал тоо бөгөөд $\\left({R(a)} + \\sqrt{{n}}\\right)^2 = k + {cr(2*j, r)}$. $n$, $k$-г олоорой.", f"The numbers $n$ and $k$ are natural and $\\left({R(a)} + \\sqrt{{n}}\\right)^2 = k + {cr(2*j, r)}$. Find $n$ and $k$.",
             A_(b, a + b), [(A_(r, a + r), "ra-halfway", (f"$n = {r}$ үед дундах гишүүн $2\\sqrt{{{a*r}}}$ болно. Энэ нь ${cr(2*j, r)}$ биш.", f"With $n = {r}$ the middle term is $2\\sqrt{{{a*r}}}$, not ${cr(2*j, r)}$.")), (A_(4 * b, a + 4 * b), "ra-coef", ("Дундах гишүүний өмнөх $2$ тоог орхижээ.", "The factor $2$ in the middle term was forgotten.")), (A_(b, b), "ra-missed", (f"$k$ дээр ${R(a)}$ язгуурын квадрат, өөрөөр хэлбэл ${a}$ дутуу байна.", f"$k$ is missing the square of ${R(a)}$, that is, ${a}$."))],
             (f"Зүүн тал ${a} + n + 2\\sqrt{{{a}n}}$. $\\sqrt{{{a}n}} = {cr(j, r)}$ тул ${a}n = {a*b}$, $n = {b}$. $k = {a} + {b} = {a+b}$.", f"The left side is ${a} + n + 2\\sqrt{{{a}n}}$. So $\\sqrt{{{a}n}} = {cr(j, r)}$, ${a}n = {a*b}$ and $n = {b}$. Then $k = {a} + {b} = {a+b}$."),
             ("Квадратыг нээж, язгууртай хэсгийг язгууртай хэсэгтэй нь тэнцүүлээрэй.", "Expand the square and match the part with a root on both sides."), [f"Eq(expand((sqrt({a})+sqrt({b}))**2 - {a+b} - {2*j}*sqrt({r})), 0)"])


@C.kind("compare", 3, [("\\sqrt{x^2} = x", "S"), ("\\sqrt[3]{x^3} = x", "A"), ("\\sqrt{x^2 + 1} = x", "N")])
def _(t, a):
    why = {"S": (("$x \\ge 0$ үед үнэн, $x < 0$ үед $\\sqrt{x^2} = -x$ тул худал.", "It is true for $x \\ge 0$. For $x < 0$, $\\sqrt{x^2} = -x$, so it is false."), ["Eq(sqrt(3**2), 3)", "Ne(sqrt((-3)**2), -3)"]),
           "A": (("Куб зэрэг тэмдгийг хадгалдаг. Сөрөг тооны куб язгуур сөрөг тул тэнцэтгэл бүх $x$-д үнэн.", "Cubing keeps the sign, and the cube root of a negative number is negative, so it holds for every $x$."), [f"Eq({rc('(-3)**3')}, -3)", f"Eq({rc('5**3')}, 5)"]),
           "N": (("$x^2 + 1 > x^2$ тул $\\sqrt{x^2 + 1} > |x| \\ge x$. Тэнцэх $x$ байхгүй.", "Since $x^2 + 1 > x^2$, we get $\\sqrt{x^2 + 1} > |x| \\ge x$. No $x$ makes them equal."), ["Eq(expand((x**2+1) - x**2), 1)", "sqrt(100**2+1) > 100"])}[a]
    fb = {"S": {"A": ("$x = -3$ гэж тавиад үзээрэй.", "Try $x = -3$."), "N": ("$x = 3$ гэж тавиад үзээрэй.", "Try $x = 3$.")},
          "A": {"S": ("Энэ тэнцэтгэл худал болох $x$ олоод үзээрэй. Сөрөг тоонд ч куб язгуур бий.", "Try to find an $x$ for which it fails. Negative numbers have cube roots too."), "N": ("$x = 2$ гэж тавиад үзээрэй.", "Try $x = 2$.")},
          "N": {"S": ("Хоёр талыг квадрат зэрэгт дэвшүүлээд ямар тэнцэтгэл гарахыг хараарай.", "Square both sides and see what remains."), "A": ("$x = 0$ гэж тавиад үзээрэй.", "Try $x = 0$.")}}[a]
    return P(f"$x$ бодит тоо бол ${t}$ тэнцэтгэл хэзээ үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"For a real number $x$, how often is ${t}$ true? Write always, sometimes or never.",
             ASN[a], [*[(ASN[b], "ra-claim", fb[b]) for b in "ASN" if b != a], (("зөвхөн $x = 0$ үед", "only when $x = 0$"), "ra-claim", {"S": ("$x = 5$ үед бас үнэн.", "It is true for $x = 5$ as well."), "A": ("$x = 5$ үед бас үнэн.", "It is true for $x = 5$ as well."), "N": ("$x = 0$ үед зүүн тал $1$ болно.", "At $x = 0$ the left side is $1$.")}[a])],
             why[0], ("Эерэг, сөрөг тоо, тэгийг тавьж үзээд ерөнхий шалтгааныг олоорой.", "Try a positive number, a negative number and zero, then look for the general reason."), why[1])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хуваарийг иррационалаас чөлөөлөх", "Rationalising"),
         ("Нэг язгууртай хуваарийг гүйцэд зэрэг хүртэл нөхнө, хоёр гишүүнтийг хосмогоор нь үржүүлнэ.", "Complete a single root to a perfect power. Multiply a two-term denominator by its conjugate."),
         ("Хуваарийг иррационалаас чөлөөлөх аргыг тооцоо, тэгшитгэл, жиших бодлогод ашиглах.", "Use rationalising in calculations, equations and comparisons."),
         ("$(\\sqrt{a} - \\sqrt{b})(\\sqrt{a} + \\sqrt{b}) = a - b$.",) * 2)


@D.kind("direct", 1, [(2, 3, 6), (5, 4, 10), (3, 5, 12)])
def _(r, i, c):
    d = r ** (i - 1)
    g = lambda k, x, j=i: m(cr(k, x, j) if Q(k).q == 1 else F(cr(Q(k).p, x, j), Q(k).q))
    return P(f"Хуваарийг иррационалаас чөлөөлж хялбарчлаарай: ${F(c, R(d, i))}$", f"Rationalise the denominator and simplify: ${F(c, R(d, i))}$",
             g(Q(c, r), r), [(g(Q(c, d), d), "ra-halfway", (f"${R(d, i)} \\cdot {R(d, i)}$ нь ${d}$ биш. Энэ нь квадрат язгуурт л үнэн.", f"${R(d, i)} \\cdot {R(d, i)}$ is not ${d}$. That works for square roots only.")), (g(c, r), "ra-halfway", (f"Хуваарьт гарсан {W(r, 'dat')} хуваагаагүй байна.", f"The division by the ${r}$ in the denominator is missing.")), (g(Q(c, r), r, 2), "ra-linear", ("Язгуурын индекс өөрчлөгджээ.", "The index of the root was changed."))],
             (f"${F(c, R(d, i))} \\cdot {F(R(r, i), R(r, i))} = {F(f'{c}{R(r, i)}', R(r**i, i))} = {F(f'{c}{R(r, i)}', r)} = {cr(Q(c, r), r, i)}$.",) * 2,
             (f"{W(d, 'acc')} юугаар үржүүлбэл ${r}^{i}$ болох вэ?", f"What must ${d}$ be multiplied by to give ${r}^{i}$?"), [f"Eq(simplify({c}/root({d},{i}) - {S(Q(c, r))}*root({r},{i})), 0)"])


@D.kind("find-the-mistake", 2, [(2, 3, 2, 4, ("Номин", "Nomin")), (3, 2, 3, 3, ("Анар", "Anar")), (8, 2, 5, 4, ("Билгүүн", "Bilguun"))])
def _(c, a, r, b, nm):
    d, bad = a * a * r - b * b, a * r - b * b
    k = c // d
    t = lambda q: f"{cr(q * a, r)} + {q * b}"
    w = Q(c, bad)
    neg = f"-\\frac{{{t(-w.p)}}}{{{w.q}}}" if w.q > 1 else f"{cr(w * a, r)} - {-w * b}"
    return P(f"{nm[0]} ${F(c, f'{cr(a, r)} - {b}')}$ бутархайн хуваарийг хосмогоор нь үржүүлэхдээ $({cr(a, r)})^2 = {a*r}$ гэж бодсон тул хариу нь буруу гарчээ. Хуваарийг иррационалаас зөв чөлөөлөөрэй.", f"{nm[1]} multiplied the denominator of ${F(c, f'{cr(a, r)} - {b}')}$ by its conjugate, but used $({cr(a, r)})^2 = {a*r}$ and got a wrong answer. Rationalise the denominator correctly.",
             m(t(k)), [(m(f"{cr(k * a, r)} - {k * b}"), "ra-sign", ("Хосмогт дундах тэмдэг солигдоно.", "The conjugate has the opposite sign in the middle.")), (m(neg), "ra-coef", (f"Алдаа давтагджээ. $({cr(a, r)})^2 = {a}^2 \\cdot {r} = {a*a*r}$.", f"This repeats the mistake. $({cr(a, r)})^2 = {a}^2 \\cdot {r} = {a*a*r}$.")), (m(t(c)), "ra-halfway", (f"Хуваарьт гарсан {W(d, 'dat')} хуваагаагүй байна.", f"The division by the denominator ${d}$ is missing."))],
             (f"$({cr(a, r)})^2 - {b}^2 = {a*a*r} - {b*b} = {d}$ тул ${F(f'{c}({cr(a, r)} + {b})', d)} = {t(k)}$.", f"$({cr(a, r)})^2 - {b}^2 = {a*a*r} - {b*b} = {d}$, so ${F(f'{c}({cr(a, r)} + {b})', d)} = {t(k)}$."),
             (f"$({cr(a, r)})^2$-ыг бодохдоо ${a}$ тоог бас квадрат зэрэгт дэвшүүлнэ.", f"In $({cr(a, r)})^2$ the ${a}$ is squared too."), [f"Eq(simplify({c}/({a}*sqrt({r})-{b}) - ({k*a}*sqrt({r})+{k*b})), 0)"])


@D.kind("figure", 2, [(3, 6), (10, 15), (14, 35)])
def _(a, b):
    c = isqrt(a + b)
    assert c * c == a + b
    h2 = a * b // (c * c)
    s = 6 / c
    hx, hy = a / c * s, (a * b) ** .5 / c * s
    fig = drawing({"A": (0, 0), "B": (6, 0), "C": (hx, hy), "H": (hx, 0), "u": (hx + .3, 0), "v": (hx + .3, .3), "w": (hx, .3)}, [seg("A", "B"), seg("C", "A", f"√{a}"), seg("C", "B", f"√{b}"), seg("C", "H", "h"), seg("u", "v"), seg("v", "w")])
    return P("Зурагт тэгш өнцөгт гурвалжны гипотенузад өндөр буулгажээ. $h$-ийг хамгийн энгийн язгуур хэлбэрээр бичээрэй.", "In the figure the height is drawn to the hypotenuse of a right triangle. Write $h$ in simplest radical form.",
             m(R(h2)), [(m(rt(a * b)), "ra-halfway", ("Энэ нь катетуудын үржвэр. Гипотенузад хуваагаагүй байна.", "That is the product of the legs. It still has to be divided by the hypotenuse.")), (m(F(R(h2), 2)), "ra-halfway", ("Хагас нь илүү орсон байна. Талбайн хоёр томьёоны хоёуланд нь $\\frac{1}{2}$ байгаа.", "There is a half too many. Both formulas for the area contain $\\frac{1}{2}$.")), (n(c), "ra-halfway", ("Энэ нь гипотенузын урт.", "That is the length of the hypotenuse."))],
             (f"Гипотенуз ${R(f'{a} + {b}')} = {c}$. Талбайг хоёр аргаар бичвэл ${R(a)} \\cdot {R(b)} = {c}h$. Иймд $h = {F(rt(a*b), c)} = {R(h2)}$.", f"The hypotenuse is ${R(f'{a} + {b}')} = {c}$. Writing the area in two ways gives ${R(a)} \\cdot {R(b)} = {c}h$, so $h = {F(rt(a*b), c)} = {R(h2)}$."),
             ("Гипотенузыг олоод, талбайг хоёр аргаар бичээрэй.", "Find the hypotenuse, then write the area in two ways."), [f"Eq(simplify(sqrt({a})*sqrt({b})/sqrt({a}+{b}) - sqrt({h2})), 0)"], fig=fig)


@D.kind("multi-step", 3, [(2, 1, 3), (3, 2, 2), (5, 2, 6)])
def _(a, b, r):
    assert a * a - b * b * r == 1
    v = 4 * a * a - 2
    x, y = f"{a} + {cr(b, r)}", f"{a} - {cr(b, r)}"
    return P(f"$x = {x}$ бол $x^2 + \\frac{{1}}{{x^2}}$ илэрхийллийн утгыг олоорой.", f"Let $x = {x}$. Find the value of $x^2 + \\frac{{1}}{{x^2}}$.",
             n(v), [(n(4 * a * a), "ra-middle", ("$\\left(x + \\frac{1}{x}\\right)^2$ доторх $2$-ыг хасаагүй байна.", "The $2$ inside $\\left(x + \\frac{1}{x}\\right)^2$ was not taken away.")), (n(2 * a), "ra-halfway", ("Энэ нь $x + \\frac{1}{x}$-ийн утга.", "That is the value of $x + \\frac{1}{x}$.")), (n(v + 4), "ra-sign", ("$2$-ыг нэмэх биш, хасна.", "The $2$ is subtracted, not added."))],
             (f"$\\frac{{1}}{{x}} = {y}$ тул $x + \\frac{{1}}{{x}} = {2*a}$. Иймд $x^2 + \\frac{{1}}{{x^2}} = {2*a}^2 - 2 = {v}$.", f"$\\frac{{1}}{{x}} = {y}$, so $x + \\frac{{1}}{{x}} = {2*a}$ and $x^2 + \\frac{{1}}{{x^2}} = {2*a}^2 - 2 = {v}$."),
             ("$\\frac{1}{x}$-ийн хуваарийг иррационалаас чөлөөлөөд $x$ дээр нэмээрэй.", "Rationalise $\\frac{1}{x}$ and add it to $x$."), [f"Eq(simplify(({a}+{b}*sqrt({r}))**2 + 1/({a}+{b}*sqrt({r}))**2), {v})"])


@D.kind("recall", 3, [(3, 1, 4), (5, 1, 8), (7, 2, 9)])
def _(r, b, c):
    k = c // (r - b * b)
    X = lambda t: f"$x = {t}$"
    return P(f"$x{R(r)} = {lin(b, c)}$ тэгшитгэлийг бодоорой. Хариуг бутархайгүй бичээрэй.", f"Solve $x{R(r)} = {lin(b, c)}$. Leave no fraction in the answer.",
             X(f"{cr(k, r)} + {k*b}"), [(X(f"{cr(k, r)} - {k*b}"), "ra-sign", ("Хосмогоор үржүүлэхэд хүртвэр дэх тэмдэг солигдоно.", "Multiplying by the conjugate puts the opposite sign in the numerator.")), (X(f"{cr(c, r)} + {c*b}"), "ra-halfway", (f"Хуваарь ${r} - {b*b} = {r-b*b}$ болсон. Түүнд хуваагаагүй байна.", f"The denominator became ${r} - {b*b} = {r-b*b}$. The division by it is missing.")), (X(rat(Q(c, r - b))), "ra-not-squared", (f"${R(r)}$ язгуурын оронд ${r}$ гэж авчээ.", f"${r}$ was used in place of ${R(r)}$."))],
             (f"$x({R(r)} - {b}) = {c}$, $x = {F(c, f'{R(r)} - {b}')} = {F(f'{c}({R(r)} + {b})', r-b*b)} = {cr(k, r)} + {k*b}$.",) * 2,
             ("$x$-тэй гишүүдийг нэг талд цуглуулж, $x$-ийг хаалтын гадна гаргаарай.", "Collect the terms with $x$ on one side and take $x$ out of the brackets."), [f"Eq(expand(sqrt({r})*({k}*sqrt({r})+{k*b}) - {b}*({k}*sqrt({r})+{k*b}) - {c}), 0)"])


@D.kind("compare", 3, [(14, 12, 17), (22, 30, 19), (40, 34, 37)])
def _(*v):
    d = dict(zip("ABC", v))
    o = "".join(sorted(d, key=lambda k: -d[k]))
    defs = ",\\ ".join(f"{k} = {R(d[k]+1)} - {R(d[k])}" for k in "ABC")
    ch = lambda s: m(" < ".join(s))
    return P(f"${defs}$. Тооны машингүйгээр $A$, $B$, $C$ тоог багаас нь их рүү эрэмбэлж, $<$ тэмдгээр холбож бичээрэй.", f"Let ${defs}$. Without a calculator, order $A$, $B$, $C$ from least to greatest and join them with $<$.",
             ch(o), [(ch(o[::-1]), "ra-order", ("Дараалал яг эсрэг байна. Хуваарь их байх тусам бутархай бага.", "The order is exactly reversed. The larger the denominator, the smaller the fraction.")), (ch(o[1] + o[0] + o[2]), "ra-order"), (ch(o[0] + o[2] + o[1]), "ra-order")],
             (f"$\\sqrt{{n+1}} - \\sqrt{{n}} = \\frac{{1}}{{\\sqrt{{n+1}} + \\sqrt{{n}}}}$. $n$ их байх тусам хуваарь их, ялгавар бага. Иймд ${' < '.join(o)}$.", f"$\\sqrt{{n+1}} - \\sqrt{{n}} = \\frac{{1}}{{\\sqrt{{n+1}} + \\sqrt{{n}}}}$. The larger $n$ is, the larger the denominator and the smaller the difference. So ${' < '.join(o)}$."),
             ("Ялгавар бүрийг хүртвэр нь $1$ байх бутархай болгоорой.", "Turn each difference into a fraction with numerator $1$."), [f"sqrt({d[a]}+1)-sqrt({d[a]}) < sqrt({d[b]}+1)-sqrt({d[b]})" for a, b in zip(o, o[1:])])


@D.kind("direct", 4, [(3, -1), (2, 1), (6, -1)])
def _(r, s):
    c = {3: 1, 2: 3, 6: 5}[r]
    den = r + s
    k = Q(c, den)
    op, on = ("+", "-") if s < 0 else ("-", "+")
    a, b = R(r * r, 3), R(r, 3)
    w = lambda t: m(t) if k == 1 else m(F(t, k.q))
    return P(f"$a^3 {'-' if s < 0 else '+'} b^3$ томьёог ашиглаж хуваарийг иррационалаас чөлөөлөөрэй: ${F(c, f'{b} {on} 1')}$", f"Use the formula for $a^3 {'-' if s < 0 else '+'} b^3$ to rationalise the denominator of ${F(c, f'{b} {on} 1')}$.",
             w(f"{a} {op} {b} + 1"), [(w(f"{a} {on} {b} + 1"), "ra-sign", ("Дундах гишүүний тэмдэг буруу. Кубуудын задаргааг дахин хараарай.", "The middle sign is wrong. Look at the factoring of the cubes again.")), (w(f"{b} {op} 1"), "ra-linear", ("Квадрат язгуурын хосмог куб язгуурыг арилгахгүй.", "The conjugate for square roots does not remove a cube root.")), (w(f"{a} {op} 2{b} + 1"), "ra-middle", ("Энэ бол бүтэн квадрат. Кубуудын томьёонд дундах гишүүн $2$-оор үржихгүй.", "That is a perfect square. In the formula for cubes the middle term has no factor $2$."))],
             (f"$({b} {on} 1)({a} {op} {b} + 1) = {r} {on} 1 = {den}$. Хүртвэр, хуваарийг хоёр дахь хаалтаар үржүүлнэ.", f"$({b} {on} 1)({a} {op} {b} + 1) = {r} {on} 1 = {den}$. Multiply the numerator and the denominator by the second bracket."),
             (f"$a = {b}$, $b = 1$ гэж аваарай.", f"Take $a = {b}$ and $b = 1$."), [near(f"{c}/(root({r},3)+({s}))", f"{S(k)}*(root({r*r},3)-({s})*root({r},3)+1)")])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Нэг язгууртай тэгшитгэл ба гадны шийд", "One radical and extraneous solutions"),
          ("Язгуурыг тусгаарлаж, квадрат зэрэгт дэвшүүлээд гарсан утга бүрийг анхны тэгшитгэлд шалгана.", "Isolate the root, square, and test every value in the original equation."),
          ("Язгуурт тэгшитгэлийн нөхцөлийг бичих, гадны ба алдагдсан шийдийг илрүүлэх.", "Write the conditions of a radical equation and detect extraneous and lost solutions."),
          ("$\\sqrt{A} = B$ бол $A = B^2$ ба $B \\ge 0$.", "$\\sqrt{A} = B$ means $A = B^2$ and $B \\ge 0$."))


@E_.kind("stripped-drill", 1, [("x + 19", "x \\ge -19", "6 - 2x", 3, "\\le"), ("2x + 1", "x \\ge -\\frac{1}{2}", "3x - 12", 4, "\\ge"), ("x + 30", "x \\ge -30", "10 - 5x", 2, "\\le")])
def _(a, dom, b, v, s):
    o = "\\ge" if s == "\\le" else "\\le"
    return P(f"$\\sqrt{{{a}}} = {b}$ тэгшитгэлийг бодохгүйгээр, зөвхөн баруун талын илэрхийллээс $x$-д тавигдах нөхцөлийг тэнцэтгэл бишээр бичээрэй.", f"Do not solve $\\sqrt{{{a}}} = {b}$. Write the condition on $x$ that comes from the right side alone, as an inequality.",
             f"$x {s} {v}$", [(f"$x {o} {v}$", "ra-flip"), (m(dom), "ra-halfway", ("Энэ нь язгуур доорх илэрхийллээс, өөрөөр хэлбэл зүүн талаас гарсан нөхцөл.", "That condition comes from under the root, that is, from the left side.")), (f"$x {'<' if s == chr(92) + 'le' else '>'} {v}$", "ra-strict", ("Язгуурын утга $0$ байж болно.", "The value of a root may be $0$."))],
             (f"Квадрат язгуур сөрөг биш тул ${b} \\ge 0$, эндээс $x {s} {v}$.", f"A square root is never negative, so ${b} \\ge 0$, which gives $x {s} {v}$."),
             ("Квадрат язгуур ямар утга авч чаддаггүй вэ?", "Which values can a square root never take?"), [f"Eq(({b.replace('2x', '2*x').replace('3x', '3*x').replace('5x', '5*x')}).subs(x, {v}), 0)", f"({b.replace('2x', '2*x').replace('3x', '3*x').replace('5x', '5*x')}).subs(x, {v}{'-' if s == chr(92) + 'le' else '+'}1) > 0"])


@E_.kind("multi-step", 2, [(1, -3, 3), (2, -3, 4), (-4, -5, 3)])
def _(k, u, v):
    q = quad(-(u + v), u * v)
    good = sorted(t for t in {k, u, v} if t >= k)
    out = [t for t in (u, v) if t < k][0]
    return P(f"$({q})\\sqrt{{{lin(1, -k)}}} = 0$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of $({q})\\sqrt{{{lin(1, -k)}}} = 0$.",
             xs(*good), [(xs(*sorted((k, u, v))), "ra-domain", (f"$x = {out}$ үед язгуур доорх тоо сөрөг болно.", f"At $x = {out}$ the number under the root is negative.")), (xs(u, v), "ra-domain", ("Язгуур өөрөө тэг болох утгыг орхиж, язгуур утгагүй байх утгыг үлдээжээ.", "The value that makes the root zero is missing, and a value for which the root does not exist was kept.")), (xs(*[t for t in good if t != k]), "ra-missed", ("Язгуур өөрөө тэг болох утгыг орхижээ.", "The value that makes the root itself zero is missing."))],
             (f"$x = {k}$ үед язгуур тэг. ${q} = 0$ тэгшитгэлээс $x = {u}$ эсвэл $x = {v}$, гэхдээ $x \\ge {k}$ байх ёстой тул ${out}$ хасагдана.", f"The root is zero at $x = {k}$. From ${q} = 0$ we get $x = {u}$ or $x = {v}$, but $x \\ge {k}$ is needed, so ${out}$ is rejected."),
             ("Үржвэр тэг болох бүх тохиолдлыг бичээд язгуур утгатай эсэхийг шалгаарай.", "List every way the product can be zero, then check that the root exists."), [f"Eq(({v})**2+({-(u+v)})*({v})+({u*v}), 0)", f"{v} >= {k}", f"{out} < {k}", f"Eq(({u})**2+({-(u+v)})*({u})+({u*v}), 0)"])


@E_.kind("find-the-mistake", 2, [(3, 1, ("Анар", "Anar")), (-2, 3, ("Сараа", "Saraa")), (5, 2, ("Ганаа", "Ganaa"))])
def _(a, k, nm):
    L = lin(1, -a)
    r = cr(k, 7).replace("7", L)
    f = a + k * k
    return P(f"{nm[0]} ${L} = {r}$ тэгшитгэлийн хоёр талыг $\\sqrt{{{L}}}$-д хуваагаад зөвхөн $x = {f}$ гэсэн шийд олжээ. Алдсан шийдийг нь олоорой.", f"{nm[1]} divided both sides of ${L} = {r}$ by $\\sqrt{{{L}}}$ and found only $x = {f}$. Find the solution that was lost.",
             xs(a), [(xs(f), "ra-halfway", ("Энэ нь олсон шийд. Хуваагч тэг болох тохиолдлыг үзээрэй.", "That is the solution already found. Look at the case where the divisor is zero.")), (xs(-a), "ra-sign"), (xs(0), "ra-linear", (f"$x$ биш, ${L}$ илэрхийлэл тэг болно.", f"It is ${L}$ that becomes zero, not $x$."))],
             (f"$\\sqrt{{{L}}}$ нь $0$ байж болох тул түүнд шууд хувааж болохгүй. $\\sqrt{{{L}}}\\left(\\sqrt{{{L}}} - {k}\\right) = 0$, эндээс $x = {a}$ эсвэл $x = {f}$.", f"$\\sqrt{{{L}}}$ may be $0$, so dividing by it is not safe. $\\sqrt{{{L}}}\\left(\\sqrt{{{L}}} - {k}\\right) = 0$ gives $x = {a}$ or $x = {f}$."),
             ("Хуваагч тэг байж болох уу?", "Can the divisor be zero?"), [f"Eq(({a})-({a}), {k}*sqrt(({a})-({a})))", f"Eq({f}-({a}), {k}*sqrt({f}-({a})))"])


@E_.kind("compare", 3, [(0, -5, 6), (0, 6, 4), (1, -4, 6)])
def _(a, b, c):
    s, p = a + b, a * b - c * c
    d = isqrt(s * s - 4 * p)
    lo, hi = (-s - d) // 2, (-s + d) // 2
    A_, B_ = lin(1, a), lin(1, b)
    one = f"{A_}({B_})" if a == 0 else f"({A_})({B_})"
    edge = max(-a, -b)
    return P(f"Нэг тоо $\\sqrt{{{one}}} = {c}$ тэгшитгэлийн шийд боловч $\\sqrt{{{A_}}} \\cdot \\sqrt{{{B_}}} = {c}$ тэгшитгэлийн шийд биш. Тэр тоог олоорой.", f"One number is a solution of $\\sqrt{{{one}}} = {c}$ but not of $\\sqrt{{{A_}}} \\cdot \\sqrt{{{B_}}} = {c}$. Find that number.",
             n(lo), [(n(hi), "ra-halfway", ("Энэ тоо хоёр тэгшитгэлийг хоёуланг нь хангана.", "This number satisfies both equations.")), (n(-lo), "ra-sign"), (n(edge), "ra-halfway", ("Энэ тоон дээр язгууруудын нэг нь тэг болж, үржвэр $0$ гарна.", "For this number one of the roots is zero, so the product is $0$."))],
             (f"Хоёуланг нь квадрат зэрэгт дэвшүүлэхэд ${quad(s, p)} = 0$: $x = {lo}$, $x = {hi}$. $x = {lo}$ үед язгуур доорх хоёр үржигдэхүүн хоёулаа сөрөг: үржвэр нь эерэг, харин язгуур тус бүр нь утгагүй.", f"Squaring either one gives ${quad(s, p)} = 0$: $x = {lo}$ or $x = {hi}$. At $x = {lo}$ both factors are negative: their product is positive, but neither separate root exists."),
             ("Хоёр сөрөг тооны үржвэр эерэг. Энэ нь хаана нөлөөлөх вэ?", "The product of two negative numbers is positive. Where does that matter?"), [f"Eq(sqrt((({lo})+({a}))*(({lo})+({b}))), {c})", f"({lo})+({a}) < 0", f"({lo})+({b}) < 0", f"Eq(sqrt({hi}+({a}))*sqrt({hi}+({b})), {c})"])


@E_.kind("figure", 3, [(1, 1, 3), (4, 2, 5), (2, 0, 2)])
def _(a, c, r):
    f, g = R(lin(1, a)), lin(1, -c)
    wx, wy = (-5, 7), (-4, 5)
    I = lambda u, v: f"${u} \\le x \\le {v}$"
    return P(f"Зурагт $y = {f}$ ба $y = {g}$ функцүүдийн графикийг өгчээ. Зургийг ашиглаж, ${f} \\ge {g}$ байх бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graphs of $y = {f}$ and $y = {g}$. Use it to write all $x$ with ${f} \\ge {g}$ as a double inequality.",
             I(-a, r), [(f"$x \\le {r}$", "ra-domain", (f"$x < {-a}$ үед язгуур утгагүй. График тэнд байхгүй.", f"For $x < {-a}$ the root does not exist, and there is no graph there.")), (I(c, r), "ra-missed", ("Шулуун $x$ тэнхлэгээс доор байх хэсэгт ч язгуурын график дээр нь байна.", "Where the line is below the $x$-axis the graph of the root is above it as well.")), (f"$x \\ge {r}$", "ra-flip", ("Тэнд шулуун нь язгуурын графикаас дээр байна.", "There the line is above the graph of the root."))],
             (f"Язгуурын график $x = {-a}$ цэгээс эхэлж, $x = {r}$ цэг хүртэл шулуунаас доош ордоггүй. Иймд ${-a} \\le x \\le {r}$.", f"The graph of the root starts at $x = {-a}$ and is not below the line until $x = {r}$. So ${-a} \\le x \\le {r}$."),
             ("Язгуурын график хаанаас эхэлж, шулуунтай хаана огтлолцож байна вэ?", "Where does the graph of the root start, and where does it meet the line?"), [f"Eq(sqrt({r}+{a}), {r}-{c})", f"sqrt({-a}+{a}) >= {-a}-{c}", f"sqrt({r}+3+{a}) < {r}+3-{c}"],
             fig=plane(x=wx, y=wy, lines=[(1, -c)], paths=curve(lambda t: (t + a) ** .5 if t >= -a else None, (-a, wx[1]), wy)))


@E_.kind("reverse", 4, [(1, 6, 3), (2, 10, 4), (3, 11, 5)])
def _(u, v, c):
    a, b = u + v - 2 * c, c * c - u * v
    A_ = lambda p, q: f"$a = {p},\\ b = {q}$"
    return P(f"$\\sqrt{{ax + b}} = x - {c}$ тэгшитгэлийг квадрат зэрэгт дэвшүүлж бодоход $x = {u}$ ба $x = {v}$ гарсан бөгөөд ${u}$ нь гадны шийд болов. $a$, $b$ тоог олоорой.", f"Squaring $\\sqrt{{ax + b}} = x - {c}$ and solving gave $x = {u}$ and $x = {v}$, and ${u}$ turned out to be extraneous. Find the numbers $a$ and $b$.",
             A_(a, b), [(A_(-a, b), "ra-sign", ("$a$-гийн тэмдэг буруу. Олдсон хоёр утгыг тавьж шалгаарай.", "The sign of $a$ is wrong. Test the two values that were found.")), (A_(a, -b), "ra-sign", ("$b$-гийн тэмдэг буруу. Олдсон хоёр утгыг тавьж шалгаарай.", "The sign of $b$ is wrong. Test the two values that were found.")), (A_(u + v, -u * v), "ra-halfway", (f"$(x - {c})^2$-ын гишүүдийг тооцоогүй байна.", f"The terms of $(x - {c})^2$ were not taken into account."))],
             (f"$(x - {u})(x - {v}) = {quad(-u-v, u*v)}$. Нөгөө талаас $(x - {c})^2 - ax - b = x^2 - ({2*c} + a)x + {c*c} - b$. Иймд ${2*c} + a = {u+v}$, ${c*c} - b = {u*v}$: $a = {a}$, $b = {b}$.", f"$(x - {u})(x - {v}) = {quad(-u-v, u*v)}$. Also $(x - {c})^2 - ax - b = x^2 - ({2*c} + a)x + {c*c} - b$. So ${2*c} + a = {u+v}$ and ${c*c} - b = {u*v}$, which gives $a = {a}$, $b = {b}$."),
             (f"Квадрат зэрэгт дэвшүүлсэн тэгшитгэлийн шийд нь ${u}$ ба ${v}$. Ямар квадрат тэгшитгэл ийм шийдтэй вэ?", f"The squared equation has the solutions ${u}$ and ${v}$. Which quadratic equation has these solutions?"),
             [f"Eq(sqrt({a}*{v}+({b})), {v}-{c})", f"Eq(sqrt({a}*{u}+({b})), {c}-{u})", f"{u} < {c}"])


# ---------------------------------------------------------------- F
F2 = Part("F", 3, ("Хоёр язгуур, куб язгуур, орлуулга", "Two radicals, cube roots and substitution"),
          ("Давтагдсан хэсгийг $t$-ээр орлуулна. Куб язгуурт гадны шийд гарахгүй, тэгш зэрэг арилгахад $\\pm$ гарна.", "Replace a repeated part by $t$. Cube roots bring no extraneous solutions, and undoing an even power brings $\\pm$."),
          ("Хоёр язгууртай, рационал илтгэгчтэй тэгшитгэлийг бүтцээр нь бодох.", "Solve equations with two radicals or rational exponents by their structure."),
          ("$\\sqrt{A} + \\sqrt{B}$ ба $\\sqrt{A} - \\sqrt{B}$ хоёрын үржвэр $A - B$.", "The product of $\\sqrt{A} + \\sqrt{B}$ and $\\sqrt{A} - \\sqrt{B}$ is $A - B$."))


@F2.kind("direct", 2, [(21, -1, 3, 4), (7, 1, 7, 9), (15, -1, 3, 1)])
def _(a, s, d, x):
    o = "-" if s < 0 else "+"
    y = isqrt(x)
    return P(f"Бодоорой: $\\sqrt{{x + {a}}} {o} \\sqrt{{x}} = {d}$", f"Solve $\\sqrt{{x + {a}}} {o} \\sqrt{{x}} = {d}$.",
             xs(x), [(xs(x + a), "ra-halfway", (f"Энэ нь $x + {a}$ илэрхийллийн утга.", f"That is the value of $x + {a}$.")), (xs(y), "ra-not-squared", ("Энэ нь $\\sqrt{x}$-ийн утга.", "That is the value of $\\sqrt{x}$.")), (xs(isqrt(x + a)), "ra-halfway", (f"Энэ нь $\\sqrt{{x + {a}}}$ язгуурын утга.", f"That is the value of $\\sqrt{{x + {a}}}$.")), (("шийдгүй", "no solution"), "ra-claim", ("Язгуурыг тусгаарлаж дахин бодоорой. Шийд бий.", "Isolate a root and work again. There is a solution."))],
             (f"$\\sqrt{{x + {a}}} = {d} {'+' if s < 0 else '-'} \\sqrt{{x}}$, $x + {a} = {d*d} {'+' if s < 0 else '-'} {2*d}\\sqrt{{x}} + x$, эндээс $\\sqrt{{x}} = {y}$, $x = {x}$. Шалгахад ${isqrt(x+a)} {o} {y} = {d}$.", f"$\\sqrt{{x + {a}}} = {d} {'+' if s < 0 else '-'} \\sqrt{{x}}$, $x + {a} = {d*d} {'+' if s < 0 else '-'} {2*d}\\sqrt{{x}} + x$, so $\\sqrt{{x}} = {y}$ and $x = {x}$. Check: ${isqrt(x+a)} {o} {y} = {d}$."),
             ("Нэг язгуурыг тусгаарлаад квадрат зэрэгт дэвшүүлэхэд $x$ хураагдана.", "Isolate one root and square. The $x$ terms cancel."), [f"Eq(sqrt({x}+{a})+({s})*sqrt({x}), {d})"])


@F2.kind("compare", 3, [(12, 2, 2, Q(1, 4)), (15, 3, 2, Q(1)), (13, -8, 3, Q(12))])
def _(p, q, d, x):
    v = (p - q) // d
    a, b = R(lin(1, p)), R(lin(1, q))
    return P(f"${a} - {b} = {d}$. $x$-ийг олохгүйгээр ${a} + {b}$ нийлбэрийн утгыг олоорой.", f"Given ${a} - {b} = {d}$, find the value of the sum ${a} + {b}$ without finding $x$.",
             n(v), [(n(p - q), "ra-halfway", ("Энэ нь нийлбэр ба ялгаврын үржвэр. Ялгаварт хуваагаарай.", "That is the product of the sum and the difference. Divide it by the difference.")), (n(p - q - d), "ra-linear", ("Үржвэрээс олохдоо хасах биш, хуваана.", "To undo a product, divide rather than subtract.")), (n((p - q) * d), "ra-linear", ("Ялгавраар үржүүлэх биш, хуваана.", "Divide by the difference instead of multiplying by it."))],
             (f"$({a} - {b})({a} + {b}) = ({lin(1, p)}) - ({lin(1, q)}) = {p-q}$. Иймд нийлбэр нь ${p-q} : {d} = {v}$.", f"$({a} - {b})({a} + {b}) = ({lin(1, p)}) - ({lin(1, q)}) = {p-q}$. So the sum is ${p-q} : {d} = {v}$."),
             ("Нийлбэр ба ялгаврыг үржүүлбэл юу гарах вэ?", "What do you get if you multiply the sum by the difference?"), [f"Eq(sqrt({S(x)}+({p}))-sqrt({S(x)}+({q})), {d})", f"Eq(sqrt({S(x)}+({p}))+sqrt({S(x)}+({q})), {v})"])


@F2.kind("direct", 2, [(1, 2, 3, 4), (-2, 2, 3, 9), (5, 4, 3, 16)])
def _(a, p, q, v):
    r = round(v ** (1 / p))
    k = r ** q
    b = lin(1, -a)
    T = lambda u: xs(a - u, a + u)
    return P(f"$({b})^{{{p}/{q}}} = {v}$ тэгшитгэлийн бүх бодит шийдийг олоорой. Энд $a^{{{p}/{q}}} = \\left(\\sqrt[3]{{a}}\\right)^{p}$.", f"Find all real solutions of $({b})^{{{p}/{q}}} = {v}$. Here $a^{{{p}/{q}}} = \\left(\\sqrt[3]{{a}}\\right)^{p}$.",
             T(k), [(xs(a + k), "ra-missed", (f"Илтгэгчийн хүртвэр ${p}$ тэгш тул хаалт доторх илэрхийлэл сөрөг ч байж болно.", f"The top of the exponent, ${p}$, is even, so the bracket may be negative as well.")), (xs(-k, k), "ra-halfway", (f"Энэ нь ${b}$ илэрхийллийн утгууд. Одоо $x$-ийг олоорой.", f"Those are the values of ${b}$. Now find $x$.")), (T(r), "ra-halfway", (f"Энэ нь $\\sqrt[3]{{{b}}} = \\pm {r}$ гэсэн алхам. Куб зэрэгт дэвшүүлээгүй байна.", f"This stops at $\\sqrt[3]{{{b}}} = \\pm {r}$. The cube has not been taken."))],
             (f"$\\left(\\sqrt[3]{{{b}}}\\right)^{p} = {v}$ тул $\\sqrt[3]{{{b}}} = \\pm {r}$, ${b} = \\pm {k}$. Эндээс $x = {a-k}$ эсвэл $x = {a+k}$.", f"$\\left(\\sqrt[3]{{{b}}}\\right)^{p} = {v}$, so $\\sqrt[3]{{{b}}} = \\pm {r}$ and ${b} = \\pm {k}$. This gives $x = {a-k}$ or $x = {a+k}$."),
             ("Илтгэгчийн хүртвэр тэгш. Энэ нь хэдэн тохиолдол өгөх вэ?", "The top of the exponent is even. How many cases does that give?"), [f"Eq({rc(f'({a-k})-({a})')}**{p}, {v})", f"Eq({rc(f'({a+k})-({a})')}**{p}, {v})"])


@F2.kind("recall", 3, [(-2, 3), (-2, 1), (-3, 2)])
def _(u, v):
    b, c = -(u + v), u * v
    eq = f"x^{{2/3}} {'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}x^{{1/3}} {sg(c)} = 0"
    return P(f"${eq}$ тэгшитгэлийн бүх бодит шийдийг олоорой. Энд $x^{{1/3}} = \\sqrt[3]{{x}}$.", f"Find all real solutions of ${eq}$. Here $x^{{1/3}} = \\sqrt[3]{{x}}$.",
             xs(u ** 3, v ** 3), [(xs(v ** 3), "ra-missed", ("Сөрөг утгыг хасах шаардлагагүй. Куб язгуур сөрөг байж болно.", "The negative value need not be rejected. A cube root may be negative.")), (xs(u, v), "ra-halfway", ("Энэ нь $t = x^{1/3}$-ийн утгууд. Буцааж $x$-д шилжээрэй.", "Those are the values of $t = x^{1/3}$. Go back to $x$.")), (xs(*sorted((u * u, v * v))), "ra-linear", ("Квадрат биш, куб зэрэгт дэвшүүлнэ.", "Cube the values instead of squaring them."))],
             (f"$t = x^{{1/3}}$ гэвэл ${quad(b, c).replace('x', 't')} = 0$, $t = {u}$ эсвэл $t = {v}$. $x = t^3$ тул $x = {u**3}$ эсвэл $x = {v**3}$.", f"With $t = x^{{1/3}}$ we get ${quad(b, c).replace('x', 't')} = 0$, so $t = {u}$ or $t = {v}$. Since $x = t^3$, $x = {u**3}$ or $x = {v**3}$."),
             ("$x^{2/3} = \\left(x^{1/3}\\right)^2$. Орлуулга хийгээрэй.", "$x^{2/3} = \\left(x^{1/3}\\right)^2$. Make a substitution."), [f"Eq(({t})**2+({b})*({t})+({c}), 0)" for t in (u, v)] + [f"Eq({rc(str(u**3))}, {u})", f"Eq({rc(str(v**3))}, {v})"])


@F2.kind("figure", 3, [(0, 4), (-1, 1), (2, 4)])
def _(h, k):
    r = {4: 8, 1: 1}[k]
    s = [h - r, h, h + r]
    b = lin(1, -h)
    rhs = b if k == 1 else F(b, k)
    wx = (h - 10, h + 10) if k == 4 else (-6, 5)
    wy = (-4, 4)
    return P(f"Зурагт $y = \\sqrt[3]{{{b}}}$ ба $y = {rhs}$ функцүүдийн графикийг өгчээ. $\\sqrt[3]{{{b}}} = {rhs}$ тэгшитгэлийн бүх шийдийг олоорой.", f"The figure shows the graphs of $y = \\sqrt[3]{{{b}}}$ and $y = {rhs}$. Find all solutions of $\\sqrt[3]{{{b}}} = {rhs}$.",
             xs(*s), [(xs(s[2]), "ra-missed", ("График гурван цэгт огтлолцож байна.", "The graphs meet at three points.")), (xs(s[0], s[2]), "ra-missed", ("Хоёр талыг тэг байж болох илэрхийлэлд хуваахад дундах шийд алдагдана.", "Dividing by an expression that may be zero loses the solution in the middle.")), (xs(s[1], s[2]), "ra-missed", ("Куб язгуур сөрөг утга авдаг тул зүүн талын огтлолцол ч шийд.", "A cube root can be negative, so the crossing on the left is a solution too."))],
             (f"Огтлолцлын цэгүүдийн $x$ нь ${s[0]}$, ${s[1]}$, ${s[2]}$. $t = \\sqrt[3]{{{b}}}$ гэвэл $t = {'t^3' if k == 1 else F('t^3', 4)}$, өөрөөр хэлбэл $t = 0$ эсвэл $t = \\pm {1 if k == 1 else 2}$, энэ нь зурагтай таарна.", f"The $x$-coordinates of the common points are ${s[0]}$, ${s[1]}$ and ${s[2]}$. With $t = \\sqrt[3]{{{b}}}$ the equation is $t = {'t^3' if k == 1 else F('t^3', 4)}$, so $t = 0$ or $t = \\pm {1 if k == 1 else 2}$, which agrees with the figure."),
             ("Хоёр график хэдэн цэгт огтлолцож байгааг хараарай.", "Look at how many points the two graphs share."), [f"Eq({rc(f'({t})-({h})')}, Rational({t}-({h}), {k}))" for t in s],
             fig=plane(x=wx, y=wy, **({"xStep": 2, "yStep": 2} if k == 4 else {}), lines=[(Q(1, k), Q(-h, k))], paths=curve(lambda t: cb(t - h), wx, wy, 160)))


@F2.kind("multi-step", 4, [(-3, 5, 3), (1, 4, 4), (-7, 19, 3)])
def _(b, c, t):
    c2 = c - t * t
    N = t * t - c + t
    d = isqrt(b * b - 4 * c2)
    lo, hi = (-b - d) // 2, (-b + d) // 2
    q, qq = quad(b, 0), quad(b, c)
    neg = -t - 1
    return P(f"${q} + \\sqrt{{{qq}}} = {N}$ тэгшитгэлийн бүх бодит шийдийг олоорой.", f"Find all real solutions of ${q} + \\sqrt{{{qq}}} = {N}$.",
             xs(lo, hi), [(xs(t), "ra-halfway", ("Энэ нь орлуулгын $t$-ийн утга. Буцааж $x$-д шилжээрэй.", "That is the value of the substitution $t$. Go back to $x$.")), (xs(-hi, -lo), "ra-sign", ("Квадрат тэгшитгэлийн шийдүүдийн тэмдэг эсрэг байна.", "The solutions of the quadratic equation have the wrong signs.")), (xs(hi), "ra-missed")],
             (f"$t = \\sqrt{{{qq}}} \\ge 0$ гэвэл ${q} = t^2 - {c}$, тэгшитгэл $t^2 + t - {N + c} = 0$ болно. $t = {t}$, харин $t = {neg}$ тохирохгүй. ${qq} = {t*t}$, эндээс $x = {lo}$ эсвэл $x = {hi}$.", f"Let $t = \\sqrt{{{qq}}} \\ge 0$. Then ${q} = t^2 - {c}$ and the equation becomes $t^2 + t - {N + c} = 0$. So $t = {t}$, while $t = {neg}$ is not possible. From ${qq} = {t*t}$ we get $x = {lo}$ or $x = {hi}$."),
             ("Язгуурыг $t$ гэж тэмдэглээд, язгуурын гадна байгаа хэсгийг $t$-ээр илэрхийлээрэй.", "Call the root $t$ and write the part outside the root in terms of $t$."), [f"Eq(({x})**2+({b})*({x})+sqrt(({x})**2+({b})*({x})+{c}), {N})" for x in (lo, hi)] + [f"Eq(({neg})**2+({neg})-({N + c}), 0)"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Урвуу функц", "Inverse functions"),
         ("$x$ ба $y$-ийг сольж бодно. Тодорхойлогдох муж ба утгын муж байраа солино.", "Swap $x$ and $y$ and solve. The domain and the range change places."),
         ("Язгуурт ба хязгаарласан квадрат функцийн урвууг мужтай нь олох.", "Find inverses of root functions and restricted quadratics, with their domains."),
         ("$f(a) = b$ бол $f^{-1}(b) = a$.", "If $f(a) = b$, then $f^{-1}(b) = a$."))


@G.kind("figure", 1, [([3, 7, None, -2, 5], 1, 9), ([-1, 4, None, 0, 9], -4, 7), ([2, -5, None, 8, 6], 0, 10)])
def _(v, lo, hi):
    tot = hi - lo + 1
    ex = sorted(t for t in v if t is not None and lo <= t <= hi)
    c = tot - len(ex)
    T = table(["$x$", *[m(i) for i in range(1, 6)]], [["$f(x)$", *["$a$" if t is None else m(t) for t in v]]])
    out = [t for t in v if t is not None and t not in ex]
    return P(f"$f$ функцийг хүснэгтээр өгчээ. $a$ нь {W(lo, 'abl') if lo > 0 else f'${lo}$ ба'} ${hi}$ {'хүртэлх' if lo > 0 else 'хоёрын хоорондох, эдгээрийг оролцуулсан'} бүхэл тоо. $f$ урвуутай байх $a$-гийн хэдэн утга байгаа вэ?{T}", f"The function $f$ is given by the table. The number $a$ is an integer from ${lo}$ to ${hi}$ inclusive. For how many values of $a$ does $f$ have an inverse?{T}",
             n(c), [(n(tot), "ra-claim", ("Урвуутай байхын тулд нэг ч гаралт давтагдах ёсгүй.", "For an inverse no output may be repeated.")), (n(tot - 4), "ra-count", (f"Хүснэгтийн {f'${out[0]}$'} тоо $a$-гийн боломжит утгад ороогүй тул түүнийг хасахгүй.", f"The ${out[0]}$ in the table is not a possible value of $a$, so it is not taken away.")), (n(len(ex)), "ra-halfway", ("Энэ нь болохгүй утгуудын тоо.", "That is the number of values that do not work."))],
             (f"Нийт ${tot}$ бүхэл тоо байна. $a$ нь ${ex[0]}$, ${ex[1]}$, ${ex[2]}$ байвал гаралт давтагдана. ${tot} - {len(ex)} = {c}$.", f"There are ${tot}$ integers. If $a$ is ${ex[0]}$, ${ex[1]}$ or ${ex[2]}$, an output is repeated. ${tot} - {len(ex)} = {c}$."),
             ("$a$ хүснэгтийн өөр гаралттай тэнцвэл юу болох вэ?", "What happens if $a$ equals another output in the table?"), [f"Eq(({hi})-({lo})+1-{len(ex)}, {c})", f"Eq(len(FiniteSet({','.join(map(str, ex))})), {len(ex)})"])


@G.kind("direct", 2, [(2, 1, 3), (3, -2, -1), (5, 4, 2)])
def _(a, h, k):
    I = lambda t: f"$f^{{-1}}(x) = {t}$"
    f = cr(a, 7, 3).replace("7", lin(1, -h)) + f" {sg(k)}"
    fr = lambda c, z: f"\\left({F(lin(1, -c), a)}\\right)^3 {sg(z)}"
    return P(f"$f(x) = {f}$ бол $f^{{-1}}(x)$-ийг олоорой.", f"$f(x) = {f}$. Find $f^{{-1}}(x)$.",
             I(fr(k, h)), [(I(fr(h, k)), "ra-sign", (f"${rat(h)}$ ба ${rat(k)}$ тооны үүрэг солигджээ. Хамгийн сүүлд хийсэн үйлдлийг эхэлж буцаана.", f"The roles of ${rat(h)}$ and ${rat(k)}$ are swapped. Undo the last operation first.")), (I(f"{F(f'({lin(1, -k)})^3', a)} {sg(h)}"), "ra-coef", (f"${a}$ тоо ч куб зэрэгт дэвшинэ. Эхлээд {W(a, 'dat')} хувааж, дараа нь куб зэрэгт дэвшүүлнэ.", f"The ${a}$ is cubed as well. Divide by ${a}$ first and cube afterwards.")), (I(fr(-k, -h)), "ra-sign", ("Гишүүнийг нөгөө талд гаргахад тэмдэг нь өөрчлөгдөнө.", "A term changes its sign when it goes to the other side."))],
             (f"$x = {f.replace('x', 'y')}$, ${F(lin(1, -k), a)} = \\sqrt[3]{{{lin(1, -h, 'y')}}}$, $y = {fr(k, h)}$.",) * 2,
             ("$x$ ба $y$-ийг сольж, куб язгуурыг тусгаарлаарай.", "Swap $x$ and $y$ and isolate the cube root."), [f"Eq(expand({a}*((x-({k}))/{a}) + ({k})), x)", f"Eq({a}*{rc(f'(((({k}+2*{a})-({k}))/{a})**3+({h}))-({h})')}+({k}), {k}+2*{a})"])


@G.kind("reverse", 3, [("\\sqrt{x + 2}", -1, 7, 1, 3, "sqrt(x+2)"), ("5 - \\sqrt{x}", 1, 16, 1, 4, "5-sqrt(x)"), ("2\\sqrt{x - 1} + 3", 2, 10, 5, 9, "2*sqrt(x-1)+3")])
def _(t, a, b, lo, hi, s):
    I = lambda u, v: f"${u} \\le x \\le {v}$"
    dn = t.startswith("5")
    return P(f"$f(x) = {t}$ функцийг зөвхөн ${a} \\le x \\le {b}$ дээр авч үзнэ. $f^{{-1}}(x)$-ийн тодорхойлогдох мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"The function $f(x) = {t}$ is used only for ${a} \\le x \\le {b}$. Write the domain of $f^{{-1}}(x)$ as a double inequality.",
             I(lo, hi), [(I(a, b), "ra-ends"), (f"$x \\ge {lo}$", "ra-missed", ("$f$-ийн утга дээрээсээ ч хязгаартай.", "The values of $f$ are bounded from above as well.")), (f"${lo} < x < {hi}$", "ra-strict", ("Захын хоёр утга $x$-ийн захын утгууд дээр гарна, тиймээс орно.", "Both end values are reached at the ends of the interval, so they are included."))],
             (f"$f({a}) = {hi if dn else lo}$, $f({b}) = {lo if dn else hi}$. Энэ завсарт $f$ зөвхөн {'буурна' if dn else 'өснө'}, тиймээс утгын муж нь ${lo} \\le y \\le {hi}$. Энэ нь $f^{{-1}}$-ийн тодорхойлогдох муж.", f"$f({a}) = {hi if dn else lo}$ and $f({b}) = {lo if dn else hi}$. Here $f$ only {'falls' if dn else 'rises'}, so its range is ${lo} \\le y \\le {hi}$, and that is the domain of $f^{{-1}}$."),
             ("$f^{-1}$-ийн тодорхойлогдох муж нь $f$-ийн утгын муж.", "The domain of $f^{-1}$ is the range of $f$."), [f"Eq(({s}).subs(x, {a}), {hi if dn else lo})", f"Eq(({s}).subs(x, {b}), {lo if dn else hi})"])


@G.kind("figure", 3, [([(-5, -4), (-2, 1), (1, 3), (5, 5)], 3), ([(-5, 5), (-1, 2), (2, 0), (5, -4)], 0), ([(-5, -4), (-1, -2), (4, 2), (5, 4)], 2)])
def _(p, v):
    inv = {y: x for x, y in p}

    def f(x):
        for (a, b), (c, d) in zip(p, p[1:]):
            if a <= x <= c:
                return b + Q((d - b) * (x - a), c - a)
    u = inv[v]
    r = inv[u]
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. $f^{{-1}}\\left(f^{{-1}}({v})\\right)$ утгыг олоорой.", f"The figure shows the graph of $y = f(x)$. Find $f^{{-1}}\\left(f^{{-1}}({v})\\right)$.",
             n(r), [(n(u), "ra-halfway", (f"Энэ нь $f^{{-1}}({v})$. Урвуу функцийг дахин нэг удаа хэрэглэнэ.", f"That is $f^{{-1}}({v})$. Use the inverse once more.")), (n(v), "ra-linear", ("Хоёр урвуу функц бие биеэ хураахгүй. $f$ ба $f^{-1}$ хоёр л хураагдана.", "Two inverses do not cancel each other. Only $f$ and $f^{-1}$ do.")), (n(f(v)), "ra-forward", (f"Энэ нь $f({v})$. Өгсөн тоог $y$ тэнхлэг дээр хайна.", f"That is $f({v})$. Look for the given number on the $y$-axis."))],
             (f"$f({u}) = {v}$ тул $f^{{-1}}({v}) = {u}$. $f({r}) = {u}$ тул $f^{{-1}}({u}) = {r}$.", f"$f({u}) = {v}$, so $f^{{-1}}({v}) = {u}$. $f({r}) = {u}$, so $f^{{-1}}({u}) = {r}$."),
             ("Дотор талын утгаас эхлээрэй: ямар $x$-д $f(x)$ өгсөн тоотой тэнцэх вэ?", "Start with the inner value: for which $x$ does $f(x)$ equal the given number?"), [f"Eq({S(f(u))}, {v})", f"Eq({S(f(r))}, {u})"], fig=plane(paths=[[(float(x), float(y)) for x, y in p]]))


@G.kind("multi-step", 3, [(3, -4, -1), (-2, 1, 1), (1, -9, -1)])
def _(h, k, s):
    q = quad(-2 * h, h * h + k)
    I = lambda sgn, a, b: f"$f^{{-1}}(x) = {a} {sgn} \\sqrt{{{lin(1, b)}}}$"
    o, w = ("-", "+") if s < 0 else ("+", "-")
    side = "\\le" if s < 0 else "\\ge"
    return P(f"$x {side} {h}$ дээр $f(x) = {q}$ бол $f^{{-1}}(x)$-ийг олоорой.", f"The function $f(x) = {q}$ is used only for $x {side} {h}$. Find $f^{{-1}}(x)$.",
             I(o, h, -k), [(I(w, h, -k), "ra-domain", (f"Урвуугийн утга $x {side} {h}$ мужид байх ёстой. Язгуурын тэмдгийг шалгаарай.", f"The values of the inverse must satisfy $x {side} {h}$. Check the sign of the root.")), (I("\\pm", h, -k), "ra-domain", ("Функц нэг оролтод нэг л утга өгнө. Язгуурын тэмдгийг өгсөн муж тогтооно.", "A function gives one value for each input. The restriction fixes the sign.")), (I(o, -h, -k), "ra-sign", (f"$(x {sg(-h)})^2$ хаалт $x = {h}$ үед тэг болно.", f"The bracket $(x {sg(-h)})^2$ is zero at $x = {h}$."))],
             (f"$f(x) = (x {sg(-h)})^2 {sg(k)}$. $x$ ба $y$-ийг солиход $(y {sg(-h)})^2 = {lin(1, -k)}$. $y {side} {h}$ тул $y = {h} {o} \\sqrt{{{lin(1, -k)}}}$.", f"$f(x) = (x {sg(-h)})^2 {sg(k)}$. Swapping gives $(y {sg(-h)})^2 = {lin(1, -k)}$. Since $y {side} {h}$, $y = {h} {o} \\sqrt{{{lin(1, -k)}}}$."),
             ("Бүтэн квадрат ялгаад, язгуурын тэмдгийг өгсөн мужаар тогтоогоорой.", "Complete the square and let the given domain decide the sign of the root."), [f"Eq(expand(({h}+({s})*sqrt(x-({k})))**2+({-2*h})*({h}+({s})*sqrt(x-({k})))+({h*h+k})), x)", f"{h}+({s})*sqrt(4) {'<' if s < 0 else '>'} {h}"])


@G.kind("reverse", 3, [("x + \\sqrt{x}", "x+sqrt(x)", 3, 0, 9), ("x^3 + x", "x**3+x", 4, 2, 3), ("x\\sqrt{x} + 5", "x*sqrt(x)+5", 4, 1, 4)])
def _(t, s, a, b, c):
    import sympy as sp
    fc = int(sp.sympify(s).subs("x", c))
    x = Q(fc - b, a)
    assert x.q == 1
    return P(f"$f(x) = {t}$ функц $x \\ge 0$ дээр өсдөг. $f^{{-1}}({lin(a, b)}) = {c}$ тэгшитгэлийг бодоорой.", f"The function $f(x) = {t}$ is increasing for $x \\ge 0$. Solve the equation $f^{{-1}}({lin(a, b)}) = {c}$.",
             xs(x), [(xs(fc), "ra-halfway", (f"Энэ нь $f({c})$, өөрөөр хэлбэл ${lin(a, b)}$ илэрхийллийн утга.", f"That is $f({c})$, the value of ${lin(a, b)}$.")), (xs(Q(c - b, a)), "ra-forward", (f"${lin(a, b)} = {c}$ гэж бичжээ. $f^{{-1}}$ тэмдгийг орхиж болохгүй.", f"This solves ${lin(a, b)} = {c}$. The $f^{{-1}}$ cannot be dropped.")), (xs(c), "ra-halfway", (f"${c}$ нь $f^{{-1}}$-ийн утга, $x$ биш.", f"${c}$ is the value of $f^{{-1}}$, not $x$."))],
             (f"$f^{{-1}}({lin(a, b)}) = {c}$ бол ${lin(a, b)} = f({c}) = {fc}$. Эндээс $x = {rat(x)}$.", f"$f^{{-1}}({lin(a, b)}) = {c}$ means ${lin(a, b)} = f({c}) = {fc}$. So $x = {rat(x)}$."),
             ("Урвуугийн томьёо хэрэггүй. Хоёр талд $f$-ийг хэрэглээрэй.", "No formula for the inverse is needed. Apply $f$ to both sides."), [f"Eq(({s}).subs(x, {c}), {a}*{rat(x)}+({b}))"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Загвар ба зурагтай бодлого", "Models and drawings"),
         ("Язгуур эсвэл рационал илтгэгчтэй харьцааг бичээд бодож, хариуг нөхцөлтэй тулгана.", "Write a relation with a root or a rational exponent, solve it and check it against the situation."),
         ("Язгуурт томьёо, геометрийн зураг, өсөлтийн бодлогыг загварчилж бодох.", "Model formulas, drawings and growth with roots and rational exponents."),
         ("Язгуурт тэнцүү хэмжигдэхүүнийг $k$ дахин өөрчлөхөд язгуур доорх нь $k^2$ дахин өөрчлөгдөнө.", "If a square root changes $k$ times, the number under it changes $k^2$ times."))


@H.kind("modelling", 2, [(4000, 2), (3600, 3), (5000, 5)])
def _(d, k):
    v = d // (k * k)
    U = lambda t: (f"${big(t)}$ м", f"${big(t)}$ m")
    return P(f"Цунамигийн давалгаа $d$ метр гүнтэй далайд секундэд ойролцоогоор $v = \\sqrt{{10d}}$ метр хурдтай явна. Давалгаа ${d}$ м гүнтэй газраас эрэг рүү ойртож байв. Ямар гүнд хурд нь ${k}$ дахин багасах вэ?", f"Where the ocean is $d$ metres deep, a tsunami travels at about $v = \\sqrt{{10d}}$ metres per second. A wave comes from water ${d}$ m deep towards the shore. At what depth is its speed ${k}$ times smaller?",
             U(v), [(U(Q(d, k)), "ra-linear", ("Хурд нь гүнтэй пропорциональ биш, гүний квадрат язгууртай пропорциональ.", "The speed is proportional to the square root of the depth, not to the depth itself.")), (U(d * k * k), "ra-flip", ("Гүн багасахад хурд багасна. Үржүүлэх биш, хуваана.", "The speed drops as the water gets shallower. Divide instead of multiplying.")), (U(d - v), "ra-halfway", ("Энэ нь гүний бууралт. Шинэ гүнийг асуусан.", "That is the drop in depth. The new depth is asked for."))],
             (f"$\\sqrt{{10d}}$ нь ${k}$ дахин багасахад $d$ нь ${k}^2 = {k*k}$ дахин багасна. ${big(d)} : {k*k} = {big(v)}$ м.", f"When $\\sqrt{{10d}}$ becomes ${k}$ times smaller, $d$ becomes ${k}^2 = {k*k}$ times smaller. ${big(d)} : {k*k} = {big(v)}$ m."),
             ("Язгуур $k$ дахин багасахад доторх тоо хэд дахин багасах вэ?", "If a square root becomes $k$ times smaller, how does the number under it change?"), [f"Eq(simplify(sqrt(10*{d})/sqrt(10*{v})), {k})"])


@H.kind("reverse", 2, [(180, 2, "2"), (150, Q(3, 2), "1.5"), (162, Q(3, 2), "1.5")])
def _(h, s, t):
    s = Q(s)
    w = s * s * 3600 / h
    assert Q(w).q == 1
    K = lambda v: (f"${rat(v)}$ кг", f"${rat(v)}$ kg")
    return P(f"Эмнэлэгт хүний биеийн гадаргуугийн талбайг $S = \\sqrt{{\\frac{{hw}}{{3600}}}}$ (м²) томьёогоор тооцдог. Энд $h$ нь см-ээр хэмжсэн өндөр, $w$ нь кг-аар хэмжсэн жин. ${h}$ см өндөр хүний $S = {t}$ м² бол жин нь хэдэн кг вэ?", f"Doctors estimate the surface area of the body by $S = \\sqrt{{\\frac{{hw}}{{3600}}}}$ (m²), where $h$ is the height in cm and $w$ is the weight in kg. A person ${h}$ cm tall has $S = {t}$ m². What is the weight in kg?",
             K(w), [(K(s * 3600 / h), "ra-not-squared"), (K(60 * s), "ra-halfway", ("Энэ нь $\\sqrt{hw}$-ийн тоон утга. Түүнийг квадрат зэрэгт дэвшүүлээд өндөрт хуваана.", "That is the numerical value of $\\sqrt{hw}$. Square it and divide by the height.")), (K(Q(3600, h)), "ra-halfway", (f"$S^2$-аар үржүүлээгүй байна.", "The factor $S^2$ is missing."))],
             (f"$S^2 = \\frac{{hw}}{{3600}}$, эндээс $w = \\frac{{3600S^2}}{{h}} = \\frac{{3600 \\cdot {t}^2}}{{{h}}} = {w}$ кг.", f"$S^2 = \\frac{{hw}}{{3600}}$, so $w = \\frac{{3600S^2}}{{h}} = \\frac{{3600 \\cdot {t}^2}}{{{h}}} = {w}$ kg."),
             ("Эхлээд хоёр талыг квадрат зэрэгт дэвшүүлж, $w$-г илэрхийлээрэй.", "Square both sides first and solve for $w$."), [f"Eq(sqrt(Rational({h}*{w}, 3600)), {S(s)})"])


@H.kind("figure", 3, [(6, 4), (10, 5), (7, 6)])
def _(a, d):
    s2 = d * d + 2 * a
    assert d * d > 2 * a
    k, r = sq(s2)
    dif = (d * d - 2 * a) ** .5
    x, y = (s2 ** .5 + dif) / 2, (s2 ** .5 - dif) / 2
    z = 5 / x
    L, M = 5.0, y * z
    fig = drawing({"A": (0, 0), "B": (L, 0), "C": (L, M), "D": (0, M)}, [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "C", str(d))])
    return P(f"Зураг дээрх тэгш өнцөгтийн талбай ${a}$, диагональ нь ${d}$. Периметрийг хамгийн энгийн язгуур хэлбэрээр бичээрэй.", f"The rectangle in the figure has area ${a}$ and diagonal ${d}$. Write its perimeter in simplest radical form.",
             m(cr(2 * k, r)), [(m(cr(k, r)), "ra-halfway", ("Энэ нь хоёр талын нийлбэр, өөрөөр хэлбэл хагас периметр.", "That is the sum of two sides, half of the perimeter.")), (n(2 * d), "ra-under-root", ("Талуудын нийлбэр диагональтай тэнцүү биш: $\\sqrt{x^2 + y^2} \\ne x + y$.", "The sum of the sides is not equal to the diagonal: $\\sqrt{x^2 + y^2} \\ne x + y$.")), (m(cr(2 * sq(d * d + a)[0], sq(d * d + a)[1])), "ra-middle", ("Нийлбэрийн квадратад $xy$ биш, $2xy$ гишүүн гарна.", "The square of the sum contains $2xy$, not $xy$."))],
             (f"Талуудыг $x$, $y$ гэвэл $x^2 + y^2 = {d*d}$, $xy = {a}$. $(x + y)^2 = {d*d} + 2 \\cdot {a} = {s2}$, $x + y = {cr(k, r)}$. Периметр $2(x + y) = {cr(2*k, r)}$.", f"Let the sides be $x$ and $y$. Then $x^2 + y^2 = {d*d}$ and $xy = {a}$. $(x + y)^2 = {d*d} + 2 \\cdot {a} = {s2}$, so $x + y = {cr(k, r)}$. The perimeter is $2(x + y) = {cr(2*k, r)}$."),
             ("Талуудыг тус тусад нь олох хэрэггүй. $(x + y)^2$-ыг задалж бичээрэй.", "You do not need each side. Write out $(x + y)^2$."), [f"Eq(4*({d}**2+2*{a}), ({2*k}*sqrt({r}))**2)", f"{d}**2 > 2*{a}"], fig=fig)


@H.kind("modelling", 3, [(8000000, 9261000, 3, 5), (10000000, 14641000, 4, 10), (2500000, 3600000, 2, 20)])
def _(a, b, t, p):
    r = Q(b, a)
    gf = Q(100 + p, 100)
    assert gf ** t == r
    ps = lambda v: m(dec(v) + "\\%")
    return P(f"Хадгаламжид хийсэн ${big(a)}$ төгрөг ${t}$ жилийн дараа ${big(b)}$ төгрөг болж өсжээ. Жил бүр ижил хувиар өссөн бол жилд хэдэн хувиар өссөн бэ? (${dec(gf)}^{t} = {dec(r)}$)", f"A deposit of ${big(a)}$ tugriks grew to ${big(b)}$ tugriks in ${t}$ years. It grew by the same percent every year. What was that percent? (${dec(gf)}^{t} = {dec(r)}$)",
             ps(p), [(ps((r - 1) * 100), "ra-halfway", (f"Энэ нь ${t}$ жилийн нийт өсөлт.", f"That is the total growth over ${t}$ years.")), (ps(100 + p), "ra-halfway", ("Энэ нь дараа жилийн дүн өмнөх жилийнхийн хэдэн хувь болохыг заана. Өсөлтийг асуусан.", "That is each year's amount as a percent of the year before. The growth is asked for.")), (ps(Q(p, 100)), "ra-halfway", ("Аравтын бутархайг хувь болгохдоо $100$-гаар үржүүлнэ.", "To turn a decimal into a percent, multiply by $100$."))],
             (f"Жилийн өсөлтийн үржигдэхүүн $k = \\left({F(big(b), big(a))}\\right)^{{1/{t}}} = {dec(r)}^{{1/{t}}} = {dec(gf)}$, өөрөөр хэлбэл жилд ${p}\\%$.", f"The yearly growth factor is $k = \\left({F(big(b), big(a))}\\right)^{{1/{t}}} = {dec(r)}^{{1/{t}}} = {dec(gf)}$, that is, ${p}\\%$ a year."),
             (f"Жил бүр $k$ дахин өсвөл ${t}$ жилд $k^{t}$ дахин өснө.", f"If the amount grows $k$ times each year, in ${t}$ years it grows $k^{t}$ times."), [f"Eq({a}*(1+Rational({p},100))**{t}, {b})"])


@H.kind("figure", 3, [(5, 1), (2, 7), (3, 5)])
def _(k, r):
    c2 = k * k * r
    pts, th = {"O": (0, 0)}, 0.0
    for i in range(6):
        pts[f"P{i}"] = ((i + 1) ** .5 * cos(th), (i + 1) ** .5 * sin(th))
        th += atan(1 / (i + 1) ** .5)
    objs = [seg("O", "P0", "1")] + [seg(f"P{i}", f"P{i+1}", "1") for i in range(5)] + [seg("O", f"P{i}") for i in range(1, 6)]
    v = c2 - 1
    return P(f"Эхний тэгш өнцөгт гурвалжны хоёр катет $1$. Дараагийн гурвалжин бүрийн нэг катет нь өмнөх гурвалжны гипотенуз, нөгөө катет нь $1$. Зурагт эхний $5$ гурвалжныг харуулав. Хэд дэх гурвалжны гипотенуз ${cr(k, r)}$ байх вэ?", f"Both legs of the first right triangle are $1$. In every next triangle one leg is the hypotenuse of the triangle before it and the other leg is $1$. The figure shows the first $5$ triangles. What is the number of the triangle with hypotenuse ${cr(k, r)}$?",
             n(v), [(n(c2), "ra-count", (f"Энэ нь гипотенузын квадрат. Эхний гурвалжны гипотенуз $\\sqrt{{2}}$ гэдгээс дугаарыг тооцоорой.", "That is the square of the hypotenuse. Work out the number from the fact that the first hypotenuse is $\\sqrt{2}$.")), (n(c2 + 1), "ra-count", (f"Нэгийг нэмэх биш, хасна: $1$-р гурвалжны гипотенуз $\\sqrt{{2}}$.", "Subtract one instead of adding it: triangle $1$ has hypotenuse $\\sqrt{2}$.")), (n(c2 - 2), "ra-count", ("$n$-р гурвалжны гипотенузыг $n = 1, 2, 3$ үед бичиж шалгаарай.", "Write the hypotenuses for $n = 1, 2, 3$ and check."))],
             (f"Гипотенузууд $\\sqrt{{2}}, \\sqrt{{3}}, \\sqrt{{4}}, \\ldots$ тул $n$-р нь $\\sqrt{{n + 1}}$. ${f'{k}^2' if r == 1 else f'({cr(k, r)})^2'} = {c2} = n + 1$, $n = {v}$.", f"The hypotenuses are $\\sqrt{{2}}, \\sqrt{{3}}, \\sqrt{{4}}, \\ldots$, so number $n$ is $\\sqrt{{n + 1}}$. ${f'{k}^2' if r == 1 else f'({cr(k, r)})^2'} = {c2} = n + 1$, so $n = {v}$."),
             ("Эхний гурван гипотенузыг Пифагорын теоремоор олоорой.", "Find the first three hypotenuses with the Pythagorean theorem."), [f"Eq({v}+1, ({k}*sqrt({r}))**2)"],
             fig=drawing(pts, objs, height=190))


@H.kind("figure", 4, [(3, 7, 20), (7, 11, 12), (4, 8, 24)])
def _(a, b, c):
    x = Q(c * c + b * b - a * a, 2 * c)
    assert x.q == 1 and 0 < x < c
    other = c - x
    U = lambda t: (f"${rat(t)}$ м", f"${rat(t)}$ m")
    fig = drawing({"A": (0, 0), "B": (c, 0), "C": (c, b), "D": (0, a), "P": (x, 0)}, [seg("A", "P"), seg("P", "B"), seg("A", "D", str(a)), seg("B", "C", str(b)), seg("D", "P"), seg("P", "C")], [(x, -0.09 * c, "P")])
    return P(f"Хавтгай газарт ${a}$ м ба ${b}$ м өндөр хоёр шон бие биеэсээ ${c}$ м зайтай байна. Шонгуудын суурийг холбосон хэрчим дээр $P$ цэг тэмдэглэж, хоёр шонгийн оройг $P$-тэй ижил урттай кабелиар холбов. $P$ цэг намхан шонгоос хэдэн метр зайтай вэ?", f"Two poles ${a}$ m and ${b}$ m high stand on flat ground ${c}$ m apart. A point $P$ is marked on the segment between their feet, and the tops of both poles are joined to $P$ by cables of equal length. How many metres is $P$ from the shorter pole?",
             U(x), [(U(other), "ra-halfway", ("Энэ нь өндөр шон хүртэлх зай.", "That is the distance to the taller pole.")), (U(Q(c, 2)), "ra-linear", ("Дунд цэгээс намхан шонгийн орой илүү ойр байна.", "From the midpoint the top of the shorter pole is closer.")), (U(Q(c * a, a + b)), "ra-linear", ("Зайг өндрүүдийн харьцаагаар хуваажээ. Кабелийн урт квадрат язгуураар илэрхийлэгдэнэ.", "The distance was divided in the ratio of the heights. The length of a cable is a square root."))],
             (f"Намхан шонгоос $P$ хүртэлх зай $x$ бол $\\sqrt{{x^2 + {a*a}}} = \\sqrt{{({c} - x)^2 + {b*b}}}$. Квадрат зэрэгт дэвшүүлэхэд $x^2 + {a*a} = {c*c} - {2*c}x + x^2 + {b*b}$, $x = {x}$.", f"Let $x$ be the distance from the shorter pole to $P$. Then $\\sqrt{{x^2 + {a*a}}} = \\sqrt{{({c} - x)^2 + {b*b}}}$. Squaring gives $x^2 + {a*a} = {c*c} - {2*c}x + x^2 + {b*b}$, so $x = {x}$."),
             ("Кабель бүр тэгш өнцөгт гурвалжны гипотенуз.", "Each cable is the hypotenuse of a right triangle."), [f"Eq(sqrt({x}**2+{a}**2), sqrt(({c}-{x})**2+{b}**2))"], fig=fig)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Шууд бодохоос өмнө бүтцийг нь хараарай: тэгш хэм, хосмог, бүтэн квадрат.", "Before you calculate, look for structure: symmetry, a conjugate, a perfect square."),
         ("Язгуур, урвуу функц, тооны онолыг хослуулсан шинэ бодлого бодох.", "Solve new problems that combine radicals, inverses and whole-number reasoning."),
         ("Зөв орлуулга олбол тооцоо богино болно.", "The right substitution makes the work short."))


@Z.kind("multi-step", 5, [(2, 5, 1), (9, 80, 3), (7, 50, 2)])
def _(a, b, x):
    p = {1: -1, 3: 1, 2: -1}[x]
    assert a * a - b == p ** 3
    R2 = rt(b)
    s = 3 * p
    return P(f"$x = \\sqrt[3]{{{a} + {R2}}} + \\sqrt[3]{{{a} - {R2}}}$ нь бүхэл тоо. Түүнийг олоорой.", f"The number $x = \\sqrt[3]{{{a} + {R2}}} + \\sqrt[3]{{{a} - {R2}}}$ is an integer. Find it.",
             n(x), [(n(2 * a), "ra-halfway", ("Энэ нь хоёр кубын нийлбэр. $x^3$-д дундах гишүүд бас бий.", "That is the sum of the two cubes. $x^3$ has middle terms as well.")), (n(-x), "ra-sign", (f"Эхний язгуур эерэг бөгөөд хоёр дахиас модулиараа их тул $x$ эерэг.", "The first root is positive and larger in absolute value than the second, so $x$ is positive.")), (n(0), "ra-claim", ("Хоёр язгуур эсрэг тоо биш: тэдгээрийн кубын нийлбэр тэг биш.", "The two roots are not opposite numbers: the sum of their cubes is not zero."))],
             (f"Язгууруудыг $u$, $v$ гэе. $uv = \\sqrt[3]{{{a*a} - {b}}} = {p}$, $u^3 + v^3 = {2*a}$. $x^3 = u^3 + v^3 + 3uvx$ тул $x^3 {'+' if p < 0 else '-'} 3x - {2*a} = 0$. Цорын ганц бодит шийд нь $x = {x}$.", f"Call the roots $u$ and $v$. $uv = \\sqrt[3]{{{a*a} - {b}}} = {p}$ and $u^3 + v^3 = {2*a}$. Since $x^3 = u^3 + v^3 + 3uvx$, we get $x^3 {'+' if p < 0 else '-'} 3x - {2*a} = 0$. Its only real solution is $x = {x}$."),
             ("$x = u + v$ гээд хоёр талыг куб зэрэгт дэвшүүлээрэй. $uv$ хэд вэ?", "Write $x = u + v$ and cube both sides. What is $uv$?"), [near(f"{rc(f'{a}+sqrt({b})')}+{rc(f'{a}-sqrt({b})')}" if a * a > b else f"root({a}+sqrt({b}),3)-root(sqrt({b})-{a},3)", x), f"Eq({x}**3-({s})*{x}-{2*a}, 0)"])


@Z.kind("compare", 5, [(1, Q(3, 2)), (2, 7), (3, 11)])
def _(a, x0):
    q = a * a
    k = "" if a == 1 else str(a)
    T = lambda o: f"\\sqrt{{x {o} {2*a}\\sqrt{{x - {q}}}}}"
    return P(f"${q} < x < {2*q}$ бол ${T('+')} + {T('-')}$ илэрхийллийн утгыг олоорой.", f"For ${q} < x < {2*q}$, find the value of ${T('+')} + {T('-')}$.",
             n(2 * a), [(m(f"2\\sqrt{{x - {q}}}"), "ra-claim", (f"Хоёр дахь язгуурт $\\sqrt{{x - {q}}} - {a}$ сөрөг тул модулийн тэмдгийг солино.", f"In the second root $\\sqrt{{x - {q}}} - {a}$ is negative, so its absolute value changes the sign.")), (m("2\\sqrt{x}"), "ra-under-root", ("Язгуур доорх хэсгүүдийг тусад нь хурааж болохгүй.", "Parts under different roots cannot be cancelled.")), (n(a), "ra-halfway", (f"$\\sqrt{{x - {q}}}$ хураагдахад ${a}$ хоёр удаа үлдэнэ.", f"When $\\sqrt{{x - {q}}}$ cancels, ${a}$ stays twice."))],
             (f"$t = \\sqrt{{x - {q}}}$ гэвэл $0 < t < {a}$ ба $x \\pm {2*a}t = (t \\pm {a})^2$. Нийлбэр $(t + {a}) + |t - {a}| = t + {a} + {a} - t = {2*a}$.", f"Let $t = \\sqrt{{x - {q}}}$. Then $0 < t < {a}$ and $x \\pm {2*a}t = (t \\pm {a})^2$. The sum is $(t + {a}) + |t - {a}| = t + {a} + {a} - t = {2*a}$."),
             (f"$t = \\sqrt{{x - {q}}}$ гэж тэмдэглээд язгуур бүрийн дотор бүтэн квадрат ялгаарай.", f"Let $t = \\sqrt{{x - {q}}}$ and find a perfect square under each root."), [near(f"sqrt({S(x0)}+{2*a}*sqrt({S(x0)}-{q}))+sqrt({S(x0)}-{2*a}*sqrt({S(x0)}-{q}))", 2 * a), f"{S(x0)} > {q}", f"{S(x0)} < {2*q}"])


@Z.kind("multi-step", 5, [(2, 2), (6, 3), (12, 4)])
def _(k, x):
    return P(f"$x > 0$ бол $\\sqrt{{x + {k}}} = x^2 - {k}$ тэгшитгэлийг бодоорой.", f"Solve $\\sqrt{{x + {k}}} = x^2 - {k}$ for $x > 0$.",
             xs(x), [(xs(1 - x, x), "ra-extraneous", (f"$x = {1-x}$ нь $x > 0$ нөхцөлийг хангахгүй.", f"$x = {1-x}$ does not satisfy $x > 0$.")), (xs(-x), "ra-sign", (f"$x = {-x}$ нь $x > 0$ нөхцөлийг хангахгүй.", f"$x = {-x}$ does not satisfy $x > 0$.")), (xs(x + k), "ra-halfway", (f"Энэ нь $x + {k}$ илэрхийллийн утга.", f"That is the value of $x + {k}$.")), (xs(x - 1), "ra-sign", ("Энэ утгыг анхны тэгшитгэлд тавихад хоёр тал тэнцэхгүй.", "The two sides are not equal for this value."))],
             (f"$f(x) = x^2 - {k}$ нь $x \\ge 0$ дээр $f^{{-1}}(x) = \\sqrt{{x + {k}}}$ урвуутай. Хоёр график өсдөг тул $y = x$ шулуун дээр л огтлолцоно: $x = x^2 - {k}$, $x = {x}$ ($x = {1-x}$ сөрөг).", f"On $x \\ge 0$ the function $f(x) = x^2 - {k}$ has the inverse $f^{{-1}}(x) = \\sqrt{{x + {k}}}$. Both graphs rise, so they can meet only on the line $y = x$: $x = x^2 - {k}$, $x = {x}$ (the other root, $x = {1-x}$, is negative)."),
             ("Зүүн ба баруун тал бие биенийхээ урвуу функц. Тэдний график хаана огтлолцох вэ?", "The two sides are inverse functions of each other. Where do their graphs meet?"), [f"Eq(sqrt({x}+{k}), {x}**2-{k})", f"Eq(({1-x})**2-({1-x})-{k}, 0)"])


@Z.kind("reverse", 5, [(1, 5), (-2, 3), (2, 9)])
def _(u, v):
    I = lambda a, b: f"${u} {a} k {b} {v}$"
    q = quad(-(u + v), u * v)
    return P(f"$k$-гийн ямар утгуудад $({q})\\sqrt{{x - k}} = 0$ тэгшитгэл яг хоёр өөр бодит шийдтэй вэ? Хариуг давхар тэнцэтгэл бишээр бичээрэй.", f"For which values of $k$ does the equation $({q})\\sqrt{{x - k}} = 0$ have exactly two different real solutions? Write the answer as a double inequality.",
             I("\\le", "<"), [(I("<", "<"), "ra-strict", (f"$k = {u}$ үед шийд нь ${u}$ ба ${v}$, яг хоёр.", f"At $k = {u}$ the solutions are ${u}$ and ${v}$, exactly two.")), (I("\\le", "\\le"), "ra-strict", (f"$k = {v}$ үед ганц шийд $x = {v}$ үлдэнэ.", f"At $k = {v}$ only one solution, $x = {v}$, is left.")), (f"$k < {v}$", "ra-claim", (f"$k < {u}$ үед $k$, ${u}$, ${v}$ гурвуулаа шийд болно.", f"For $k < {u}$ all three of $k$, ${u}$ and ${v}$ are solutions."))],
             (f"$x = k$ үргэлж шийд. $x = {u}$ ба $x = {v}$ нь $x \\ge k$ үед л шийд болно. $k < {u}$ бол гурав, ${u} \\le k < {v}$ бол хоёр, $k \\ge {v}$ бол нэг шийдтэй.", f"$x = k$ is always a solution, while $x = {u}$ and $x = {v}$ count only if $x \\ge k$. There are three solutions for $k < {u}$, two for ${u} \\le k < {v}$ and one for $k \\ge {v}$."),
             ("$x = k$ үргэлж шийд. Нөгөө хоёр утга хэзээ язгуурын нөхцөлийг хангах вэ?", "$x = k$ is always a solution. When do the other two values keep the root real?"), [f"Eq(({u})**2+({-(u+v)})*({u})+({u*v}), 0)", f"Eq(({v})**2+({-(u+v)})*({v})+({u*v}), 0)", f"Eq(len(FiniteSet({u}, {v})), 2)", f"Eq(len(FiniteSet({v})), 1)"])


@Z.kind("open", 5, [(5, 3), (7, 2), (6, 5)])
def _(k, r):
    N = k * k * r
    c = k - 1
    a, b = r, r * (k - 1) ** 2
    return P(f"$\\sqrt{{x}} + \\sqrt{{y}} = \\sqrt{{{N}}}$ тэгшитгэлийг хангах натурал тоон $(x,\\ y)$ эрэмбэлэгдсэн хос хэд байгаа вэ?", f"How many ordered pairs $(x,\\ y)$ of natural numbers satisfy $\\sqrt{{x}} + \\sqrt{{y}} = \\sqrt{{{N}}}$?",
             n(c), [(n(k + 1), "ra-count", ("$0$ нь натурал тоо биш.", "$0$ is not a natural number.")), (n(k), "ra-count", (f"$\\sqrt{{{N}}} = {cr(k, r)}$ доторх ${k}$ тоог хоёр натурал тооны нийлбэр болгох аргуудыг дахин тоолоорой.", f"Count again the ways to split the ${k}$ in $\\sqrt{{{N}}} = {cr(k, r)}$ into two natural numbers.")), (n(k // 2), "ra-count", ("Эрэмбэлэгдсэн хос тул $(x,\\ y)$ ба $(y,\\ x)$ хоёрыг тусад нь тоолно.", "The pairs are ordered, so $(x,\\ y)$ and $(y,\\ x)$ are counted separately."))],
             (f"$\\sqrt{{{N}}} = {cr(k, r)}$. $y = {N} + x - 2\\sqrt{{{N}x}}$ натурал байхын тулд $x = {r}a^2$, мөн адил $y = {r}b^2$ байна. $a + b = {k}$, $a, b \\ge 1$ тул ${c}$ хос. Жишээ нь $({a},\\ {b})$.", f"$\\sqrt{{{N}}} = {cr(k, r)}$. For $y = {N} + x - 2\\sqrt{{{N}x}}$ to be whole, $x = {r}a^2$, and in the same way $y = {r}b^2$. With $a + b = {k}$ and $a, b \\ge 1$ there are ${c}$ pairs, for example $({a},\\ {b})$."),
             ("Баруун талыг хялбарчлаарай. Зүүн талын язгуурууд ямар хэлбэртэй байх ёстой вэ?", "Simplify the right side. What form must the roots on the left have?"), [f"Eq(sqrt({a})+sqrt({b}), sqrt({N}))", f"Eq({k}-1, {c})"])


PARTS = [A, B, C, D, E_, F2, G, H, Z]
