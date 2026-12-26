# -*- coding: utf-8 -*-
"""Vectors and Matrices · Vector arithmetic.

Skill: add, scale and subtract vectors, in components and in a picture without
coordinates, write any segment of a figure through two chosen vectors, and
divide a segment in a given ratio.
What goes wrong: lengths added instead of vectors; the segment joining two tips
taken for the sum; u - v drawn towards v; one component left unscaled or one
sign lost when a bracket is opened; a walk along a figure taken against an
arrow without a minus; the two weights of the section formula not crossed.
Can do it: read a combination of two vectors from a tiling, turn "on one line"
or "inside the triangle" into conditions on coefficients, and use symmetry and
sums of vectors to answer without knowing every point.
The dot product, areas by determinants and equations of lines are not used.
"""
import math

from sympy import sqrt

from bank_kit import WHY, P, Part, Q, S, geo_fig, note, plane, seg, table
from vector_kit import ex, garrow, ov, vc, vectors

UNIT, PREFIX = "vector-arithmetic", "vec-ar"
TITLE = ("Векторын үйлдлүүд", "Vector Arithmetic")
BLURB = ("Векторуудыг гинжлэн нэмэх, тоогоор үржүүлэх, хасах, гурвалжин ба параллелограмм доторх вектор, медиан, хэрчмийг харьцаагаар хуваах, коэффициентээр цэгийн байрыг таних.",
         "Chaining, scaling and subtracting vectors, vectors in triangles and parallelograms, medians, the section formula, and what the coefficients say about a point.")
MASTERY = {
    "skill": ("Векторуудыг нэмж, хасаж, тоогоор үржүүлж, дүрсийн дурын хэрчмийг хоёр вектороор илэрхийлж, хэрчмийг өгсөн харьцаагаар хуваана.",
              "Add, subtract and scale vectors, write any segment of a figure through two vectors, and divide a segment in a given ratio."),
    "mistakes": [
        ("Векторуудын оронд уртуудыг нэмэх.", "Adding lengths instead of vectors."),
        ("Нэг цэгээс зурсан хоёр векторын төгсгөлийг холбосон хэрчмийг нийлбэр гэж бодох.", "Taking the segment that joins the two tips for the sum."),
        ("$\\vec{u} - \\vec{v}$ векторыг $\\vec{v}$ рүү чиглүүлэх.", "Pointing $\\vec{u} - \\vec{v}$ towards $\\vec{v}$."),
        ("Сумны эсрэг явахдаа хасах тэмдэг тавихаа мартах.", "Walking against an arrow without writing a minus."),
        ("Хуваах томьёонд үзүүр бүрийг өөрийн талын хэсгээр жинлэх.", "Weighting each endpoint by its own part of the ratio in the section formula."),
    ],
    "canDo": ("Координатгүй зургаас векторын эвлүүлгийг уншиж, коэффициентээр цэгийн байрыг тодорхойлж, тэгш хэм ба нийлбэрийг ашиглан олон цэгтэй бодлогыг богино замаар бодно.",
              "Read a combination of vectors from a picture without coordinates, locate a point by its coefficients, and use symmetry and sums to settle problems with many points."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "opposite": ("Чиглэл нь эсрэг байна. Хаанаас эхэлж хаана төгсөхийг дахин хараарай.", "The direction is opposite. Look again at where it starts and where it ends."),
    "swapped": ("Хоёр координатын байрыг сольжээ. Эхлээд хэвтээ, дараа нь босоо координатыг бичнэ.", "The two components are swapped. The horizontal one is written first."),
    "sign": ("Нэг координатын тэмдэг буруу байна.", "One component has the wrong sign."),
    "crossed": ("Харьцааны хоёр хэсгийн байрыг сольжээ.", "The two parts of the ratio are swapped."),
    "mixed": ("$\\vec{a}$ ба $\\vec{b}$-ийн коэффициентийг сольжээ.", "The coefficients of $\\vec{a}$ and $\\vec{b}$ are swapped."),
    "other-leg": ("Энэ хэсгийг эсрэг чиглэлд нисвэл төгсгөлийн цэг өөр газар гарна. Шалгаарай.", "With this leg reversed the end point is somewhere else. Check it."),
    "example": ("Нэг хоёр жишээ зурж үзээрэй.", "Draw one or two examples."),
})
va, vb, vu, vv, vw, vp, vq = ("\\vec{%s}" % c for c in "abuvwpq")
AXIS = ("Баруун ба дээш чиглэл эерэг, торны нэг нүдний тал $1$ нэгж.", "Right and up are positive, and the side of one grid square is $1$ unit.")


# --- helpers ----------------------------------------------------------------
def V(p):
    return f"${vc(*p)}$"


def N(v):
    return f"${ex(v)}$"


def pn(n, p):
    """A point with its coordinates, without dollars: A(1,\\ 2)."""
    return f"{n}{vc(*p)}"


def pts_(d):
    """$A(1, 2)$, $B(3, 4)$ as separate pieces."""
    return ", ".join(f"${pn(k, p)}$" for k, p in d)


def cb(p, q, a=va, b=vb):
    """p a + q b written the usual way; q may be zero."""
    out = ""
    for c, x in ((Q(p), a), (Q(q), b)):
        if c:
            k = "" if abs(c) == 1 else ex(abs(c))
            out += (f" {'-' if c < 0 else '+'} " if out else "-" if c < 0 else "") + k + x
    return out or "\\vec{0}"


def C(p, q, a=va, b=vb):
    return f"${cb(p, q, a, b)}$"


def O(ab):
    return f"${ov(ab)}$"


def times(k):
    return "once" if abs(k) == 1 else f"${abs(k)}$ times"


def pp(ab):
    """Two points as an ordered pair (start, end): a typed BC and CB would count as the same."""
    return f"$({ab[0]},\\ {ab[1]})$"


def lat(x, y):
    """The length of (x, y) as LaTeX."""
    return ex(sqrt(Q(x) ** 2 + Q(y) ** 2))


def add(*vs):
    return tuple(sum(Q(v[i]) for v in vs) for i in range(len(vs[0])))


def k_(k, v):
    return tuple(Q(k) * Q(x) for x in v)


def sub(u, v):
    return add(u, k_(-1, v))


def M(v):
    """A vector as a check string."""
    return "Matrix([" + ", ".join(S(x) for x in v) + "])"


def grid(*ps, pad=1):
    """Square limits round the points and the origin."""
    x, y = [0, *[p[0] for p in ps]], [0, *[p[1] for p in ps]]
    return (min(x) - pad, max(x) + pad), (min(y) - pad, max(y) + pad)


def ratio(a, b):
    a, b = Q(a), Q(b)
    k = Q(a, b)
    return f"${k.p} : {k.q}$"


def frame(pts, height=190, arrows=(), segs=(), show=(), dashed=(), extra=()):
    """A drawing: arrows = [(a, b, label or None)] in orange, segs and dashed as "AB" strings."""
    pts = {k: (float(x), float(y)) for k, (x, y) in pts.items()}
    obj = [seg(s[0], s[1]) for s in segs] + [seg(s[0], s[1], dashed=True) for s in dashed]
    for a, b, t in arrows:
        obj += garrow(pts, a, b, t, color="accent")
    return geo_fig(pts, obj + list(extra), show=list(show), height=height)


# === A: adding ===============================================================
A = Part("A", 1, ("Векторуудыг нэмэх", "Adding vectors"),
         ("Гурвалжны дүрмээр гинжилж эсвэл параллелограммын дүрмээр нэмнэ. Уртуудыг биш, векторуудыг нэмнэ.", "Chain the vectors tip to tail or use the parallelogram. Add vectors, never lengths."),
         ("Векторуудыг зураг ба координатаар нэмж, дутуу нэмэгдэхүүнийг олно.", "Add vectors in a picture and in components, and find a missing term."),
         ("$(x_1,\\ y_1) + (x_2,\\ y_2) = (x_1 + x_2,\\ y_1 + y_2)$. Гинжлэхэд дундах үсэг хорогдоно: $\\overrightarrow{AB} + \\overrightarrow{BC} = \\overrightarrow{AC}$. Нэг цэгээс зурсан хоёр векторын нийлбэр нь параллелограммын диагональ.",
          "$(x_1,\\ y_1) + (x_2,\\ y_2) = (x_1 + x_2,\\ y_1 + y_2)$. In a chain the middle letter cancels: $\\overrightarrow{AB} + \\overrightarrow{BC} = \\overrightarrow{AC}$. The sum of two vectors drawn from one point is the diagonal of the parallelogram."))


@A.kind("figure", 1, [([(1, 1), (4, 3)], [(6, 6), (10, 5)], [(8, 1), (7, 4)]),
                      ([(2, 7), (1, 3)], [(4, 2), (9, 4)], [(11, 7), (8, 6)]),
                      ([(1, 5), (5, 7)], [(8, 7), (6, 3)], [(10, 1), (3, 2)])])
def _(p, q, r):
    u, v, w = (sub(b, a) for a, b in (p, q, r))
    s = add(u, v, w)
    e = f"{ov('AB')} + {ov('CD')} + {ov('EF')}"
    return P(f"Зурагт гурван вектор байна. {AXIS[0]} ${e}$ нийлбэрийг координатаар бичээрэй.", f"The figure shows three vectors. {AXIS[1]} Write the sum ${e}$ with its components.", V(s),
             [(V(add(u, v)), "missing-term", ("$\\overrightarrow{EF}$ векторыг нэмээгүй байна.", "The vector $\\overrightarrow{EF}$ was not added.")),
              (V(sub(add(u, v), w)), "end-start", ("$\\overrightarrow{EF}$ векторыг эсрэг чиглэлтэй авчээ. Сумны үзүүр $F$ дээр байна.", "The vector $\\overrightarrow{EF}$ was taken the other way round. Its tip is at $F$.")),
              (V((s[1], s[0])), "swapped"), (V(k_(-1, s)), "opposite")],
             (f"${ov('AB')} = {vc(*u)}$, ${ov('CD')} = {vc(*v)}$, ${ov('EF')} = {vc(*w)}$. Хэвтээ координатуудыг, дараа нь босоо координатуудыг нэмбэл ${vc(*s)}$.",
              f"${ov('AB')} = {vc(*u)}$, ${ov('CD')} = {vc(*v)}$, ${ov('EF')} = {vc(*w)}$. Add the horizontal components, then the vertical ones: ${vc(*s)}$."),
             ("Вектор бүрийг эхлэлээс нь төгсгөл хүртэл нүд тоолж бичээрэй. Векторууд өөр газраас эхэлсэн нь нийлбэрт нөлөөлөхгүй.", "Count squares from the start to the end of each vector. It does not matter that they start in different places."),
             [f"({M(p[1])}-{M(p[0])})+({M(q[1])}-{M(q[0])})+({M(r[1])}-{M(r[0])}) == {M(s)}"],
             fig=vectors((0, 12), (0, 8), [p, q, r], bare=True, points=[(*x, n) for x, n in zip([*p, *q, *r], "ABCDEF")]))


CHAIN = {k: (3 * i * i - 7 * i + 1, 5 * i - 2 * i * i * i) for i, k in enumerate("ABCDEFGHKLMNPQRST")}  # points in no special position


def nm(ab):
    """The vector between two lettered test points."""
    return sub(CHAIN[ab[1]], CHAIN[ab[0]])


@A.kind("reverse", 1, [(["CD", "AB", None, "DE"], "AE", "BC", "BD"), (["RS", None, "PQ", "QR"], "PT", "ST", "RT"), (["NP", "LM", None, "MN"], "KP", "KL", "KM")])
def _(terms, tot, x, over):
    e = " + ".join(ov(t) if t else "\\vec{x}" for t in terms) + " = " + ov(tot)
    chain = " + ".join(ov(t) for t in sorted([t or x for t in terms], key=lambda t: "KLMNP".find(t[0]) if tot[0] == "K" else t))
    known = [t for t in terms if t]
    return P(f"Дурын таван цэгийн хувьд ${e}$. $\\vec{{x}}$ векторын эхлэл, төгсгөл нь эдгээр цэгийн хоёр. Тэр хоёр цэгийг (эхлэл, төгсгөл) гэсэн эрэмбэлсэн хосоор бичээрэй.", f"For any five points ${e}$. The vector $\\vec{{x}}$ begins and ends at two of these points. Write those two points as an ordered pair (start, end).", pp(x),
             [(pp(x[::-1]), "opposite"), (pp(tot), "whole-chain", ("Энэ нь бүх гинжийн нийлбэр, дутуу хэсэг биш.", "That is the sum of the whole chain, not the missing link.")),
              (pp(over), "too-long", ("Энэ вектор гинжид аль хэдийн байгаа хэсгийг давхар авсан байна.", "This vector repeats a link that is already in the chain."))],
             (f"Нэмэгдэхүүнүүдийн байрыг сольж гинжилбэл ${chain} = {ov(tot)}$. Дутуу холбоос нь ${ov(x)}$, хос нь {pp(x)}.", f"Change the order so that the vectors form a chain: ${chain} = {ov(tot)}$. The missing link is ${ov(x)}$, so the pair is {pp(x)}."),
             (f"${ov(tot)}$ векторын эхлэх үсгээс эхлээд, өмнөх векторын төгсгөлийн үсэг дараагийнхаа эхлэл болохоор эрэмбэлээрэй.", f"Start with the first letter of ${ov(tot)}$ and order the vectors so that each one begins where the last one ended."),
             ["+".join(M(nm(t)) for t in known) + f"+{M(nm(x))} == {M(nm(tot))}"])


@A.kind("figure", 2, [((4, 1), (2, 5)), ((-3, 2), (1, -2)), ((-2, -3), (-5, 1))])
def _(a, c):
    b = sub(c, a)
    return P("$O$ цэгт хоёр хүч үйлчилнэ. Зурагт нэг хүчийг улбар шар $\\overrightarrow{OA}$, хоёр хүчний тэнцүү үйлчлэгч хүчийг цэнхэр $\\overrightarrow{OC}$ вектороор үзүүлэв. Нэгж нь ньютон. Нөгөө хүчийг координатаар бичээрэй.",
             "Two forces act at the point $O$. The figure shows one of them as the orange vector $\\overrightarrow{OA}$ and their resultant as the blue vector $\\overrightarrow{OC}$. The unit is one newton. Write the other force with its components.", V(b),
             [(V(k_(-1, b)), "opposite", ("$\\overrightarrow{OA}$-аас $\\overrightarrow{OC}$-г хасжээ. Нөгөө хүч нь тэнцүү үйлчлэгчээс мэдэгдэх хүчийг хассантай тэнцүү.", "Here $\\overrightarrow{OC}$ was taken from $\\overrightarrow{OA}$. The other force is the resultant minus the known force.")),
              (V(add(a, c)), "added", ("Тэнцүү үйлчлэгч дээр мэдэгдэх хүчийг дахин нэмжээ.", "The known force was added to the resultant once more.")),
              (V((b[1], b[0])), "swapped"), (V((b[0], -b[1])), "sign")],
             (f"${ov('OA')} = {vc(*a)}$, ${ov('OC')} = {vc(*c)}$. Нөгөө хүч нь ${ov('OC')} - {ov('OA')} = {vc(*b)}$.", f"${ov('OA')} = {vc(*a)}$ and ${ov('OC')} = {vc(*c)}$. The other force is ${ov('OC')} - {ov('OA')} = {vc(*b)}$."),
             ("$\\overrightarrow{OC}$ бол параллелограммын диагональ, $\\overrightarrow{OA}$ нэг тал нь. Нөгөө тал нь хаана байх вэ?", "$\\overrightarrow{OC}$ is the diagonal of a parallelogram and $\\overrightarrow{OA}$ is one side. Where is the other side?"),
             [f"{M(a)}+{M(b)} == {M(c)}"],
             fig=vectors((-6, 6), (-6, 6), [((0, 0), a), ((0, 0), c)], blue=[1], points=[(0, 0, "O"), (*a, "A"), (*c, "C")]))


@A.kind("explain", 2, [(3, 8), (6, 6), (9, 2)])
def _(p, q):
    lo, hi = abs(p - q), p + q
    zero = lo == 0
    return P(f"$|{vu}| = {p}$, $|{vv}| = {q}$ бөгөөд хоёр вектор дурын чиглэлтэй байж болно. $|{vu} + {vv}|$-ийн хамгийн бага ба хамгийн их утгыг $(m,\\ M)$ эрэмбэлсэн хосоор бичээрэй.",
             f"$|{vu}| = {p}$ and $|{vv}| = {q}$, and the two vectors may point in any direction. Write the least and the greatest value of $|{vu} + {vv}|$ as an ordered pair $(m,\\ M)$.", V((lo, hi)),
             [(V((max(p, q), hi)), "never-shorter", ("Нийлбэр нэмэгдэхүүнээсээ богино байж болно. Векторуудыг эсрэг чиглүүлээд үзээрэй.", "A sum can be shorter than its terms. Point the vectors in opposite directions.")),
              (V((0, hi)), "always-cancel", ("Эсрэг чиглэлтэй векторууд уртууд нь тэнцүү үед л бүрэн хорогдоно.", "Vectors in opposite directions cancel completely only when their lengths are equal.")),
              (f"$({lo},\\ {ex('\\sqrt{%d}' % (p*p+q*q) if not zero else '6\\sqrt{2}')})$", "right-angle", ("Хамгийн их утга гэж хоёр вектор перпендикуляр байх тохиолдлыг авчээ. Ижил чиглэлтэй бол нийлбэр бүр урт.", "The greatest value here is the case of perpendicular vectors. In the same direction the sum is longer.")),
              (V((p, q)), "own-lengths", ("Эдгээр нь векторуудын өөрсдийнх нь урт.", "Those are the lengths of the two vectors themselves."))],
             (f"Ижил чиглэлтэй үед нийлбэр хамгийн урт: ${p} + {q} = {hi}$. Эсрэг чиглэлтэй үед хамгийн богино: ${max(p, q)} - {min(p, q)} = {lo}$.", f"In the same direction the sum is longest: ${p} + {q} = {hi}$. In opposite directions it is shortest: ${max(p, q)} - {min(p, q)} = {lo}$."),
             ("Эхний векторыг байранд нь үлдээгээд, төгсгөлөөс нь хоёр дахь векторыг эргүүлж зураарай.", "Keep the first vector still, start the second one at its tip and turn it round that point."),
             [f"Eq(sqrt({p}**2+{q}**2+2*{p}*{q}*cos(pi)), {lo})", f"Eq(sqrt({p}**2+{q}**2+2*{p}*{q}*cos(0)), {hi})"])


@A.kind("find-the-mistake", 2, [((2, 5), (3, -4)), ((-1, 4), (5, -2)), ((3, -2), (-4, -1))])
def _(u, d):
    v = add(u, d)
    s = add(u, v)
    return P(f"Анар ${vu} + {vv}$ нийлбэрийг олохдоо ${vu} = {ov('OA')} = {vc(*u)}$ ба ${vv} = {ov('OB')}$ векторыг нэг $O$ цэгээс зурж, нийлбэр нь ${ov('AB')}$ гэж бодоод ${vc(*d)}$ гэсэн буруу хариу гаргажээ. Зөв нийлбэрийг олоорой.",
             f"To find ${vu} + {vv}$, Anar drew ${vu} = {ov('OA')} = {vc(*u)}$ and ${vv} = {ov('OB')}$ from the same point $O$, thought that the sum was ${ov('AB')}$, and got the wrong answer ${vc(*d)}$. Find the correct sum.", V(s),
             [(V(v), "only-v", (f"Энэ нь ${vv}$ вектор. Дээр нь ${vu}$-г нэмэх үлдсэн.", f"That is ${vv}$. The vector ${vu}$ still has to be added.")),
              (V(sub(k_(2, u), d)), "tip-order", (f"${ov('AB')}$ векторын чиглэлийг эсрэгээр авчээ. $A$ бол ${vu}$-ийн төгсгөл.", f"The direction of ${ov('AB')}$ was reversed. $A$ is the tip of ${vu}$.")),
              (V(k_(-1, d)), "only-turned", ("Буруу хариуны зөвхөн тэмдгийг сольжээ. $AB$ бол нийлбэр биш, нөгөө диагональ.", "Only the signs of the wrong answer were changed. $AB$ is the other diagonal, not the sum.")), (V((s[1], s[0])), "swapped")],
             (f"${ov('AB')} = {vv} - {vu}$ тул ${vv} = {vc(*u)} + {vc(*d)} = {vc(*v)}$. Нийлбэр нь ${vu} + {vv} = {vc(*u)} + {vc(*v)} = {vc(*s)}$.", f"${ov('AB')} = {vv} - {vu}$, so ${vv} = {vc(*u)} + {vc(*d)} = {vc(*v)}$. The sum is ${vu} + {vv} = {vc(*u)} + {vc(*v)} = {vc(*s)}$."),
             (f"Анарын олсон вектор $A$-аас $B$ рүү явна. Эндээс эхлээд ${vv}$-г сэргээгээрэй.", f"The vector Anar found goes from $A$ to $B$. Use it to get ${vv}$ first."),
             [f"{M(v)}-{M(u)} == {M(d)}", f"{M(u)}+{M(v)} == {M(s)}"])


@A.kind("figure", 2, [([(1, 2), (5, 1), (9, 3), (6, 7), (2, 6)], 2, 5), ([(1, 5), (3, 1), (10, 2), (8, 7)], 0, 4), ([(2, 1), (6, 0), (10, 3), (9, 7), (4, 8), (1, 5)], 4, 6)])
def _(p, k, n):
    name = "ABCDEF"[:n]
    ar = [(p[i], p[(i + 1) % n]) if i != k else (p[(i + 1) % n], p[i]) for i in range(n)]
    r = sub(ar[k][1], ar[k][0])
    s = k_(2, r)
    e = name[(k + 1) % n] + name[k]
    assert add(*[sub(b, a) for a, b in ar]) == s
    w = {4: ("дөрвөн", "four"), 5: ("таван", "five"), 6: ("зургаан", "six")}[n]
    return P(f"Зурагт ${name}$ {w[0]} өнцөгтийн тал бүрийг вектор болгож зуржээ. {AXIS[0]} Эдгээр {w[0]} векторын нийлбэрийг координатаар бичээрэй.",
             f"In the figure every side of the polygon ${name}$ is drawn as a vector. {AXIS[1]} Write the sum of these {w[1]} vectors with its components.", V(s),
             [(V((0, 0)), "closed", ("Бүх сум нэг зүгт тойрсон бол нийлбэр тэг болох байсан. Нэг сум эсрэг чиглэлтэй байна.", "The sum would be zero if every arrow went round the same way. One of them points the other way.")),
              (V(r), "once", ("Эсрэг чиглэсэн векторыг нэг удаа тооцжээ. Бусад векторын нийлбэр тэг биш.", "The reversed vector was counted once. The other vectors do not add up to zero.")),
              (V(k_(-1, s)), "opposite"), (V((s[1], s[0])), "swapped")],
             (f"${ov(e)}$ векторын чиглэл бусдаас эсрэг. Үлдсэн векторууд ${name[(k+1)%n]}$ цэгээс эхэлж ${name[k]}$ цэгт төгсдөг тул тэдний нийлбэр ч ${ov(e)} = {vc(*r)}$. Нийт $2 \\cdot {vc(*r)} = {vc(*s)}$.",
              f"The vector ${ov(e)}$ goes against the others. The rest form a chain from ${name[(k+1)%n]}$ to ${name[k]}$, so their sum is ${ov(e)} = {vc(*r)}$ too. The total is $2 \\cdot {vc(*r)} = {vc(*s)}$."),
             ("Сумнуудын чиглэлийг хараарай: аль нь бусдаасаа эсрэг тойрч байна вэ?", "Look at the arrowheads: does one of them go round the other way?"),
             ["+".join(f"({M(b)}-{M(a)})" for a, b in ar) + f" == {M(s)}"],
             fig=vectors((0, 11), (-1, 9), ar, bare=True, points=[(*q, c) for q, c in zip(p, name)]))


# === B: scaling ==============================================================
B = Part("B", 1, ("Тоогоор үржүүлэх ба шугаман эвлүүлэг", "Scaling and linear combinations"),
         ("Тоогоор үржүүлэхэд хоёр координат хоёулаа үржинэ. Сөрөг тоо чиглэлийг эсрэг болгоно.", "Both components are multiplied by the number. A negative number reverses the direction."),
         ("Векторыг тоогоор үржүүлж, эвлүүлэг бичиж, энгийн векторын тэгшитгэл бодно.", "Scale vectors, write combinations and solve simple vector equations."),
         ("$k(x,\\ y) = (kx,\\ ky)$, урт нь $|k|$ дахин өөрчлөгдөнө. Векторын тэгшитгэлийг тооны тэгшитгэл шиг, координат бүрээр бодно.",
          "$k(x,\\ y) = (kx,\\ ky)$, and the length is multiplied by $|k|$. A vector equation is solved like an equation with numbers, component by component."))


@B.kind("figure", 1, [("GC", "AC"), ("BF", "HB"), ("BG", "FH")])
def _(x, y):
    i = "ABCDEFGH".index
    m, n = i(x[1]) - i(x[0]), i(y[1]) - i(y[0])
    k = Q(m, n)
    pts = {c: (j, .28 * j) for j, c in enumerate("ABCDEFGH")}
    return P(f"Зураг дээрх найман цэг нэг шулуун дээр ижил зайтай оршино. ${ov(x)} = k{ov(y)}$ байх $k$ тоог олоорой.", f"The eight points in the figure lie on one line at equal distances. Find the number $k$ for which ${ov(x)} = k{ov(y)}$.", N(k),
             [(N(-k), "direction", ("Хоёр векторын чиглэлийг харьцуулаарай. $k$-гийн тэмдэг үүнээс хамаарна.", "Compare the directions of the two vectors. They decide the sign of $k$.")),
              (N(1 / k), "inverted", (f"Хуваах дарааллыг сольжээ. ${ov(y)}$-г $k$ дахин авахад ${ov(x)}$ гарна.", f"The division is upside down. Taking ${ov(y)}$ $k$ times gives ${ov(x)}$.")),
              (N((1 if k > 0 else -1) * Q(abs(m) + 1, abs(n) + 1)), "points-counted", ("Зайг биш, цэгүүдийг тоолжээ.", "Points were counted instead of steps."))],
             (f"${ov(x)}$ нь ${abs(m)}$ алхам, ${ov(y)}$ нь ${abs(n)}$ алхам урт. Чиглэл нь {'ижил' if k > 0 else 'эсрэг'} тул $k = {ex(k)}$.", f"${ov(x)}$ is ${abs(m)}$ steps long and ${ov(y)}$ is ${abs(n)}$ steps long. The directions are {'the same' if k > 0 else 'opposite'}, so $k = {ex(k)}$."),
             ("Хоёр цэгийн хоорондох алхмыг тоолж, чиглэлийг нь тэмдгээр бичээрэй.", "Count the steps between the points and write the direction as a sign."),
             [f"Eq({S(k)}*({i(y[1])}-{i(y[0])}), {i(x[1])}-{i(x[0])})"],
             fig=geo_fig(pts, [seg("A", "H")], show="ABCDEFGH", height=130))


@B.kind("multi-step", 2, [((3, -1), (-1, 4), (2, 1), (1, -1), "u"), ((-2, 5), (3, 1), (1, 3), (1, -2), "v"), ((4, -3), (-1, 5), (3, 2), (1, 2), "u")])
def _(u, v, c, d, ask):
    e = [cb(*t, a=vu, b=vv) for t in (c, d)]
    r = [add(k_(t[0], u), k_(t[1], v)) for t in (c, d)]
    x, o = (u, v) if ask == "u" else (v, u)
    # eliminate the other vector: with these coefficients the lines are added or subtracted as they stand
    s = 1 if (c[1] + d[1] if ask == "u" else c[0] + d[0]) == 0 else -1
    k = c[0] + s * d[0] if ask == "u" else c[1] + s * d[1]
    big = k_(k, x)
    assert add(r[0], k_(s, r[1])) == big and k > 1
    nx, no = (vu, vv) if ask == "u" else (vv, vu)
    how = ("нэмбэл", "Adding the two equalities") if s == 1 else ("хасвал", "Subtracting the second equality from the first")
    return P(f"${e[0]} = {vc(*r[0])}$ ба ${e[1]} = {vc(*r[1])}$. ${nx}$ векторыг координатаар бичээрэй.", f"${e[0]} = {vc(*r[0])}$ and ${e[1]} = {vc(*r[1])}$. Write ${nx}$ with its components.", V(x),
             [(V(o), "other-vector", (f"Энэ нь ${no}$ вектор.", f"That is ${no}$.")), (V(big), "not-divided", (f"Энэ нь ${cb(k, 0, a=nx)}$. Хуваах үлдсэн.", f"That is ${cb(k, 0, a=nx)}$. It still has to be divided.")), (V((x[0], -x[1])), "sign"), (V(k_(-1, x)), "opposite", ("Энэ нь эсрэг вектор. Хоёр тэнцэтгэлийг нэгтгэсэн тэмдгүүдийг дахин шалгаарай.", "That is the opposite vector. Check the signs used when combining the two equalities."))],
             (f"Хоёр тэнцэтгэлийг {how[0]} ${cb(k, 0, a=nx)} = {vc(*big)}$. Эндээс ${nx} = {vc(*x)}$.", f"{how[1]} gives ${cb(k, 0, a=nx)} = {vc(*big)}$. So ${nx} = {vc(*x)}$."),
             (f"Хоёр үл мэдэгдэгчтэй систем шиг бодож, эхлээд ${no}$-г зайлуулаарай.", f"Treat it like a system with two unknowns and eliminate ${no}$ first."),
             [f"{c[0]}*{M(u)}+{c[1]}*{M(v)} == {M(r[0])}", f"{d[0]}*{M(u)}+({d[1]})*{M(v)} == {M(r[1])}"])


@B.kind("reverse", 2, [((5, 6), (1, -2), "x"), ((6, 1), (-4, 3), "y"), ((-2, 9), (5, 3), "x")])
def _(u, v, ax):
    i = 1 if ax == "x" else 0
    k, w = Q(-u[i], v[i]), Q(-u[1 - i], v[1 - i])
    r = add(u, k_(k, v))
    c = ("босоо", "vertical") if ax == "x" else ("хэвтээ", "horizontal")
    return P(f"${vu} = {vc(*u)}$, ${vv} = {vc(*v)}$. ${vu} + k{vv}$ вектор ${ax}$ тэнхлэгтэй параллель байх $k$ тоог олоорой.", f"${vu} = {vc(*u)}$ and ${vv} = {vc(*v)}$. Find the number $k$ for which ${vu} + k{vv}$ is parallel to the ${ax}$-axis.", N(k),
             [(N(w), "wrong-component", (f"Нөгөө координатыг тэг болгожээ. ${ax}$ тэнхлэгтэй параллель векторын {c[0]} координат тэг байна.", f"The other component was made zero. A vector parallel to the ${ax}$-axis has {c[1]} component zero.")),
              (N(-k), "sign-lost", ("Гишүүнийг тэнцүүгийн нөгөө талд гаргахдаа тэмдгийг нь солиогүй байна.", "A term was moved across the equals sign without changing its sign.")),
              (N(1 / k), "inverted", ("Хуваах дарааллыг сольжээ.", "The division is upside down."))],
             (f"{c[0].capitalize()} координат тэг байх ёстой: ${ex(u[i])} + k \\cdot {ex(v[i]) if v[i] > 0 else '(' + ex(v[i]) + ')'} = 0$, эндээс $k = {ex(k)}$. Тэгвэл ${vu} + k{vv} = {vc(*r)}$.", f"The {c[1]} component must be zero: ${ex(u[i])} + k \\cdot {ex(v[i]) if v[i] > 0 else '(' + ex(v[i]) + ')'} = 0$, so $k = {ex(k)}$. Then ${vu} + k{vv} = {vc(*r)}$."),
             (f"${ax}$ тэнхлэгтэй параллель векторын нэг координат ямагт ижил утгатай. Аль нь вэ?", f"One component of every vector parallel to the ${ax}$-axis has the same value. Which one?"),
             [f"Eq({S(u[i])}+{S(k)}*{S(v[i])}, 0)", f"Ne({S(u[1-i])}+{S(k)}*{S(v[1-i])}, 0)"])


@B.kind("modelling", 2, [((-5, 9), (3, -2), 3, 7), ((8, -1), (-2, 1), 4, 9), ((-6, -7), (4, 3), 2, 8)])
def _(s, v, m, n):
    X, Y = add(s, k_(m, v)), add(s, k_(n, v))
    return P(f"Компьютер тоглоомын баатар секунд бүрд ижил вектороор шилжинэ. ${m}$ секундийн дараа ${vc(*X)}$ цэгт, ${n}$ секундийн дараа ${vc(*Y)}$ цэгт байв. Хөдөлж эхэлсэн цэгийн координатыг олоорой.",
             f"A character in a computer game moves by the same vector every second. After ${m}$ seconds it was at ${vc(*X)}$ and after ${n}$ seconds at ${vc(*Y)}$. Find the coordinates of the point where it started.", V(s),
             [(V(v), "one-step", ("Энэ нь нэг секундийн шилжилтийн вектор.", "That is the vector of one second's move.")),
              (V(sub(X, v)), "one-back", (f"Зөвхөн нэг алхам ухарчээ. Нийт ${m}$ алхам буцна.", f"This goes back only one step. There are ${m}$ steps to undo.")),
              (V(add(X, k_(m, v))), "forward", ("Буцахын оронд урагш явжээ.", "This goes forward instead of back.")), (V(sub(X, sub(Y, X))), "all-back", (f"${n - m}$ секундийн шилжилтийг бүтнээр нь хасчээ.", f"The whole move of ${n - m}$ seconds was taken away."))],
             (f"${n} - {m} = {n-m}$ секундэд ${vc(*sub(Y, X))}$ шилжсэн тул нэг секундэд ${vc(*v)}$. Эхлэл нь ${vc(*X)} - {m} \\cdot {vc(*v)} = {vc(*s)}$.", f"In ${n} - {m} = {n-m}$ seconds it moved by ${vc(*sub(Y, X))}$, so ${vc(*v)}$ in one second. It started at ${vc(*X)} - {m} \\cdot {vc(*v)} = {vc(*s)}$."),
             ("Эхлээд хоёр байрлалын хоорондох шилжилтээс нэг секундийн векторыг олоорой.", "First find the vector of one second from the move between the two positions."),
             [f"{M(s)}+{m}*{M(v)} == {M(X)}", f"{M(s)}+{n}*{M(v)} == {M(Y)}"])


@B.kind("recall", 2, [((3, 1, -2), (2, 1, -3), 7, 5), ((4, 1, 3), (6, 1, 2), 5, 3), ((2, 5, -1), (5, 2, 1), 4, 2)])
def _(f, g, la, lb):
    # f: k(pa + qb), minus g: l(ra + sb)
    ca, cc = f[0] * f[1] - g[0] * g[1], f[0] * f[2] - g[0] * g[2]
    assert (ca == 0) != (cc == 0)
    k, L, other, x = (ca, la, lb, va) if ca else (cc, lb, la, vb)
    gone = vb if ca else va
    e = f"{f[0]}({cb(f[1], f[2])}) - {g[0]}({cb(g[1], g[2])})"
    o1, o2 = cb(f[0] * f[1], f[0] * f[2]), cb(-g[0] * g[1], -g[0] * g[2])
    o2 = "- " + o2[1:] if o2.startswith("-") else "+ " + o2
    r = abs(k) * L
    return P(f"$|{va}| = {la}$, $|{vb}| = {lb}$. ${e}$ векторын уртыг олоорой.", f"$|{va}| = {la}$ and $|{vb}| = {lb}$. Find the length of the vector ${e}$.", N(r),
             [(N(abs(k) * other), "wrong-one", (f"${gone}$ хорогдсон. ${x}$ векторын уртыг ашиглана.", f"${gone}$ cancels. Use the length of ${x}$.")),
              (N(-r), "negative-length", ("Урт сөрөг байдаггүй.", "A length is never negative.")),
              (N(abs(k) * (la + lb)), "both", (f"Хаалт нээхэд ${gone}$ хорогдоно. Уртыг нь нэмэх шаардлагагүй.", f"${gone}$ cancels when the brackets are opened, so its length is not added.")),
              (N(L), "factor-lost", ("Урт коэффициентийн абсолют утга дахин өөрчлөгдөнө.", "The length is multiplied by the absolute value of the coefficient."))],
             (f"${e} = {o1} {o2} = {cb(ca, cc)}$. Урт нь ${abs(k)} \\cdot {L} = {r}$.", f"${e} = {o1} {o2} = {cb(ca, cc)}$. Its length is ${abs(k)} \\cdot {L} = {r}$."),
             ("Эхлээд хаалт нээж, төсөөтэй гишүүдийг эмхэтгээрэй.", "Open the brackets and collect like terms first."),
             [f"Eq({f[0]}*({f[1]})-{g[0]}*({g[1]}), {ca})", f"Eq({f[0]}*({f[2]})-{g[0]}*({g[2]}), {cc})", f"Eq(Abs({k})*{L}, {r})"])


@B.kind("multi-step", 2, [([(2, 1), (-1, 3), (0, -2)], 50), ([(3, 0), (1, -2), (-5, 1), (2, 2)], 30), ([(4, -1), (-2, -2), (1, 1)], 40)])
def _(c, n):
    s, (q, r) = add(*c), divmod(n, len(c))
    rest = add(*c[:r])
    end = add(k_(q, s), rest)
    T = lambda h: table(h, [[f"${i+1}$", V(x)] for i, x in enumerate(c)])
    return P("Робот $(0,\\ 0)$ цэгээс эхлэн хүснэгтийн командуудыг дарааллаар нь гүйцэтгэнэ. Сүүлчийн командын дараа $1$ дүгээр командаас дахин эхэлнэ." + T(["Команд", "Шилжилт"]) + f"Нийт ${n}$ команд гүйцэтгээд зогссон цэгийн координатыг олоорой.",
             "A robot starts at $(0,\\ 0)$ and carries out the commands of the table in order. After the last command it begins again with number $1$." + T(["Command", "Move"]) + f"Find the coordinates of the point where it is after ${n}$ commands in all.", V(end),
             [(V(k_(q, s)), "rest-lost", ("Бүтэн давталтуудаас хойш гүйцэтгэсэн командыг орхижээ.", "What comes after the full rounds was forgotten.")),
              (V(k_(q + 1, s)), "round-up", ("Сүүлчийн давталтыг бүтэн гүйцэтгэсэн гэж тооцжээ.", "The last round was counted as a full one.")),
              (V(k_(n, s)), "rounds-commands", ("Командын тоог давталтын тоо гэж авчээ.", "The number of commands was taken for the number of rounds."))],
             (f"Нэг давталтын шилжилт ${vc(*s)}$. ${n} = {q} \\cdot {len(c)} + {r}$ тул ${q}$ бүтэн давталт ба эхний ${r}$ команд гүйцэтгэнэ: ${q} \\cdot {vc(*s)} + {vc(*rest)} = {vc(*end)}$.", f"One round moves the robot by ${vc(*s)}$. Since ${n} = {q} \\cdot {len(c)} + {r}$, there are ${q}$ full rounds and {'the first command' if r == 1 else f'the first ${r}$ commands'}: ${q} \\cdot {vc(*s)} + {vc(*rest)} = {vc(*end)}$."),
             ("Нэг бүтэн давталтын дараа робот ямар вектороор шилжсэн байх вэ?", "By what vector has the robot moved after one full round?"),
             [f"{q}*({'+'.join(M(x) for x in c)})+{'+'.join(M(x) for x in c[:r])} == {M(end)}", f"Eq({q}*{len(c)}+{r}, {n})"])


# === C: subtraction ==========================================================
CC = Part("C", 1, ("Векторуудыг хасах", "Subtracting vectors"),
          (f"Нэг цэгээс зурсан ${vu}$, ${vv}$ векторын хувьд ${vu} - {vv}$ нь ${vv}$-ийн төгсгөлөөс ${vu}$-ийн төгсгөл рүү явна.", f"When ${vu}$ and ${vv}$ start at one point, ${vu} - {vv}$ goes from the tip of ${vv}$ to the tip of ${vu}$."),
          ("Векторын ялгаврыг зураг, координат, үсгээр олж, хасах тэмдгийн алдааг таньна.", "Find a difference in a picture, in components and in letters, and spot sign errors."),
          (f"${vu} - {vv} = {vu} + (-{vv})$, өөрөөр хэлбэл координатаар хасна. $\\overrightarrow{{OA}} - \\overrightarrow{{OB}} = \\overrightarrow{{BA}}$, $-\\overrightarrow{{AB}} = \\overrightarrow{{BA}}$.",
           f"${vu} - {vv} = {vu} + (-{vv})$, so subtract the components. $\\overrightarrow{{OA}} - \\overrightarrow{{OB}} = \\overrightarrow{{BA}}$ and $-\\overrightarrow{{AB}} = \\overrightarrow{{BA}}$."))


@CC.kind("figure", 1, [((1, 1), (5, 2), (2, 4), (7, 5), "KEFD"), ((9, 1), (7, 3), (11, 5), (6, 6), "EDKF"), ((1, 7), (4, 8), (2, 5), (8, 4), "DFEK")])
def _(o, a, b, c, lab):
    d = sub(a, b)
    cand = [add(c, k_(-1, d)), add(c, d), add(c, (d[0], -d[1])), add(c, (-d[0], d[1]))]
    good = lab[1]
    text = {lab[0]: ("Энэ нь $\\overrightarrow{OB} - \\overrightarrow{OA}$. Ялгавар эхэлж бичсэн вектор руу чиглэнэ.", "That is $\\overrightarrow{OB} - \\overrightarrow{OA}$. A difference points to the vector written first."),
            lab[2]: ("Босоо чиглэлийн тэмдэг буруу байна.", "The vertical direction has the wrong sign."), lab[3]: ("Хэвтээ чиглэлийн тэмдэг буруу байна.", "The horizontal direction has the wrong sign.")}
    return P("Зурагт $\\overrightarrow{OA} - \\overrightarrow{OB} = \\overrightarrow{CX}$ байх $X$ цэгийг $D$, $E$, $F$, $K$ үсгийн нэгээр тэмдэглэжээ. $X$ цэгийн үсгийг бичээрэй.",
             "In the figure $\\overrightarrow{OA} - \\overrightarrow{OB} = \\overrightarrow{CX}$, where the point $X$ is marked with one of the letters $D$, $E$, $F$, $K$. Write the letter of $X$.", f"${good}$",
             [(f"${k}$", f"point-{i}", t) for i, (k, t) in enumerate(text.items())],
             (f"$\\overrightarrow{{OA}} - \\overrightarrow{{OB}} = \\overrightarrow{{BA}} = {vc(*d)}$. $C$ цэгээс энэ вектороор шилжвэл ${good}$ цэгт очно.", f"$\\overrightarrow{{OA}} - \\overrightarrow{{OB}} = \\overrightarrow{{BA}} = {vc(*d)}$. Moving from $C$ by this vector leads to ${good}$."),
             ("$\\overrightarrow{OA} - \\overrightarrow{OB}$ нь $A$, $B$ хоёр цэгийг холбоно. Хааш чиглэх вэ?", "$\\overrightarrow{OA} - \\overrightarrow{OB}$ joins the points $A$ and $B$. In which direction?"),
             [f"({M(a)}-{M(o)})-({M(b)}-{M(o)}) == {M(cand[1])}-{M(c)}"],
             fig=vectors((0, 12), (0, 9), [(o, a), (o, b)], bare=True, points=[(*o, "O"), (*a, "A"), (*b, "B"), (*c, "C"), *[(*map(int, p), l) for p, l in zip(cand, lab)]]))


@CC.kind("direct", 1, [(["AB", "-AC", "DC"], "DB"), (["PQ", "-RQ", "-SR"], "PS"), (["KM", "-KL", "-NM"], "LN")])
def _(t, r):
    e = ov(t[0]) + "".join(f" - {ov(x[1:])}" if x[0] == "-" else f" + {ov(x)}" for x in t[1:])
    steps = {"DB": f"{ov('AB')} - {ov('AC')} = {ov('CB')}", "PS": f"{ov('PQ')} + {ov('QR')} + {ov('RS')} = {ov('PS')}", "LN": f"{ov('KM')} - {ov('KL')} = {ov('LM')}"}[r]
    last = {"DB": f"{ov('DC')} + {ov('CB')} = {ov('DB')}", "PS": f"-{ov('RQ')} = {ov('QR')}", "LN": f"{ov('LM')} + {ov('MN')} = {ov('LN')}"}[r]
    w = {"DB": [("AD", "Эхлэх ба төгсөх цэгийг дахин хянаарай.", "Check again where it starts and ends."), ("BC", "$\\overrightarrow{DC}$-г нэмээгүй, чиглэлийг ч эсрэгээр авчээ.", "$\\overrightarrow{DC}$ was not added, and the direction is reversed too.")],
         "PS": [("PR", "$-\\overrightarrow{SR} = \\overrightarrow{RS}$ хэсгийг орхижээ.", "The part $-\\overrightarrow{SR} = \\overrightarrow{RS}$ was left out."), ("QS", "$\\overrightarrow{PQ}$ хэсгийг орхижээ.", "The part $\\overrightarrow{PQ}$ was left out.")],
         "LN": [("LM", "$-\\overrightarrow{NM} = \\overrightarrow{MN}$ хэсгийг орхижээ.", "The part $-\\overrightarrow{NM} = \\overrightarrow{MN}$ was left out."), ("KN", "$\\overrightarrow{KL}$-г хасаагүй байна.", "$\\overrightarrow{KL}$ was not subtracted.")]}[r]
    chk = "+".join((f"(-1)*{M(nm(x[1:]))}" if x[0] == "-" else M(nm(x))) for x in t)
    return P(f"Дурын дөрвөн цэгийн хувьд ${e}$ илэрхийлэл эдгээр цэгийн хоёрыг холбосон ганц вектортой тэнцүү. Тэр векторын хоёр цэгийг (эхлэл, төгсгөл) гэсэн эрэмбэлсэн хосоор бичээрэй.", f"For any four points, ${e}$ equals a single vector that joins two of them. Write the two points of that vector as an ordered pair (start, end).", pp(r),
             [(pp(r[::-1]), "opposite"), *[(pp(x), "lost-term", (m, n)) for x, m, n in w]],
             (f"${steps}$, ${last}$. Хариу нь {pp(r)}.", f"${steps}$ and ${last}$. The answer is {pp(r)}."),
             ("Хасах тэмдэгтэй векторын хоёр үсгийн байрыг сольж, нэмэх болгоорой.", "Turn a minus into a plus by swapping the two letters of that vector."), [f"{chk} == {M(nm(r))}"])


@CC.kind("modelling", 2, [((12, 3), (7, -9), 2, "м"), ((10, -2), (2, -8), 3, "м"), ((-4, 9), (5, -3), 3, "д")])
def _(u, v, t, who):
    d = sub(u, v)
    r = int(math.hypot(*map(int, d)))
    w = ("Хоёр морьтон", "Two riders") if who == "м" else ("Хоёр дугуйчин", "Two cyclists")
    k = {2: "two", 3: "three"}[t]
    su = add(u, v)
    return P(f"{w[0]} нэг айлаас зэрэг гарч, ${vu} = {vc(*u)}$ км/ц ба ${vv} = {vc(*v)}$ км/ц тогтмол хурдаар шулуун явав. ${t}$ цагийн дараа тэдний хоорондох зай хэдэн км болох вэ?",
             f"{w[1]} leave the same place at the same time and travel in straight lines with constant velocities ${vu} = {vc(*u)}$ km/h and ${vv} = {vc(*v)}$ km/h. How many km apart are they after ${t}$ hours?", (f"${r*t}$ км", f"${r*t}$ km"),
             [((f"${r}$ км", f"${r}$ km"), "one-hour", ("Энэ нь $1$ цагийн дараах зай.", "That is the distance after $1$ hour.")),
              ((f"${ex(int(abs(d[0])+abs(d[1]))*t)}$ км", f"${ex(int(abs(d[0])+abs(d[1]))*t)}$ km"), "components-added", ("Уртыг координатуудын нийлбэрээр биш, Пифагорын теоремоор олно.", "A length comes from the Pythagorean theorem, not from adding the components.")),
              ((f"${lat(*k_(t, su))}$ км", f"${lat(*k_(t, su))}$ km"), "sum", ("Хоорондох зайг хурдуудын ялгавраар олно, нийлбэрээр биш.", "The distance between them comes from the difference of the velocities, not from the sum."))],
             (f"$1$ цагт тэдний хоорондох вектор ${vu} - {vv} = {vc(*d)}$, урт нь ${r}$ км. ${t}$ цагийн дараа ${t} \\cdot {r} = {r*t}$ км.", f"After $1$ hour the vector between them is ${vu} - {vv} = {vc(*d)}$, which is ${r}$ km long. After ${t}$ hours it is ${t} \\cdot {r} = {r*t}$ km."),
             (f"$1$ цагийн дараа хоёулаа хаана байх вэ? Тэр хоёр цэгийг холбосон векторыг бичээрэй.", "Where is each of them after $1$ hour? Write the vector that joins those two points."),
             [f"Eq(sqrt(({t}*({u[0]})-{t}*({v[0]}))**2+({t}*({u[1]})-{t}*({v[1]}))**2), {r*t})"])


@CC.kind("multi-step", 2, [((1, -1, 0), (0, 1, -1), (-1, 0, 1), (3, -1), (-5, 4), (-1, -1)), ((1, -1, 0), (0, -1, 1), (1, 0, -1), (6, 2), (1, -3), (1, -1)), ((-1, 1, 0), (0, 1, -1), (-1, 0, 1), (-2, 7), (4, 1), (1, -1))])
def _(p, q, r, x, y, c):
    w = "\\vec{c}"

    def e(t):
        pos, neg = [(n) for n, k in zip((va, vb, w), t) if k == 1][0], [(n) for n, k in zip((va, vb, w), t) if k == -1][0]
        return f"{pos} - {neg}"
    assert all(c[0] * i + c[1] * j == k for i, j, k in zip(p, q, r))
    z = add(k_(c[0], x), k_(c[1], y))
    z2 = add(k_(c[0], x), k_(-c[1], y))
    link = f"{'-' if c[0] < 0 else ''}({e(p)}) {'-' if c[1] < 0 else '+'} ({e(q)})"
    num = f"{'-' if c[0] < 0 else ''}{vc(*x)} {'-' if c[1] < 0 else '+'} {vc(*y)}"
    return P(f"${e(p)} = {vc(*x)}$ ба ${e(q)} = {vc(*y)}$. ${e(r)}$ векторыг координатаар бичээрэй.", f"${e(p)} = {vc(*x)}$ and ${e(q)} = {vc(*y)}$. Write ${e(r)}$ with its components.", V(z),
             [(V(k_(-1, z)), "opposite", (f"Энэ нь эсрэг вектор. ${e(r)}$ илэрхийллийн дарааллыг хараарай.", f"That is the opposite vector. Look at the order in ${e(r)}$.")),
              (V(z2), "sign-second", (f"${e(q)}$ векторын тэмдгийг буруу авчээ. ${vb}$ хорогдсон эсэхийг шалгаарай.", f"The sign of ${e(q)}$ is wrong. Check that ${vb}$ cancels.")),
              (V(k_(-1, z2)), "both-signs", (f"Ингэж нэгтгэхэд ${vb}$ хорогдохгүй.", f"Combined in this way, ${vb}$ does not cancel.")), (V((z[1], z[0])), "swapped")],
             (f"${e(r)} = {link}$, энд ${vb}$ хорогдоно. ${num} = {vc(*z)}$.", f"${e(r)} = {link}$, where ${vb}$ cancels. ${num} = {vc(*z)}$."),
             (f"${va}$, ${vb}$, $\\vec{{c}}$ тус бүрийг олох боломжгүй. Өгсөн хоёр ялгавраас ${vb}$-г зайлуулаарай.", f"The vectors ${va}$, ${vb}$, $\\vec{{c}}$ cannot be found one by one. Get rid of ${vb}$ using the two given differences."),
             [f"({c[0]})*{M(x)}+({c[1]})*{M(y)} == {M(z)}", f"({c[0]})*{M(p)}+({c[1]})*{M(q)} == {M(r)}"])


@CC.kind("find-the-mistake", 2, [((2, 1), (1, -3), (4, 2), 2, 3), ((5, -2), (3, 4), (1, 1), 3, 2), ((1, 6), (-2, 5), (3, 2), 2, 1)])
def _(u, v, w, k, bad):
    d = sub(v, w) if bad != 1 else sub(w, v)
    kd = k_(k, d) if bad != 2 else (k * d[0], d[1])
    r = sub(u, kd) if bad != 3 else (u[0] - kd[0], u[1] + kd[1])
    right = sub(u, k_(k, sub(v, w)))
    rows = [f"${vv} - {vw} = {vc(*d)}$", f"${k}({vv} - {vw}) = {vc(*kd)}$", f"${vu} - {k}({vv} - {vw}) = {vc(*r)}$", None]
    T = lambda h, last: table(h, [["$1$", rows[0]], ["$2$", rows[1]], ["$3$", rows[2]], ["$4$", last]])
    L2 = r[0] ** 2 + r[1] ** 2
    last = (f"Урт нь $\\sqrt{{{L2}}}$", f"Its length is $\\sqrt{{{L2}}}$")
    name = {1: (f"$1$ дүгээр мөрөнд ${vw} - {vv}$-г олжээ, зөв нь ${vv} - {vw} = {vc(*sub(v, w))}$", f"line $1$ finds ${vw} - {vv}$, while ${vv} - {vw} = {vc(*sub(v, w))}$"),
            2: (f"$2$ дугаар мөрөнд зөвхөн нэг координатыг ${k}$-аар үржүүлжээ, зөв нь ${vc(*k_(k, d))}$", f"line $2$ multiplies only one component by ${k}$, while it should be ${vc(*k_(k, d))}$"),
            3: (f"$3$ дугаар мөрөнд хоёр дахь координатыг хасахын оронд нэмжээ, зөв нь ${vc(*sub(u, kd))}$", f"line $3$ adds the second components instead of subtracting, while it should be ${vc(*sub(u, kd))}$")}[bad]
    tail = ("", "") if bad == 3 else (f" Зөв вектор нь ${vc(*right)}$.", f" The correct vector is ${vc(*right)}$.")
    fb = lambda j: ("Энэ мөрийг өмнөх мөрөөс нь зөв гаргасан. Алдаа үүнээс өмнө гарсан.", "This line follows correctly from the one before it. The mistake was made earlier.") if j > bad else ("Энэ мөр зөв. Алдаа доор байна.", "This line is correct. The mistake is further down.")
    return P(f"${vu} = {vc(*u)}$, ${vv} = {vc(*v)}$, ${vw} = {vc(*w)}$. Тэмүүлэн ${vu} - {k}({vv} - {vw})$ векторын уртыг олсон боловч алдаа гаргажээ." + T(["Мөр", "Бодолт"], last[0]) + "Алдаа анх гарсан мөрийн дугаарыг бичээрэй.",
             f"${vu} = {vc(*u)}$, ${vv} = {vc(*v)}$, ${vw} = {vc(*w)}$. Temuulen worked out the length of ${vu} - {k}({vv} - {vw})$ and made a mistake." + T(["Line", "Working"], last[1]) + "Write the number of the line where the first mistake was made.", N(bad),
             [(N(j), f"line-{j}", fb(j)) for j in (1, 2, 3, 4) if j != bad],
             (f"{name[0]}.{tail[0]}", f"The mistake: {name[1]}.{tail[1]}"),
             ("Мөр бүрийг зөвхөн өмнөх мөртэй нь тулгаж шалгаарай. Хоёр координатыг хоёуланг нь хараарай.", "Check each line against the one before it, both components every time."),
             [f"({M(d)} == {M(v)}-{M(w)}) == {bad != 1}", f"({M(kd)} == {k}*{M(d)}) == {bad != 2}", f"({M(r)} == {M(u)}-{M(kd)}) == {bad != 3}"])


SAY = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
ASN = [(f"Тэг биш ${vu}$, ${vv}$ векторын хувьд $|{vu} - {vv}| < |{vu} + {vv}|$.", f"For non-zero vectors ${vu}$ and ${vv}$, $|{vu} - {vv}| < |{vu} + {vv}|$.", "s",
        (f"${vu} = {vv}$ бол зүүн тал тэг, баруун тал эерэг тул үнэн. ${vu} = -{vv}$ бол зүүн тал эерэг, баруун тал тэг тул худал.", f"If ${vu} = {vv}$, the left side is zero and the right side positive, so it is true. If ${vu} = -{vv}$, it is the other way round, so it is false."),
        [f"({M((1, 2))}-{M((1, 2))}).norm() < ({M((1, 2))}+{M((1, 2))}).norm()", f"({M((1, 2))}+{M((1, 2))}).norm() > ({M((1, 2))}-{M((1, 2))}).norm()"],
        (f"зөвхөн ${vu} = {vv}$ бол", f"only if ${vu} = {vv}$"), ("Хоорондоо хурц өнцөг үүсгэсэн өөр векторууд дээр ч биелнэ.", "It also holds for different vectors that make an acute angle."),
        ("Тэнцүү хоёр вектор, дараа нь эсрэг хоёр вектор авч шалгаарай.", "Try two equal vectors, then two opposite ones.")),
       (f"Параллель биш ${vu}$, ${vv}$ векторын хувьд $|{vu}| + |{vv}| > |{vu} - {vv}|$.", f"For vectors ${vu}$ and ${vv}$ that are not parallel, $|{vu}| + |{vv}| > |{vu} - {vv}|$.", "a",
        (f"${vu}$, ${vv}$, ${vu} - {vv}$ нь нэг гурвалжны гурван тал. Гурвалжны хоёр талын нийлбэр гурав дахиасаа ямагт их.", f"${vu}$, ${vv}$ and ${vu} - {vv}$ are the three sides of a triangle, and two sides together are always longer than the third."),
        [f"sqrt(5)+sqrt(10) > ({M((1, 2))}-{M((-1, 3))}).norm()", f"5+13 > ({M((3, 4))}-{M((-5, -12))}).norm()"],
        (f"зөвхөн $|{vu}| > |{vv}|$ бол", f"only if $|{vu}| > |{vv}|$"), ("Уртуудын аль нь их байх нь хамаагүй.", "It does not matter which length is greater."),
        (f"${vu}$, ${vv}$-г нэг цэгээс зурж, төгсгөлүүдийг нь холбоорой. Ямар дүрс гарах вэ?", f"Draw ${vu}$ and ${vv}$ from one point and join their tips. What shape do you get?")),
       (f"${vu} \\ne {vv}$ байхад ${vu} - {vv} = {vv} - {vu}$.", f"When ${vu} \\ne {vv}$, ${vu} - {vv} = {vv} - {vu}$.", "n",
        (f"${vv} - {vu}$ нь ${vu} - {vv}$-ийн эсрэг вектор. Вектор эсрэг вектортойгоо зөвхөн тэг вектор байх үед тэнцэнэ, тэгвэл ${vu} = {vv}$ болно.", f"${vv} - {vu}$ is the opposite of ${vu} - {vv}$. Only the zero vector equals its opposite, and then ${vu} = {vv}$."),
        [f"({M((1, 2))}-{M((4, 6))} == {M((4, 6))}-{M((1, 2))}) == False", "solve(Eq(x - y, y - x), x) == [y]"],
        (f"зөвхөн $|{vu}| = |{vv}|$ бол", f"only if $|{vu}| = |{vv}|$"), ("Урт тэнцүү байсан ч хоёр ялгавар эсрэг чиглэлтэй.", "Even with equal lengths the two differences point in opposite directions."),
        (f"Хоёр ялгаврыг нэг зураг дээр сумаар зураарай.", "Draw both differences as arrows in one picture."))]


@CC.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, r, why, chk, w, wf, hint = ASN[i]
    fb = {"a": ("Өгүүлбэр биелэхгүй жишээ хайгаарай.", "Look for an example where the statement fails."), "s": ("Хэдэн жишээ хангалтгүй. Ерөнхий шалтгааныг хайгаарай.", "A few examples are not enough. Look for the general reason."), "n": ("Өгүүлбэр биелэх жишээ хайгаарай.", "Look for an example where the statement holds.")}
    return P(f"«{mn[:-1]}» гэсэн өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Write one of the answers “always”, “sometimes”, “never”.",
             SAY[r], [(SAY[k], "example", fb[k]) for k in "asn" if k != r] + [(w, "example", wf)], why, hint, chk)


@CC.kind("reverse", 3, [([(3, 2), (-1, 4), (5, -3), (2, 1)], 2), ([(-2, 5), (4, 1), (3, -2), (-1, -3)], 0), ([(6, -1), (2, 3), (-4, 2), (1, -5)], 1)])
def _(l, k):
    s = add(*l)
    t = sub(s, k_(2, l[k]))
    d = sub(s, t)
    T = lambda h: table(h, [[f"${i+1}$", V(x)] for i, x in enumerate(l)])
    return P("Дрон $(0,\\ 0)$ цэгээс дөрвөн хэсэгтэй маршрутаар нисэх ёстой байв. Нэгж нь км." + T(["Хэсэг", "Шилжилт"]) + f"Нэг хэсгийг яг эсрэг чиглэлд нисэж, бусдыг зөв ниссэн тул ${vc(*t)}$ цэгт буужээ. Эсрэг ниссэн хэсгийн дугаарыг бичээрэй.",
             "A drone was to fly a route of four legs from $(0,\\ 0)$. The unit is one km." + T(["Leg", "Move"]) + f"It flew one leg in exactly the opposite direction and the others correctly, and landed at ${vc(*t)}$. Write the number of the reversed leg.", N(k + 1),
             [(N(j + 1), f"other-leg", WHY["other-leg"]) for j in range(4) if j != k],
             (f"Төлөвлөсөн төгсгөл ${vc(*s)}$. Зөрүү нь ${vc(*s)} - {vc(*t)} = {vc(*d)}$. Нэг хэсгийг эргүүлэхэд нийлбэр тэр векторын хоёр дахинаар багасна, тиймээс хэсэг нь ${vc(*l[k])}$.", f"The planned end point is ${vc(*s)}$. The difference is ${vc(*s)} - {vc(*t)} = {vc(*d)}$. Reversing a leg takes twice that leg from the sum, so the leg is ${vc(*l[k])}$."),
             ("Нэг векторыг эсрэг вектороор нь солиход нийлбэр яаж өөрчлөгдөх вэ?", "How does a sum change when one vector is replaced by its opposite?"),
             ["+".join(f"({-1 if i == k else 1})*{M(x)}" for i, x in enumerate(l)) + f" == {M(t)}"])


# === D: walks along a figure =================================================
D = Part("D", 2, ("Дүрсээр алхах", "Walking along a figure"),
         ("Хэрчим бүрийг өгсөн хоёр вектороор илэрхийлнэ. Сумны эсрэг явбал хасах тэмдэг авна.", "Write each segment through the two given vectors. Going against an arrow gives a minus."),
         ("Координатгүй зураг дээрх векторыг өгсөн хоёр вектороор илэрхийлнэ.", "Write a vector in a picture without coordinates through two given vectors."),
         ("Эхлэх цэгээс төгсөх цэг хүртэл мэдэгдэх хэрчмүүдээр алхаж, алхам бүрийг $\\vec{a}$, $\\vec{b}$-ээр бичээд нэмнэ. Параллель, тэнцүү урттай хэрчмүүд нэг ижил векторыг өгнө.",
          "Walk from the start to the end along known segments, write each step with $\\vec{a}$ and $\\vec{b}$, and add. Parallel segments of equal length give the same vector."))


def solve2(u, v, w):
    """x, y with x u + y v = w."""
    d = Q(u[0] * v[1] - u[1] * v[0])
    return (Q(w[0]) * v[1] - Q(w[1]) * v[0]) / d, (Q(u[0]) * w[1] - Q(u[1]) * w[0]) / d


@D.kind("figure", 1, [((0, 0), (1, 0), (0, 0), (0, 1), (2, 3), (5, 1)), ((0, 0), (1, 1), (1, 2), (0, 3), (2, 1), (6, 3)), ((0, 0), (1, 0), (0, 2), (1, 3), (5, 0), (4, 3))])
def _(a0, a1, b0, b1, p, q):
    a, b, w = sub(a1, a0), sub(b1, b0), sub(q, p)
    x, y = solve2(a, b, w)
    f = lambda i, j: (i + .35 * j, .82 * j)
    pts, segs = {}, []
    for j in range(5):
        pts[f"l{j}"], pts[f"r{j}"] = f(0, j), f(7, j)
        segs.append(seg(f"l{j}", f"r{j}", color="var(--fg-3)"))
    for i in range(8):
        pts[f"d{i}"], pts[f"u{i}"] = f(i, 0), f(i, 4)
        segs.append(seg(f"d{i}", f"u{i}", color="var(--fg-3)"))
    pts |= {"a0": f(*a0), "a1": f(*a1), "b0": f(*b0), "b1": f(*b1), "P": f(*p), "Q": f(*q)}
    obj = segs + garrow(pts, "a0", "a1", size=.24, color="accent") + garrow(pts, "b0", "b1", size=.24, color="accent")
    # letters stand beside the arrows, off the lines of the tiling
    pts |= {"na": f(.5, -.35) if a1[1] == 0 else f(.68, .3), "nb": f(-.3, .5) if (b0, b1) == ((0, 0), (0, 1)) else f(.72, 2.3) if b0 == (0, 2) else f(.36, 2.28)}
    obj += [note("na", "a", color="accent"), note("nb", "b", color="accent")]
    # the first way through the tiling that a careless reader takes: the arrows as if they were the sides
    side = (w[0], w[1]) if (a, b) != ((1, 0), (0, 1)) else (y, x)
    return P(f"Зургийг ижил параллелограммуудаар дүүргэжээ. ${ov('PQ')}$ векторыг зурагт өгсөн ${va}$, ${vb}$ вектороор илэрхийлээрэй.", f"The figure is covered with equal parallelograms. Write ${ov('PQ')}$ in terms of the vectors ${va}$ and ${vb}$ shown in it.", C(x, y),
             [(C(*side), "sides-counted", ("Коэффициентүүд буруу байна. $\\vec{a}$, $\\vec{b}$ сум тус бүр хаанаас хаашаа явж байгааг дахин хараарай.", "The coefficients are wrong. Look again at where each of the arrows $\\vec{a}$ and $\\vec{b}$ goes.")),
              (C(-x, -y), "opposite", ("Энэ нь $\\overrightarrow{QP}$ вектор.", "That is the vector $\\overrightarrow{QP}$.")), (C(x, -y), "sign-b", ("$\\vec{b}$-ийн тэмдэг буруу байна.", "The sign of $\\vec{b}$ is wrong.")), (C(y, x), "mixed")],
             (f"$P$ цэгээс {'сумны дагуу' if x > 0 else 'сумны эсрэг'} ${abs(x)}$ удаа ${va}$, дараа нь {'сумны дагуу' if y > 0 else 'сумны эсрэг'} ${abs(y)}$ удаа ${vb}$ алхвал $Q$ цэгт очно: ${ov('PQ')} = {cb(x, y)}$.",
              f"From $P$ go {times(x)} ${va}$ {'along' if x > 0 else 'against'} the arrow and then {times(y)} ${vb}$ {'along' if y > 0 else 'against'} the arrow to reach $Q$: ${ov('PQ')} = {cb(x, y)}$."),
             ("$P$ цэгээс зөвхөн $\\vec{a}$, $\\vec{b}$ векторын дагуу эсвэл эсрэг алхаж $Q$ цэгт хүрээрэй.", "Get from $P$ to $Q$ by steps along or against $\\vec{a}$ and $\\vec{b}$ only."),
             [f"{S(x)}*{M(a)}+{S(y)}*{M(b)} == {M(q)}-{M(p)}"],
             fig=geo_fig(pts, obj, show="PQ", height=190))


@D.kind("figure", 2, ["AD", "AB", "EF"])
def _(t):
    # in the basis p = AB, q = AF
    L = {"A": (0, 0), "B": (1, 0), "C": (2, 1), "D": (2, 2), "E": (1, 2), "F": (0, 1)}
    x, y = solve2(L["C"], L["E"], sub(L[t[1]], L[t[0]]))
    pts = {c: (2 * math.cos(math.radians(240 + 60 * i)), 2 * math.sin(math.radians(240 + 60 * i))) for i, c in enumerate("ABCDEF")}
    assert all(abs(float(x) * (pts["C"][i] - pts["A"][i]) + float(y) * (pts["E"][i] - pts["A"][i]) - pts[t[1]][i] + pts[t[0]][i]) < 1e-9 for i in (0, 1))
    pt_ = f"{ov('AB')} = \\vec{{m}}$, ${ov('AF')} = \\vec{{n}}"
    m, n = "\\vec{m}", "\\vec{n}"
    base = (f"${pt_}$ гэж авбал ${va} = {cb(2, 1, m, n)}$, ${vb} = {cb(1, 2, m, n)}$. Эндээс ${m} = {cb(Q(2, 3), Q(-1, 3))}$, ${n} = {cb(Q(-1, 3), Q(2, 3))}$.",
            f"Put ${pt_}$. Then ${va} = {cb(2, 1, m, n)}$ and ${vb} = {cb(1, 2, m, n)}$, so ${m} = {cb(Q(2, 3), Q(-1, 3))}$ and ${n} = {cb(Q(-1, 3), Q(2, 3))}$.")
    end = {"AD": f"{ov('AD')} = {cb(2, 2, m, n)} = {cb(x, y)}", "AB": f"{ov('AB')} = {m} = {cb(x, y)}", "EF": f"{ov('EF')} = {cb(-1, -1, m, n)} = {cb(x, y)}"}[t]
    w = {"AD": [(C(1, 1), "parallelogram", ("$ACDE$ параллелограмм биш тул $\\overrightarrow{AC} + \\overrightarrow{AE}$ нь $\\overrightarrow{AD}$ биш.", "$ACDE$ is not a parallelogram, so $\\overrightarrow{AC} + \\overrightarrow{AE}$ is not $\\overrightarrow{AD}$.")),
                (C(Q(1, 2), Q(1, 2)), "midpoint", ("Энэ вектор $CE$ хэрчмийн дундаж цэг хүртэл л хүрнэ.", "This vector only reaches the midpoint of $CE$.")), (C(2, 2), "sides-taken", ("$\\vec{a}$, $\\vec{b}$ нь зургаан өнцөгтийн тал биш, диагональ.", "$\\vec{a}$ and $\\vec{b}$ are diagonals of the hexagon, not sides."))],
         "AB": [(C(Q(-1, 3), Q(2, 3)), "mixed-af", ("Энэ нь $\\overrightarrow{AF}$ вектор.", "That is the vector $\\overrightarrow{AF}$.")), (C(1, -1), "minus", ("$\\vec{a} - \\vec{b} = \\overrightarrow{EC}$. Энэ нь $AB$-тэй параллель биш.", "$\\vec{a} - \\vec{b} = \\overrightarrow{EC}$, and that is not parallel to $AB$.")),
                (C(Q(2, 3), Q(1, 3)), "sign-b", ("$\\vec{b}$-ийн тэмдэг буруу байна.", "The sign of $\\vec{b}$ is wrong."))],
         "EF": [(C(Q(1, 3), Q(1, 3)), "opposite", ("Энэ нь $\\overrightarrow{FE}$ вектор.", "That is the vector $\\overrightarrow{FE}$.")), (C(Q(-2, 3), Q(-2, 3)), "whole-diagonal", ("Энэ нь $\\overrightarrow{DA}$. $EF$ тал түүнээс хоёр дахин богино.", "That is $\\overrightarrow{DA}$. The side $EF$ is half as long.")),
                (C(-1, -1), "sides-taken", ("$\\vec{a}$, $\\vec{b}$ нь зургаан өнцөгтийн тал биш, диагональ.", "$\\vec{a}$ and $\\vec{b}$ are diagonals of the hexagon, not sides."))]}[t]
    return P(f"$ABCDEF$ нь зөв зургаан өнцөгт. Зурагт ${va} = {ov('AC')}$, ${vb} = {ov('AE')}$. ${ov(t)}$ векторыг ${va}$, ${vb}$-ээр илэрхийлээрэй.", f"$ABCDEF$ is a regular hexagon. In the figure ${va} = {ov('AC')}$ and ${vb} = {ov('AE')}$. Write ${ov(t)}$ in terms of ${va}$ and ${vb}$.", C(x, y), w,
             (f"{base[0]} ${end}$.", f"{base[1]} ${end}$."),
             ("Зургаан өнцөгтийн $AB$, $AF$ талыг түр вектороор тэмдэглээд, $\\vec{a}$, $\\vec{b}$-г тэдгээрээр бичээрэй.", "Name the sides $AB$ and $AF$ as vectors for a moment and write $\\vec{a}$ and $\\vec{b}$ with them."),
             [f"{S(x)}*Matrix([2,1])+{S(y)}*Matrix([1,2]) == {M(sub(L[t[1]], L[t[0]]))}"],
             fig=frame(pts, 200, [("A", "C", "a"), ("A", "E", "b")], ["AB", "BC", "CD", "DE", "EF", "FA"], "ABCDEF"))


@D.kind("multi-step", 3, [(Q(1, 2), Q(1, 2), "AC"), (Q(1, 2), Q(1, 2), "AB"), (Q(1, 2), Q(1, 3), "AD")])
def _(m, n, t):
    p, q = (1, m), (n, 1)
    x, y = solve2(p, q, {"AC": (1, 1), "AB": (1, 0), "AD": (0, 1)}[t])
    u, v = (5, 0), (1.5, 3.4)
    f = lambda a, b: (float(a) * u[0] + float(b) * v[0], float(b) * v[1])
    pts = {"A": f(0, 0), "B": f(1, 0), "C": f(1, 1), "D": f(0, 1), "M": f(1, m), "N": f(n, 1)}
    half = n == Q(1, 2)
    cond = ("$M$ нь $BC$ талын, $N$ нь $CD$ талын дундаж цэг.", "$M$ is the midpoint of $BC$ and $N$ is the midpoint of $CD$.") if half else ("$M$ нь $BC$ талын дундаж цэг, $N$ нь $CD$ талыг $DN : NC = 1 : 2$ харьцаагаар хуваана.", "$M$ is the midpoint of $BC$, and $N$ divides $CD$ so that $DN : NC = 1 : 2$.")
    A2 = lambda i, j: cb(i, j, "\\vec{m}", "\\vec{n}")
    w = {"AC": [(C(1, 1, vp, vq), "parallelogram", ("$AMCN$ нь $AC$ диагональтай параллелограмм биш. Талуудыг олоорой.", "$AMCN$ is not a parallelogram with the diagonal $AC$. Find the sides first.")), (C(Q(1, 2), Q(1, 2), vp, vq), "midpoint", ("Энэ вектор $MN$ хэрчмийн дундаж цэгт хүрнэ.", "This vector reaches the midpoint of $MN$.")), (C(1, -1, vp, vq), "difference", ("Энэ нь $\\overrightarrow{NM}$ вектор.", "That is the vector $\\overrightarrow{NM}$."))],
         "AB": [(C(1, Q(-1, 2), vp, vq), "not-divided", ("Энэ нь $\\overrightarrow{AB}$-ийн $\\frac{3}{4}$-тай тэнцүү. Энэ тоонд хуваах үлдсэн.", "That equals $\\frac{3}{4}$ of $\\overrightarrow{AB}$. It still has to be divided by that number.")), (C(y, x, vp, vq), "mixed-ad", ("Энэ нь $\\overrightarrow{AD}$ вектор.", "That is the vector $\\overrightarrow{AD}$.")), (C(x, -y, vp, vq), "sign", ("$\\vec{q}$-ийн тэмдэг буруу байна.", "The sign of $\\vec{q}$ is wrong."))],
         "AD": [(C(Q(-1, 3), 1, vp, vq), "not-divided", ("Энэ нь $\\overrightarrow{AD}$-ийн $\\frac{5}{6}$-тай тэнцүү. Энэ тоонд хуваах үлдсэн.", "That equals $\\frac{5}{6}$ of $\\overrightarrow{AD}$. It still has to be divided by that number.")), (C(y, x, vp, vq), "mixed", ("$\\vec{p}$ ба $\\vec{q}$-ийн коэффициентийг сольжээ.", "The coefficients of $\\vec{p}$ and $\\vec{q}$ are swapped.")), (C(-x, y, vp, vq), "sign", ("$\\vec{p}$-ийн тэмдэг буруу байна.", "The sign of $\\vec{p}$ is wrong."))]}[t]
    mm, nn = "\\vec{m}", "\\vec{n}"
    s1, s2 = f"{vp} = {A2(1, m)}", f"{vq} = {A2(n, 1)}"
    last = {"AC": f"{vp} + {vq} = \\frac{{3}}{{2}}({mm} + {nn}) = \\frac{{3}}{{2}}{ov('AC')}", "AB": f"{vp} - \\frac{{1}}{{2}}{vq} = \\frac{{3}}{{4}}{mm} = \\frac{{3}}{{4}}{ov('AB')}", "AD": f"{vq} - \\frac{{1}}{{3}}{vp} = \\frac{{5}}{{6}}{nn} = \\frac{{5}}{{6}}{ov('AD')}"}[t]
    r = f"{ov(t)} = {cb(x, y, vp, vq)}"
    return P(f"$ABCD$ нь параллелограмм. {cond[0]} ${ov('AM')} = {vp}$, ${ov('AN')} = {vq}$. ${ov(t)}$ векторыг ${vp}$, ${vq}$-ээр илэрхийлээрэй.", f"$ABCD$ is a parallelogram. {cond[1]} ${ov('AM')} = {vp}$ and ${ov('AN')} = {vq}$. Write ${ov(t)}$ in terms of ${vp}$ and ${vq}$.", C(x, y, vp, vq), w,
             (f"${ov('AB')} = {mm}$, ${ov('AD')} = {nn}$ гэвэл ${s1}$, ${s2}$. ${last}$. Эндээс ${r}$.", f"Let ${ov('AB')} = {mm}$ and ${ov('AD')} = {nn}$. Then ${s1}$ and ${s2}$. ${last}$. So ${r}$."),
             ("Эхлээд урвуугаар нь $\\vec{p}$, $\\vec{q}$-г $\\overrightarrow{AB}$, $\\overrightarrow{AD}$ талын вектороор бичээрэй.", "First do the reverse: write $\\vec{p}$ and $\\vec{q}$ with the side vectors $\\overrightarrow{AB}$ and $\\overrightarrow{AD}$."),
             [f"{S(x)}*{M(p)}+{S(y)}*{M(q)} == {M({'AC': (1, 1), 'AB': (1, 0), 'AD': (0, 1)}[t])}"],
             fig=frame(pts, 180, [("A", "M", "p"), ("A", "N", "q")], ["AB", "BC", "CD", "DA"], "ABCDMN"))


@D.kind("figure", 2, [(3, "BC"), (2, "AK"), (4, "MC")])
def _(k, t):
    r = Q(1, k)
    u, v = (6.0, 0.0), (1.3, 3.0)
    f = lambda a, b: (float(a) * u[0] + float(b) * v[0], float(b) * v[1])
    L = {"A": (0, 0), "B": (1, 0), "C": (r, 1), "D": (0, 1), "K": ((1 + r) / 2, Q(1, 2)), "M": (Q(1, 2), 0)}
    x, y = sub(L[t[1]], L[t[0]])
    letters = "ABCD" + {"BC": "", "AK": "K", "MC": "M"}[t]
    extra = {"BC": ("", ""), "AK": ("$K$ нь $BC$ талын дундаж цэг. ", "$K$ is the midpoint of $BC$. "), "MC": ("$M$ нь $AB$ талын дундаж цэг. ", "$M$ is the midpoint of $AB$. ")}[t]
    walk = {"BC": (f"{ov('BC')} = {ov('BA')} + {ov('AD')} + {ov('DC')} = -{va} + {vb} + {cb(r, 0)} = {cb(x, y)}"),
            "AK": (f"{ov('AC')} = {ov('AD')} + {ov('DC')} = {vb} + {cb(r, 0)}$, ${ov('AK')} = \\frac{{1}}{{2}}({ov('AB')} + {ov('AC')}) = {cb(x, y)}"),
            "MC": (f"{ov('MC')} = {ov('MA')} + {ov('AD')} + {ov('DC')} = {cb(Q(-1, 2), 0)} + {vb} + {cb(r, 0)} = {cb(x, y)}")}[t]
    w = {"BC": [(C(1 - r, 1), "sign-a", ("$B$-ээс $A$ руу явахад $-\\vec{a}$ авна.", "Going from $B$ to $A$ gives $-\\vec{a}$.")), (C(-1, 1), "dc-lost", ("Энэ нь $\\overrightarrow{BD}$. $\\overrightarrow{DC}$ алхам үлдсэн.", "That is $\\overrightarrow{BD}$. The step $\\overrightarrow{DC}$ is still missing.")), (C(k - 1, 1), "ratio-inverted", ("$DC$ бол богино суурь: $\\overrightarrow{DC} = \\frac{1}{3}\\vec{a}$.", "$DC$ is the shorter base: $\\overrightarrow{DC} = \\frac{1}{3}\\vec{a}$."))],
         "AK": [(C(1 + r, 1), "not-halved", ("Дундаж цэгийг олохдоо нийлбэрийг хагаслана.", "For a midpoint the sum has to be halved.")), (C(Q(1, 2), Q(1, 2)), "bd-midpoint", ("Энэ вектор $BD$ диагоналийн дундаж цэгт хүрнэ.", "This vector reaches the midpoint of the diagonal $BD$.")), (C(1, Q(1, 2)), "parallelogram", ("$ABCD$-г параллелограмм гэж үзжээ. $DC$ нь $AB$-ээс богино.", "This treats $ABCD$ as a parallelogram, but $DC$ is shorter than $AB$."))],
         "MC": [(C(Q(1, 4), 1), "sign-a", ("$\\overrightarrow{MA}$ нь $\\vec{a}$-гийн эсрэг чиглэлтэй. $\\vec{a}$-гийн коэффициентийн тэмдгийг шалгаарай.", "$\\overrightarrow{MA}$ points against $\\vec{a}$. Check the sign of its coefficient.")), (C(Q(3, 4), 1), "sign-ma", ("$\\overrightarrow{MA}$ алхмыг хасах тэмдэггүй авчээ.", "The step $\\overrightarrow{MA}$ was taken without a minus.")), (C(Q(-1, 2), 1), "dc-lost", ("Энэ нь $\\overrightarrow{MD}$. $\\overrightarrow{DC}$ алхам үлдсэн.", "That is $\\overrightarrow{MD}$. The step $\\overrightarrow{DC}$ is still missing."))]}[t]
    pts = {c: f(*L[c]) for c in letters}
    return P(f"$ABCD$ трапецын $AB$ суурь $DC$ сууриас ${k}$ дахин урт. {extra[0]}${ov('AB')} = {va}$, ${ov('AD')} = {vb}$. ${ov(t)}$ векторыг ${va}$, ${vb}$-ээр илэрхийлээрэй.", f"The base $AB$ of the trapezoid $ABCD$ is ${k}$ times as long as the base $DC$. {extra[1]}${ov('AB')} = {va}$ and ${ov('AD')} = {vb}$. Write ${ov(t)}$ in terms of ${va}$ and ${vb}$.", C(x, y), w,
             (f"${ov('DC')} = {cb(r, 0)}$. ${walk}$.", f"${ov('DC')} = {cb(r, 0)}$. ${walk}$."),
             ("Сууриуд параллель тул $\\overrightarrow{DC}$-г $\\vec{a}$-гаар бичээд, мэдэгдэх талуудаар алхаарай.", "The bases are parallel, so write $\\overrightarrow{DC}$ with $\\vec{a}$ and walk along the known sides."),
             [f"{M(L[t[1]])}-{M(L[t[0]])} == {M((x, y))}", f"Eq({k}*{S(r)}, 1)"],
             fig=frame(pts, 165, [("A", "B", "a"), ("A", "D", "b")], ["BC", "CD"] , letters))


@D.kind("multi-step", 2, [((5, 1), (4, -6), (-1, 4), "DE"), ((6, -1), (1, -7), (1, 4), "CF"), ((4, 2), (3, -5), (-1, 3), "FC")])
def _(u, ce, bc, t):
    pts = {"A": (0, 0), "B": u, "C": add(u, bc), "D": bc}
    pts["E"] = add(pts["C"], ce)
    pts["F"] = sub(pts["E"], u)
    r = sub(pts[t[1]], pts[t[0]])
    ab = ov("AB")
    s = {"DE": f"{ov('DE')} = {ov('DC')} + {ov('CE')} = {ab} + {ov('CE')} = {vc(*u)} + {vc(*ce)}", "CF": f"{ov('CF')} = {ov('CE')} + {ov('EF')} = {ov('CE')} - {ab} = {vc(*ce)} - {vc(*u)}", "FC": f"{ov('FC')} = {ov('FE')} + {ov('EC')} = {ab} - {ov('CE')} = {vc(*u)} - {vc(*ce)}"}[t]
    w = {"DE": [(V(sub(ce, u)), "side-sign", ("$\\overrightarrow{DC}$ нь $\\overrightarrow{AB}$-тэй ижил чиглэлтэй. Нэмэх хэрэгтэй.", "$\\overrightarrow{DC}$ has the same direction as $\\overrightarrow{AB}$, so it is added."))],
         "CF": [(V(add(ce, u)), "side-sign", ("$\\overrightarrow{EF}$ нь $\\overrightarrow{AB}$-ийн эсрэг вектор. Хасах хэрэгтэй.", "$\\overrightarrow{EF}$ is opposite to $\\overrightarrow{AB}$, so it is subtracted."))],
         "FC": [(V(add(ce, u)), "side-sign", ("$\\overrightarrow{EC}$ нь $\\overrightarrow{CE}$-ийн эсрэг вектор.", "$\\overrightarrow{EC}$ is opposite to $\\overrightarrow{CE}$."))]}[t]
    return P(f"Зурагт $ABCD$ ба $ABEF$ нь нийтлэг $AB$ талтай хоёр параллелограмм. ${ab} = {vc(*u)}$, ${ov('CE')} = {vc(*ce)}$. ${ov(t)}$ векторыг координатаар бичээрэй.", f"In the figure $ABCD$ and $ABEF$ are two parallelograms with the common side $AB$. ${ab} = {vc(*u)}$ and ${ov('CE')} = {vc(*ce)}$. Write ${ov(t)}$ with its components.", V(r),
             [*w, (V(ce), "one-step", ("Энэ нь $\\overrightarrow{DF}$ вектор. $AB$ талтай тэнцүү алхам дутуу.", "That is the vector $\\overrightarrow{DF}$. A step equal to the side $AB$ is missing.") if t != "FC" else ("Энэ нь $\\overrightarrow{CE}$ вектор.", "That is the vector $\\overrightarrow{CE}$.")), (V(k_(-1, r)), "opposite"), (V((r[1], r[0])), "swapped")],
             (f"${s} = {vc(*r)}$.", f"${s} = {vc(*r)}$."),
             ("Хоёр параллелограммд $AB$-тэй тэнцүү вектор бүрийг олоорой.", "Find every vector in the two parallelograms that is equal to $\\overrightarrow{AB}$."),
             [f"{M(pts[t[1]])}-{M(pts[t[0]])} == {M(r)}", f"{M(pts['F'])}-{M(pts['A'])} == {M(pts['E'])}-{M(pts['B'])}", f"{M(pts['E'])}-{M(pts['C'])} == {M(ce)}"],
             fig=frame(pts, 190, (), ["AB", "BC", "CD", "DA", "BE", "EF", "FA"], "ABCDEF"))


# === E: midpoints, medians, centres ==========================================
E_ = Part("E", 2, ("Дундаж цэг, медиан, төв", "Midpoints, medians and centres"),
          ("Дундаж цэг хүртэлх вектор нь хоёр векторын дундаж. Тэгш хэмтэй векторуудын нийлбэрийг бодохгүйгээр мэдэж болно.", "The vector to a midpoint is the average of two vectors. A symmetric sum can be seen without calculating."),
          ("Дундаж цэг, медиан, медиануудын огтлолцлын цэг, дундаж байрлалыг вектороор олно.", "Find midpoints, medians, centroids and average positions with vectors."),
          ("$M$ нь $BC$-ийн дундаж цэг бол $\\overrightarrow{AM} = \\frac{1}{2}(\\overrightarrow{AB} + \\overrightarrow{AC})$. Медиануудын огтлолцлын цэг $G$-ийн хувьд $\\overrightarrow{AG} = \\frac{2}{3}\\overrightarrow{AM} = \\frac{1}{3}(\\overrightarrow{AB} + \\overrightarrow{AC})$.",
           "If $M$ is the midpoint of $BC$, then $\\overrightarrow{AM} = \\frac{1}{2}(\\overrightarrow{AB} + \\overrightarrow{AC})$. For the centroid $G$, where the medians meet, $\\overrightarrow{AG} = \\frac{2}{3}\\overrightarrow{AM} = \\frac{1}{3}(\\overrightarrow{AB} + \\overrightarrow{AC})$."))


@E_.kind("reverse", 2, [("AB", (6, -2), "M", (5, 2)), ("AB", (7, 1), "G", (3, 2)), ("AC", (-1, 6), "G", (2, 3))])
def _(s, u, g, w):
    k = 2 if g == "M" else 3
    r = sub(k_(k, w), u)
    o = "AC" if s == "AB" else "AB"
    pts = {"A": (0, 0), s[1]: u, o[1]: r}
    pts["M"] = k_(Q(1, 2), add(u, r))
    pts["G"] = k_(Q(1, 3), add(u, r))
    if g == "M":
        c = ("$M$ нь $BC$ талын дундаж цэг.", "$M$ is the midpoint of $BC$.")
    else:
        c = ("$G$ нь медиануудын огтлолцлын цэг.", "$G$ is the centroid, the point where the medians meet.")
        pts.pop("M")
    ks = {2: "\\frac{1}{2}", 3: "\\frac{1}{3}"}[k]
    wr = [(V(sub(u, k_(k, w))), "opposite", ("Хасах дарааллыг сольжээ.", "The subtraction was done the wrong way round.")), (V(sub(w, u)), "factor-lost", (f"${ov('A' + g)}$-г ${k}$ дахин аваагүй байна.", f"${ov('A' + g)}$ was not multiplied by ${k}$.")),
          (V(sub(k_(5 - k, w), u)), "wrong-factor", (("$\\overrightarrow{AM}$ нь хоёр векторын дундаж тул $3$ биш, $2$ дахин авна.", "$\\overrightarrow{AM}$ is the average of two vectors, so multiply by $2$, not by $3$.") if k == 2 else ("$G$ бол талын дундаж цэг биш, медиануудын огтлолцлын цэг тул $2$ биш, $3$ дахин авна.", "$G$ is the centroid, not the midpoint of a side, so multiply by $3$, not by $2$."))),
          (V(add(k_(k, w), u)), "added", (f"${ov(s)}$ векторыг хасахын оронд нэмжээ.", f"${ov(s)}$ was added instead of subtracted."))]
    return P(f"$ABC$ гурвалжинд ${ov(s)} = {vc(*u)}$, ${ov('A' + g)} = {vc(*w)}$. {c[0]} ${ov(o)}$ векторыг координатаар бичээрэй.", f"In triangle $ABC$, ${ov(s)} = {vc(*u)}$ and ${ov('A' + g)} = {vc(*w)}$. {c[1]} Write ${ov(o)}$ with its components.", V(r), wr,
             (f"${ov('A' + g)} = {ks}({ov('AB')} + {ov('AC')})$ тул ${ov(o)} = {k}{ov('A' + g)} - {ov(s)} = {vc(*k_(k, w))} - {vc(*u)} = {vc(*r)}$.", f"${ov('A' + g)} = {ks}({ov('AB')} + {ov('AC')})$, so ${ov(o)} = {k}{ov('A' + g)} - {ov(s)} = {vc(*k_(k, w))} - {vc(*u)} = {vc(*r)}$."),
             (f"${ov('A' + g)}$-г ${ov('AB')}$, ${ov('AC')}$-ээр бичсэн томьёоноос үл мэдэгдэх векторыг олоорой.", f"Write ${ov('A' + g)}$ with ${ov('AB')}$ and ${ov('AC')}$, and solve for the unknown vector."),
             [f"({M(u)}+{M(r)})/{k} == {M(w)}"], fig=frame(pts, 180, [("A", g, None)], ["AB", "BC", "CA"], "ABC" + g))


@E_.kind("multi-step", 2, [((8, 2), (6, 2), (1, 5), 0), ((9, -1), (3, 3), (2, 4), 0), ((9, 2), (5, -2), (1, 6), 1)])
def _(ab, dc, d, rev):
    pts = {"A": (0, 0), "B": ab, "D": d, "C": add(d, dc)}
    pts["M"], pts["N"] = k_(Q(1, 2), d), k_(Q(1, 2), add(pts["B"], pts["C"]))
    r = sub(pts["N"], pts["M"])
    g, name = (k_(-1, dc), "CD") if rev else (dc, "DC")
    sm = add(ab, dc)
    return P(f"$ABCD$ дөрвөн өнцөгтийн $AD$ талын дундаж цэг $M$, $BC$ талын дундаж цэг $N$. ${ov('AB')} = {vc(*ab)}$, ${ov(name)} = {vc(*g)}$. ${ov('MN')}$ векторыг координатаар бичээрэй.", f"In the quadrilateral $ABCD$ the midpoint of $AD$ is $M$ and the midpoint of $BC$ is $N$. ${ov('AB')} = {vc(*ab)}$ and ${ov(name)} = {vc(*g)}$. Write ${ov('MN')}$ with its components.", V(r),
             [(V(sm), "not-halved", ("Хоёр векторыг нэмсэн боловч хагаслаагүй байна.", "The two vectors were added but not halved.")), (V(k_(Q(1, 2), sub(ab, dc))), "direction", ("$DC$ талын чиглэлийг анхаараарай. $\\overrightarrow{MN}$ хоёр удаа алхахад $\\overrightarrow{AB}$ ба $\\overrightarrow{DC}$ нэмэгдэнэ.", "Mind the direction of the side $DC$. Two walks from $M$ to $N$ add up $\\overrightarrow{AB}$ and $\\overrightarrow{DC}$.")),
              (V(k_(-1, r)), "opposite"), (V((r[1], r[0])), "swapped")],
             ((f"${ov('DC')} = {vc(*dc)}$. " if rev else "") + f"${ov('MN')} = {ov('MA')} + {ov('AB')} + {ov('BN')}$ ба ${ov('MN')} = {ov('MD')} + {ov('DC')} + {ov('CN')}$. Нэмэхэд ${ov('MA')} + {ov('MD')}$ ба ${ov('BN')} + {ov('CN')}$ тэг болно. Иймд ${ov('MN')} = \\frac{{1}}{{2}}({ov('AB')} + {ov('DC')}) = \\frac{{1}}{{2}}{vc(*sm)} = {vc(*r)}$.",
              (f"${ov('DC')} = {vc(*dc)}$. " if rev else "") + f"${ov('MN')} = {ov('MA')} + {ov('AB')} + {ov('BN')}$ and ${ov('MN')} = {ov('MD')} + {ov('DC')} + {ov('CN')}$. When these are added, ${ov('MA')} + {ov('MD')}$ and ${ov('BN')} + {ov('CN')}$ are zero. So ${ov('MN')} = \\frac{{1}}{{2}}({ov('AB')} + {ov('DC')}) = \\frac{{1}}{{2}}{vc(*sm)} = {vc(*r)}$."),
             ("$M$-ээс $N$ рүү хоёр замаар алхаарай: $A$, $B$ оройгоор ба $D$, $C$ оройгоор. Дараа нь хоёр тэнцэтгэлийг нэмээрэй.", "Walk from $M$ to $N$ in two ways, past $A$ and $B$ and past $D$ and $C$. Then add the two equalities."),
             [f"({M(pts['B'])}+{M(pts['C'])})/2-({M(pts['A'])}+{M(pts['D'])})/2 == {M(r)}", f"{M(pts['C'])}-{M(pts['D'])} == {M(dc)}"],
             fig=frame(pts, 185, [("M", "N", None)], ["AB", "BC", "CD", "DA"], "ABCDMN"))


@E_.kind("figure", 2, [((-4, 1), (0, 4), (4, 2)), ((-3, -2), (-1, 3), (4, 1)), ((5, 0), (2, -4), (-4, -1))])
def _(k, l, m):
    r = add(sub(k, l), m)
    A0 = (0, 0)  # any vertex will do: rebuild the quadrilateral and test the fourth midpoint
    B0 = sub(k_(2, k), A0)
    C0 = sub(k_(2, l), B0)
    D0 = sub(k_(2, m), C0)
    mean = k_(Q(1, 3), add(k, l, m))
    return P("$ABCD$ дөрвөн өнцөгтийн $AB$, $BC$, $CD$ талын дундаж цэгүүд нь дарааллаараа $K$, $L$, $M$. Зурагт зөвхөн эдгээр цэгийг өгчээ. $DA$ талын дундаж цэгийн координатыг олоорой.",
             "The midpoints of the sides $AB$, $BC$ and $CD$ of the quadrilateral $ABCD$ are $K$, $L$ and $M$, in this order. The figure shows only these points. Find the coordinates of the midpoint of the side $DA$.", V(r),
             [(V(add(sub(l, k), m)), "wrong-order", ("Энэ цэг $K$-гийн эсрэг оройд байна. Хайж буй цэг $L$-ийн эсрэг оройд байх ёстой.", "This point is opposite $K$. The point wanted must be opposite $L$.")), (V(add(k, sub(l, m))), "wrong-order2", ("Энэ цэг $M$-ийн эсрэг оройд байна. Хайж буй цэг $L$-ийн эсрэг оройд байх ёстой.", "This point is opposite $M$. The point wanted must be opposite $L$.")),
              (V(add(k, m)), "l-ignored", ("$L$ цэгийг ашиглаагүй байна.", "The point $L$ was not used.")), (V(mean), "mean", ("Гурван цэгийн дундаж нь дөрөв дэх дундаж цэг биш.", "The average of the three points is not the fourth midpoint."))],
             (f"Дөрөв дэх дундаж цэгийг $N$ гэе. ${ov('KL')} = \\frac{{1}}{{2}}{ov('AC')} = {ov('NM')}$ тул $KLMN$ нь параллелограмм. $N = K - L + M = {vc(*r)}$.", f"Call the fourth midpoint $N$. ${ov('KL')} = \\frac{{1}}{{2}}{ov('AC')} = {ov('NM')}$, so $KLMN$ is a parallelogram. $N = K - L + M = {vc(*r)}$."),
             ("$\\overrightarrow{KL}$-ийг $\\overrightarrow{AC}$ диагоналиар илэрхийлээрэй. Нөгөө талын хоёр дундаж цэгт юу ажиглагдах вэ?", "Write $\\overrightarrow{KL}$ with the diagonal $\\overrightarrow{AC}$. What happens on the other side of the diagonal?"),
             [f"({M(D0)}+{M(A0)})/2 == {M(r)}", f"({M(B0)}+{M(C0)})/2 == {M(l)}", f"({M(C0)}+{M(D0)})/2 == {M(m)}"],
             fig=plane(x=(-6, 6), y=(-6, 6), points=[(*k, "K"), (*l, "L"), (*m, "M")]))


@E_.kind("modelling", 2, [(4, (3, 5), (8, -4)), (5, (-2, 6), (10, 15)), (3, (4, -1), (-9, 6))])
def _(n, g, v):
    d = k_(Q(1, n), v)
    r = add(g, d)
    w = {3: ("Гурван", "three", "гуравт"), 4: ("Дөрвөн", "four", "дөрөвт"), 5: ("Таван", "five", "тавд")}[n]
    return P(f"{w[0]} дроны байрлалын дундаж цэг ${vc(*g)}$. Дундаж цэгийн координат нь дронуудын координатын дундаж. Нэг дрон ${vc(*v)}$ вектороор шилжиж, бусад нь хөдөлсөнгүй. Шинэ дундаж цэгийн координатыг олоорой.",
             f"The mean position of {w[1]} drones is ${vc(*g)}$: its coordinates are the means of the drones' coordinates. One drone moves by the vector ${vc(*v)}$ and the others stay. Find the coordinates of the new mean position.", V(r),
             [(V(add(g, v)), "whole-move", (f"Зөвхөн нэг дрон хөдөлсөн. Дундаж ${n}$ дахин бага вектороор шилжинэ.", f"Only one drone moved. The mean moves by a vector ${n}$ times shorter.")), (V(sub(g, d)), "backwards", ("Дундаж цэг хөдөлсөн дронтой ижил чиглэлд шилжинэ.", "The mean position moves in the same direction as the drone.")),
              (V(d), "shift-only", ("Энэ нь дундаж цэгийн шилжилтийн вектор, шинэ байрлал биш.", "That is the vector by which the mean moves, not its new position.")), (V(k_(Q(1, n), add(g, v))), "all-divided", (f"Зөвхөн шилжилтийг {w[2]} хуваана. Өмнөх дундаж хэвээр.", f"Only the move is divided by {w[1]}. The old mean is kept as it is."))],
             (f"Координатуудын нийлбэр ${vc(*v)}$ вектороор өөрчлөгдөнө. Дундаж нь ${ex(Q(1, n))}{vc(*v)} = {vc(*d)}$ вектороор шилжиж, ${vc(*g)} + {vc(*d)} = {vc(*r)}$ болно.", f"The sum of the coordinates changes by ${vc(*v)}$. The mean moves by ${ex(Q(1, n))}{vc(*v)} = {vc(*d)}$ to ${vc(*g)} + {vc(*d)} = {vc(*r)}$."),
             ("Дрон тус бүрийн байрлал мэдэгдэхгүй ч хамаагүй. Бүх байрлалын нийлбэр яаж өөрчлөгдсөн бэ?", "The single positions are not needed. How has the sum of all the positions changed?"),
             [f"({n}*{M(g)}+{M(v)})/{n} == {M(r)}"])


@E_.kind("figure", 3, [(5, 3, 1), (6, 6, 1), (7, 3, -1)])
def _(n, k, s):
    nms = "ABCDEFG"[:n]
    r = k - s
    e = f"{k}{ov('OA')}" + "".join(f" {'+' if s > 0 else '-'} {ov('O' + c)}" for c in nms[1:])
    pts = {"O": (0, 0), **{c: (2 * math.cos(math.radians(90 + 360 * i / n)), 2 * math.sin(math.radians(90 + 360 * i / n))) for i, c in enumerate(nms)}}
    w = {5: ("таван", "pentagon"), 6: ("зургаан", "hexagon"), 7: ("долоон", "heptagon")}[n]
    return P(f"$O$ нь зөв {w[0]} өнцөгтийн төв, ${ov('OA')} = {va}$. ${e}$ илэрхийллийг ${va}$-гаар бичээрэй.", f"$O$ is the centre of a regular {w[1]} and ${ov('OA')} = {va}$. Write ${e}$ in terms of ${va}$.", C(r, 0),
             [(C(k, 0), "rest-zero", (f"Тэг болдог нь төвөөс татсан бүх {w[0]} векторын нийлбэр. ${ov('OA')}$ векторыг авбал үлдсэн нь тэг биш.", f"The sum of all the vectors from $O$ is zero. Without ${ov('OA')}$ the rest is not zero.")),
              (C(k + s, 0), "rest-sign", (f"Үлдсэн векторуудын нийлбэр ${va}$ биш, $-{va}$.", f"The rest of the vectors add up to $-{va}$, not to ${va}$.")), (C(k + s * (n - 1), 0), "all-same", ("Урт нь тэнцүү ч эдгээр вектор өөр өөр чиглэлтэй.", "These vectors have equal lengths but different directions.")), ("$\\vec{0}$", "all-zero", (f"${ov('OA')}$ бусдаасаа өөр коэффициенттэй тул нийлбэр тэг биш.", f"${ov('OA')}$ has a different coefficient from the others, so the sum is not zero."))],
             (f"Олон өнцөгтийг төвийг нь тойруулан нэг оройгоор эргүүлэхэд төвөөс оройнууд руу татсан векторуудын нийлбэр өөрчлөгдөхгүй. Эргүүлэхэд өөрчлөгддөггүй вектор нь зөвхөн $\\vec{{0}}$. Иймд ${ov('OA')}$-аас бусад векторын нийлбэр $-{va}$, илэрхийлэл нь ${cb(k, 0)} {'-' if s > 0 else '+'} {va} = {cb(r, 0)}$.",
              f"Turning the polygon about its centre by one vertex does not change the sum of the vectors from the centre to the vertices. Only $\\vec{{0}}$ stays the same when turned. So the vectors other than ${ov('OA')}$ add up to $-{va}$, and the expression is ${cb(k, 0)} {'-' if s > 0 else '+'} {va} = {cb(r, 0)}$."),
             ("Төвөөс бүх орой руу татсан векторуудын нийлбэрийг тэгш хэмээр олоорой.", "Use symmetry to find the sum of the vectors from the centre to all the vertices."),
             [f"Abs(N({k}*exp(0)+({s})*({'+'.join(f'exp(2*pi*I*{i}/{n})' for i in range(1, n))})-({r}))) < 10**(-9)"],
             fig=frame(pts, 200, [("O", c, None) for c in nms], [nms[i] + nms[(i + 1) % n] for i in range(n)], "O" + nms))


@E_.kind("multi-step", 3, [((6, 3), (-6, 6)), ((3, 9), (-9, 0)), ((9, 0), (-3, 6))])
def _(p, q):
    r = k_(Q(2, 3), sub(p, q))
    B_ = r
    C_ = sub(k_(2, p), r)
    G = k_(Q(2, 3), p)
    pts = {"A": (0, 0), "B": B_, "C": C_, "M": p, "N": k_(Q(1, 2), C_), "G": G}
    assert sub(pts["N"], B_) == q
    return P(f"$ABC$ гурвалжны $AM$ ба $BN$ медиан $G$ цэгт огтлолцоно. ${ov('AM')} = {vc(*p)}$, ${ov('BN')} = {vc(*q)}$. ${ov('AB')}$ векторыг координатаар бичээрэй.", f"The medians $AM$ and $BN$ of triangle $ABC$ meet at $G$. ${ov('AM')} = {vc(*p)}$ and ${ov('BN')} = {vc(*q)}$. Write ${ov('AB')}$ with its components.", V(r),
             [(V(k_(Q(2, 3), add(p, q))), "gb-sign", ("$\\overrightarrow{GB}$ нь $\\overrightarrow{BN}$-ийн эсрэг чиглэлтэй тул хасна.", "$\\overrightarrow{GB}$ points against $\\overrightarrow{BN}$, so it is subtracted.")), (V(sub(p, q)), "whole-medians", ("$G$ цэг медиануудыг бүтнээр нь биш, оройгоос тооцоход $2 : 1$ харьцаагаар хуваана.", "The walk uses only parts of the medians: $G$ divides each in the ratio $2 : 1$ from the vertex.")),
              (V(k_(Q(1, 3), sub(p, q))), "short-part", ("Оройгоос $G$ хүртэлх хэсэг нь медианы $\\frac{1}{3}$ биш, $\\frac{2}{3}$.", "The part from a vertex to $G$ is $\\frac{2}{3}$ of the median, not $\\frac{1}{3}$.")), (V(k_(-1, r)), "opposite")],
             (f"${ov('AG')} = \\frac{{2}}{{3}}{ov('AM')} = {vc(*k_(Q(2, 3), p))}$, ${ov('BG')} = \\frac{{2}}{{3}}{ov('BN')} = {vc(*k_(Q(2, 3), q))}$. ${ov('AB')} = {ov('AG')} - {ov('BG')} = {vc(*r)}$.", f"${ov('AG')} = \\frac{{2}}{{3}}{ov('AM')} = {vc(*k_(Q(2, 3), p))}$ and ${ov('BG')} = \\frac{{2}}{{3}}{ov('BN')} = {vc(*k_(Q(2, 3), q))}$. ${ov('AB')} = {ov('AG')} - {ov('BG')} = {vc(*r)}$."),
             ("$A$-аас $B$ рүү $G$ цэгээр дайрч алхаарай.", "Walk from $A$ to $B$ through $G$."),
             [f"({M(B_)}+{M(C_)})/2 == {M(p)}", f"{M(C_)}/2-{M(B_)} == {M(q)}"],
             fig=frame(pts, 200, [("A", "M", None), ("B", "N", None)], ["AB", "BC", "CA"], "ABCMNG"))


# === F: the section formula ==================================================
F_ = Part("F", 2, ("Хэрчмийг харьцаагаар хуваах", "Dividing a segment in a ratio"),
          ("$P$ цэг $A$, $B$ үзүүрийн жинлэсэн дундаж. Ойр байгаа үзүүр их жин авна.", "$P$ is a weighted average of the endpoints $A$ and $B$. The nearer endpoint has the greater weight."),
          ("Хуваах томьёог урагш, буцаад, олон цэгтэй бодлогод хэрэглэнэ.", "Use the section formula forwards, backwards and with several points."),
          ("$AP : PB = m : n$ бол $P = \\frac{nA + mB}{m + n}$, өөрөөр хэлбэл $\\overrightarrow{OP} = \\frac{n}{m + n}\\overrightarrow{OA} + \\frac{m}{m + n}\\overrightarrow{OB}$. $P$ цэг $AB$ шулуун дээр орших дурын тохиолдолд коэффициентүүдийн нийлбэр $1$.",
           "If $AP : PB = m : n$, then $P = \\frac{nA + mB}{m + n}$, that is, $\\overrightarrow{OP} = \\frac{n}{m + n}\\overrightarrow{OA} + \\frac{m}{m + n}\\overrightarrow{OB}$. Whenever $P$ is on the line $AB$, the coefficients add up to $1$."))


@F_.kind("figure", 2, [(1, 3, 4), (2, 5, 1), (1, 5, 6)])
def _(a, b, p):
    t = Q(p - a, b - a)
    r = (1 - t, t)
    w = 1.5  # one part of the line; the letters stand under it
    pts = {"O": (3.2 * w, 3), "l": (0, 0), "r": (7 * w, 0), "A": (a * w, 0), "B": (b * w, 0), "P": (p * w, 0)}
    ticks = [seg("l", "r")]
    for i in range(1, 7):
        pts[f"t{i}"], pts[f"s{i}"] = (i * w, -.13), (i * w, .13)
        ticks.append(seg(f"t{i}", f"s{i}"))
    fig = geo_fig(pts, [*ticks, *garrow(pts, "O", "A", size=.35, color="accent"), *garrow(pts, "O", "B", size=.35, color="accent")], show="OABP", height=170)
    st = f"{ov('AP')} = {ex(t)}{ov('AB')}"
    return P(f"Зурагт $A$, $B$, $P$ цэг нэг шулуун дээр байна. Шулуун дээрх зураасууд ижил зайтай. ${ov('OP')} = x{ov('OA')} + y{ov('OB')}$ байх $(x,\\ y)$ хосыг олоорой.", f"In the figure the points $A$, $B$ and $P$ lie on one line, with marks at equal distances. Find the pair $(x,\\ y)$ for which ${ov('OP')} = x{ov('OA')} + y{ov('OB')}$.", V(r),
             [(V(r[::-1]), "crossed", ("Хоёр коэффициентийн байрыг сольжээ. $P$ аль цэгт ойр байгааг хараарай.", "The two coefficients are swapped. Look which of the points is nearer to $P$.")), (V((1, t)), "ab-for-ob", (f"Энэ нь ${ov('OP')} = {ov('OA')} + {ov('AP')}$ алхам дээр зогсжээ. ${ov('AB')}$-ийн оронд ${ov('OB')} - {ov('OA')}$ тавиарай.", f"This stops at ${ov('OP')} = {ov('OA')} + {ov('AP')}$. Replace ${ov('AB')}$ by ${ov('OB')} - {ov('OA')}$.")),
              (V((abs(r[0]), abs(r[1]))), "sign", ("$P$ нь $AB$ хэрчмийн гадна байгаа тул нэг коэффициент сөрөг.", "$P$ is outside the segment $AB$, so one of the coefficients is negative.")), (V((Q(1, 2), Q(1, 2))), "midpoint", ("Энэ нь $AB$ хэрчмийн дундаж цэг.", "That is the midpoint of $AB$."))],
             (f"${st}$ тул ${ov('OP')} = {ov('OA')} + {ov('AP')} = {ov('OA')} + {ex(t) if t > 0 else '(' + ex(t) + ')'}({ov('OB')} - {ov('OA')}) = {cb(r[0], r[1], ov('OA'), ov('OB'))}$." if t > 0 else f"${st}$ тул ${ov('OP')} = {ov('OA')} + {ov('AP')} = {ov('OA')} - {ex(-t)}({ov('OB')} - {ov('OA')}) = {cb(r[0], r[1], ov('OA'), ov('OB'))}$.",
              f"${st}$, so ${ov('OP')} = {ov('OA')} + {ov('AP')} = {ov('OA')} + {ex(t)}({ov('OB')} - {ov('OA')}) = {cb(r[0], r[1], ov('OA'), ov('OB'))}$." if t > 0 else f"${st}$, so ${ov('OP')} = {ov('OA')} + {ov('AP')} = {ov('OA')} - {ex(-t)}({ov('OB')} - {ov('OA')}) = {cb(r[0], r[1], ov('OA'), ov('OB'))}$."),
             ("$\\overrightarrow{AP}$ нь $\\overrightarrow{AB}$-ийг ямар тоогоор үржүүлсэн вектор вэ?", "By what number must $\\overrightarrow{AB}$ be multiplied to give $\\overrightarrow{AP}$?"),
             [f"{S(r[0])}*{M(sub((a, 0), (3, 2)))}+{S(r[1])}*{M(sub((b, 0), (3, 2)))} == {M(sub((p, 0), (3, 2)))}"], fig=fig)


@F_.kind("reverse", 2, [(2, 5, 7), (3, 5, 8), (5, 4, 9)])
def _(x, y, s):
    shown = cb(Q(x, s), Q(y, s), ov('OA'), ov('OB'))
    st = f"{ov('OP')} = {shown}" if s != 9 else f"9{ov('OP')} = {cb(x, y, ov('OA'), ov('OB'))}"
    return P(f"$P$ цэг $AB$ хэрчим дээр оршино, ${st}$. $AP : PB$ харьцааг хялбар хэлбэрээр бичээрэй.", f"The point $P$ is on the segment $AB$ and ${st}$. Write the ratio $AP : PB$ in simplest form.", ratio(y, x),
             [(ratio(x, y), "crossed", ("$A$ цэгийн жинд түүний эсрэг талын $PB$ хэсэг харгалзана.", "The weights cross: the weight of $A$ goes with the part $PB$.")), (ratio(y, s), "part-of-whole", ("Энэ нь $AP : AB$ харьцаа.", "That is the ratio $AP : AB$.")), (ratio(x, s), "part-of-whole2", ("Энэ нь $PB : AB$ харьцаа.", "That is the ratio $PB : AB$."))],
             (f"${ov('AP')} = {ov('OP')} - {ov('OA')} = {F2(y, s)}({ov('OB')} - {ov('OA')}) = {F2(y, s)}{ov('AB')}$. Тэгвэл ${ov('PB')} = {F2(x, s)}{ov('AB')}$, харьцаа нь $AP : PB = {y} : {x}$.", f"${ov('AP')} = {ov('OP')} - {ov('OA')} = {F2(y, s)}({ov('OB')} - {ov('OA')}) = {F2(y, s)}{ov('AB')}$. Then ${ov('PB')} = {F2(x, s)}{ov('AB')}$, and the ratio is $AP : PB = {y} : {x}$."),
             ("$\\overrightarrow{OP} - \\overrightarrow{OA}$ ялгаврыг $\\overrightarrow{AB}$-ээр бичээд үзээрэй.", "Write the difference $\\overrightarrow{OP} - \\overrightarrow{OA}$ with $\\overrightarrow{AB}$."),
             [f"Eq({S(Q(y, s))}/(1-{S(Q(y, s))}), {S(Q(y, x))})", f"Eq({x}+{y}, {s})"])


def F2(a, b):
    return ex(Q(a, b))


@F_.kind("figure", 2, [((-4, 3), (6, -1), "y"), ((-5, 6), (4, -2), "x"), ((5, -3), (-1, 5), "y")])
def _(a, b, ax):
    i = 0 if ax == "y" else 1
    m, n = abs(a[i]), abs(b[i])
    t = Q(m, m + n)
    p = add(a, k_(t, sub(b, a)))
    o1, o2 = abs(a[1 - i]), abs(b[1 - i])
    s1 = ("", "") if f"${m} : {n}$" == ratio(m, n) else (f", хялбарчилбал {ratio(m, n)}", f", which is {ratio(m, n)} in simplest form")
    c = ("хэвтээ", "horizontal") if ax == "y" else ("босоо", "vertical")
    return P(f"Зурагт $AB$ хэрчмийг өгчээ. ${ax}$ тэнхлэг энэ хэрчмийг $P$ цэгт огтолно. $AP : PB$ харьцааг хялбар хэлбэрээр бичээрэй.", f"The figure shows the segment $AB$. The ${ax}$-axis cuts it at the point $P$. Write the ratio $AP : PB$ in simplest form.", ratio(m, n),
             [(ratio(n, m), "crossed", ("Энэ нь $PB : AP$ харьцаа.", "That is the ratio $PB : AP$.")), (ratio(o1, o2), "wrong-axis", (f"Нөгөө тэнхлэг хүртэлх зайг авчээ. ${ax}$ тэнхлэг хүртэлх зайгаар харьцуулна.", f"These are the distances to the other axis. Compare the distances to the ${ax}$-axis.")),
              (ratio(m, m + n), "part-of-whole", ("Энэ нь $AP : AB$ харьцаа.", "That is the ratio $AP : AB$.")), (ratio(1, 1), "middle", ("$P$ нь дундаж цэг биш.", "$P$ is not the midpoint."))],
             (f"$A$ нь ${ax}$ тэнхлэгээс ${m}$, $B$ нь нөгөө талд ${n}$ нэгж зайд байна. ${ov('AP')}$ ба ${ov('PB')}$-ийн {c[0]} координатын харьцаа ${m} : {n}${s1[0]}.", f"$A$ is ${m}$ units from the ${ax}$-axis and $B$ is ${n}$ unit{"" if n == 1 else "s"} from it on the other side. The {c[1]} components of ${ov('AP')}$ and ${ov('PB')}$ are in the ratio ${m} : {n}${s1[1]}."),
             (f"$P$ цэгийг олох шаардлагагүй. ${ov('AP')}$, ${ov('PB')}$ параллель тул нэг координатыг нь харьцуулахад хангалттай.", f"There is no need to find $P$. ${ov('AP')}$ and ${ov('PB')}$ are parallel, so comparing one component is enough."),
             [f"{n}*({M(p)}-{M(a)}) == {m}*({M(b)}-{M(p)})", f"Eq({S(p[i])}, 0)"],
             fig=plane(x=(-6, 7), y=(-4, 7), paths=[[a, b]], points=[(*a, "A"), (*b, "B")]))


@F_.kind("find-the-mistake", 2, [((1, 2), (9, 6), Q(1, 4)), ((-3, 8), (7, -2), Q(3, 5)), ((2, -5), (8, 7), Q(1, 3))])
def _(a, b, t):
    p = add(k_(1 - t, a), k_(t, b))
    w = add(k_(t, a), k_(1 - t, b))
    return P(f"${pn('A', a)}$, ${pn('B', b)}$. $P$ цэг $AB$ хэрчмийг ямар нэг харьцаагаар хуваана. Саруул хуваах томьёонд $A$, $B$-ийн жинг сольж бичээд ${vc(*w)}$ гэсэн буруу цэг олжээ. $P$ цэгийн зөв координатыг олоорой.",
             f"${pn('A', a)}$ and ${pn('B', b)}$. The point $P$ divides the segment $AB$ in some ratio. Saruul swapped the weights of $A$ and $B$ in the section formula and got the wrong point ${vc(*w)}$. Find the correct coordinates of $P$.", V(p),
             [(V(k_(Q(1, 2), add(a, b))), "midpoint", ("Энэ нь дундаж цэг. Зөв, буруу хоёр цэг түүнээс хоёр тийш ижил зайд байна.", "That is the midpoint. The right and the wrong point are at equal distances from it on both sides.")),
              (V(sub(k_(2, a), w)), "wrong-mirror", ("Буруу цэгийг $A$-гийн нөгөө талд буулгажээ. $P$ нь хэрчим дээр оршино.", "The wrong point was reflected in $A$. But $P$ is on the segment.")), (V(sub(k_(2, b), w)), "wrong-mirror2", ("Буруу цэгийг $B$-ийн нөгөө талд буулгажээ. $P$ нь хэрчим дээр оршино.", "The wrong point was reflected in $B$. But $P$ is on the segment.")), (V(add(a, b)), "sum", ("Буруу цэгийг хасах үлдсэн.", "The wrong point still has to be taken away."))],
             (f"Зөв $P$-д $A$ авсан жинг буруу цэгт $B$ авсан, жингүүдийн нийлбэр $1$. Иймд хоёр цэгийн нийлбэр $A + B = {vc(*add(a, b))}$. $P = {vc(*add(a, b))} - {vc(*w)} = {vc(*p)}$.", f"The weight that $A$ has in the correct $P$ belongs to $B$ in the wrong point, and the weights add up to $1$. So the two points add up to $A + B = {vc(*add(a, b))}$, and $P = {vc(*add(a, b))} - {vc(*w)} = {vc(*p)}$."),
             ("Зөв ба буруу томьёог дээр дээрээс нь бичээд нэмж үзээрэй.", "Write the correct and the wrong formula under each other and add them."),
             [f"{S(1-t)}*{M(a)}+{S(t)}*{M(b)} == {M(p)}", f"{S(t)}*{M(a)}+{S(1-t)}*{M(b)} == {M(w)}"])


@F_.kind("modelling", 2, [((-4, 1), 2, (0, -4), 3, (4, 5), 2), ((-2, 3), 4, (-2, -2), 2, (3, -2), 4), ((2, 4), 3, (3, -3), 2, (-2, -1), 6)])
def _(a, m1, b, m2, c, m3):
    s = add(k_(m1, a), k_(m2, b))
    u = lambda v: (f"${ex(v)}$ кг", f"${ex(v)}$ kg")
    return P(f"Хөнгөн хавтан координатын эхэд тулсан нэг тулгуур дээр тэнцвэртэй байна. ${pn('A', a)}$ цэгт ${m1}$ кг, ${pn('B', b)}$ цэгт ${m2}$ кг, ${pn('C', c)}$ цэгт $m$ кг ачаа бий. Тэнцвэрийн нөхцөл нь ${m1}{ov('OA')} + {m2}{ov('OB')} + m{ov('OC')} = \\vec{{0}}$. $m$ хэдэн кг вэ?",
             f"A light plate balances on a single support at the origin. It carries ${m1}$ kg at ${pn('A', a)}$, ${m2}$ kg at ${pn('B', b)}$ and $m$ kg at ${pn('C', c)}$. The condition for balance is ${m1}{ov('OA')} + {m2}{ov('OB')} + m{ov('OC')} = \\vec{{0}}$. How many kg is $m$?", u(m3),
             [(u(m1 + m2), "masses-added", ("Массуудыг нэмсэн нь байрлалыг тооцоогүй байна.", "Adding the masses takes no account of where they are.")), (u(Q(m1 + m2, 2)), "average", ("Массын дундаж тэнцвэрийн нөхцөлийг хангахгүй.", "The average of the masses does not satisfy the condition.")), (u(abs(m1 - m2)), "difference", ("Массуудыг хасах нь тэнцвэрийн нөхцөл биш.", "Subtracting the masses is not the condition for balance."))],
             (f"${m1}{vc(*a)} + {m2}{vc(*b)} = {vc(*s)}$. Үүнийг тэг болгохын тулд $m{vc(*c)} = {vc(*k_(-1, s))}$ байх ёстой, эндээс $m = {m3}$.", f"${m1}{vc(*a)} + {m2}{vc(*b)} = {vc(*s)}$. To bring this to zero we need $m{vc(*c)} = {vc(*k_(-1, s))}$, so $m = {m3}$."),
             ("Мэдэгдэх хоёр гишүүний нийлбэрийг $\\overrightarrow{OC}$ вектортой харьцуулаарай.", "Compare the sum of the two known terms with the vector $\\overrightarrow{OC}$."),
             [f"{m1}*{M(a)}+{m2}*{M(b)}+{m3}*{M(c)} == Matrix([0,0])"])


@F_.kind("modelling", 2, [(2, (6, 1), 3, (1, 11)), (1, (9, -2), 3, (1, 6)), (4, (4, -1), 2, (-2, 5))])
def _(s, u, t, v):
    r = k_(Q(1, s + t), add(k_(s, u), k_(t, v)))
    tot = add(k_(s, u), k_(t, v))
    U = lambda p: (f"{V(p)} км/ц", f"{V(p)} km/h")
    H = lambda k: f"${k}$ hour" + ("" if k == 1 else "s")
    return P(f"Завь нуур дээр ${s}$ цаг ${vc(*u)}$ км/ц, дараа нь ${t}$ цаг ${vc(*v)}$ км/ц тогтмол хурдаар явжээ. Бүх замын дундаж хурдны векторыг (нийт шилжилтийг нийт хугацаанд хуваасан вектор) координатаар бичээрэй.",
             f"A boat on a lake travels for {H(s)} with constant velocity ${vc(*u)}$ km/h and then for {H(t)} with constant velocity ${vc(*v)}$ km/h. Write the average velocity for the whole trip (the total displacement divided by the total time) with its components.", U(r),
             [(U(k_(Q(1, 2), add(u, v))), "plain-mean", ("Хоёр хэсэгт өөр хугацаа зарцуулсан тул энгийн дундаж болохгүй.", "The two parts take different times, so the plain mean does not work.")),
              (U(k_(Q(1, s + t), add(k_(t, u), k_(s, v)))), "crossed", ("Хугацаануудыг сольж үржүүлжээ. Хурд бүр өөрийн хугацаагаар жинлэгдэнэ.", "The times are swapped. Each velocity is weighted by its own time.")), (U(tot), "not-divided", ("Энэ нь нийт шилжилт. Нийт хугацаанд хуваах үлдсэн.", "That is the total displacement. It still has to be divided by the total time.")), (U((r[1], r[0])), "swapped")],
             (f"Нийт шилжилт ${s} \\cdot {vc(*u)} + {t} \\cdot {vc(*v)} = {vc(*tot)}$ км, нийт хугацаа ${s} + {t} = {s+t}$ цаг. Дундаж хурд ${vc(*r)}$ км/ц.", f"The total displacement is ${s} \\cdot {vc(*u)} + {t} \\cdot {vc(*v)} = {vc(*tot)}$ km and the total time is ${s} + {t} = {s+t}$ hours. The average velocity is ${vc(*r)}$ km/h."),
             ("Хэсэг бүрийн шилжилтийг тусад нь олоорой.", "Find the displacement of each part first."),
             [f"({s}*{M(u)}+{t}*{M(v)})/({s}+{t}) == {M(r)}"])


@F_.kind("figure", 3, [((-2, 5), (6, 1), 10), ((-4, 1), (8, 5), 8), ((-7, 2), (3, 6), 12)])
def _(a, b, n):
    m = k_(Q(1, 2), add(a, b))
    r = k_(n - 1, m)
    e = f"{ov('OP_1')} + {ov('OP_2')} + \\ldots + {ov('OP_{%d}' % (n - 1))}"
    x, y = grid(a, b)
    d = f"P_{{{n-1}}}"
    return P(f"Зургийн $AB$ хэрчмийг $P_1$, $P_2$, $\\ldots$, ${d}$ цэгүүд ${n}$ тэнцүү хэсэгт хуваана. $O$ нь координатын эх. ${e}$ нийлбэрийг координатаар бичээрэй.", f"The points $P_1$, $P_2$, $\\ldots$, ${d}$ divide the segment $AB$ in the figure into ${n}$ equal parts. $O$ is the origin. Write the sum ${e}$ with its components.", V(r),
             [(V(k_(n, m)), "parts-counted", (f"Хэсгийн тоогоор үржүүлжээ. ${n}$ хэсэгт хуваахад ${n-1}$ цэг хэрэгтэй.", f"This multiplies by the number of parts. It takes ${n-1}$ points to make ${n}$ parts.")), (V(m), "one-point", ("Энэ нь нэг цэгийн, хэрчмийн дундаж цэгийн вектор.", "That is the vector of a single point, the midpoint.")),
              (V(k_(n + 1, m)), "ends-added", ("$A$, $B$ хоёр цэг энэ нийлбэрт ороогүй.", "The points $A$ and $B$ are not in this sum.")), (V(k_(n - 1, add(a, b))), "not-halved", ("Дундаж цэгийн оронд $A + B$ нийлбэрийг авчээ.", "The sum $A + B$ was used in place of the midpoint."))],
             (f"${pn('A', a)}$, ${pn('B', b)}$. Захаас нь хос хосоор нь авбал цэгүүд хэрчмийн ${vc(*m)}$ дундаж цэгийн хоёр талд тэгш хэмтэй. Тиймээс ${n-1}$ векторын нийлбэр ${n-1} \\cdot {vc(*m)} = {vc(*r)}$.", f"${pn('A', a)}$ and ${pn('B', b)}$. Taken in pairs from the two ends, the points are symmetric about the midpoint ${vc(*m)}$. So the ${n-1}$ vectors add up to ${n-1} \\cdot {vc(*m)} = {vc(*r)}$."),
             ("Эхний ба сүүлчийн цэгийг хосолж нэмээрэй. Дараагийн хос юу өгөх вэ?", "Add the first and the last point as a pair. What does the next pair give?"),
             [f"Eq(Sum({S(a[i])}+k*({S(b[i])}-{S(a[i])})/{n}, (k, 1, {n-1})).doit(), {S(r[i])})" for i in (0, 1)],
             fig=plane(x=x, y=y, paths=[[a, b]], points=[(*a, "A"), (*b, "B")]))


# === G: coefficients decide ==================================================
G_ = Part("G", 3, ("Коэффициент юу хэлэх вэ", "What the coefficients say"),
          ("$\\vec{a}$, $\\vec{b}$ параллель биш бол вектор бүрийг тэдгээрээр зөвхөн нэг янзаар илэрхийлнэ. Тиймээс коэффициентүүдийг тэнцүүлж болно.", "If $\\vec{a}$ and $\\vec{b}$ are not parallel, a vector is written with them in only one way. So coefficients may be compared."),
          ("Нэг шулуун дээр орших, дотор орших, огтлолцох нөхцөлийг коэффициентээр шийднэ.", "Settle questions about one line, inside or outside and crossing points by coefficients."),
          ("$\\overrightarrow{OP} = x\\overrightarrow{OA} + y\\overrightarrow{OB}$ байг. $x + y = 1$ бол $P$ нь $AB$ шулуун дээр. $x > 0$, $y > 0$, $x + y < 1$ бол $P$ нь $OAB$ гурвалжны дотор. Огтлолцлын цэгийг хоёр янзаар илэрхийлж, коэффициентүүдийг тэнцүүлнэ.",
           "Let $\\overrightarrow{OP} = x\\overrightarrow{OA} + y\\overrightarrow{OB}$. If $x + y = 1$, then $P$ is on the line $AB$. If $x > 0$, $y > 0$ and $x + y < 1$, then $P$ is inside triangle $OAB$. Write a crossing point in two ways and compare the coefficients."))


@G_.kind("recall", 2, [0, 1, 2])
def _(i):
    e, x, y, eqs, w, chk = [
        (f"(2x - 1){va} + (y + 3){vb} = y{va} + (x + 4){vb}", 2, 3, "2x - 1 = y,\\quad y + 3 = x + 4", [(3, 2), (2, 1), (0, -1)], ["Eq(2*2-1, 3)", "Eq(3+3, 2+4)"]),
        (f"x({va} + 2{vb}) - 3{va} = y{va} + (y + 7){vb}", 4, 1, "x - 3 = y,\\quad 2x = y + 7", [(1, 4), (4, -1), (10, 7)], ["Eq(4-3, 1)", "Eq(2*4, 1+7)"]),
        (f"x(2{va} + {vb}) + y({va} - 3{vb}) = 4{va} + 9{vb}", 3, -2, "2x + y = 4,\\quad x - 3y = 9", [(-2, 3), (3, 2), (2, 0)], ["Eq(2*3-2, 4)", "Eq(3+3*2, 9)"])][i]
    fb = [("Хосын дарааллыг сольжээ: эхлээд $x$, дараа нь $y$.", "The order of the pair is swapped: $x$ comes first, then $y$."), ("Энэ хос хоёр тэгшитгэлийг зэрэг хангахгүй. Орлуулж шалгаарай.", "This pair does not satisfy both equations at once. Put it back and check."), ("Энэ хос хоёр тэгшитгэлийг зэрэг хангахгүй. Орлуулж шалгаарай.", "This pair does not satisfy both equations at once. Put it back and check.")]
    return P(f"${va}$, ${vb}$ параллель биш, тэг биш векторууд. ${e}$ байх $(x,\\ y)$ хосыг олоорой.", f"${va}$ and ${vb}$ are non-zero vectors that are not parallel. Find the pair $(x,\\ y)$ for which ${e}$.", V((x, y)),
             [(V(p), f"pair-{j}", fb[j]) for j, p in enumerate(w)],
             (f"${va}$-ийн коэффициентүүд, ${vb}$-ийн коэффициентүүд тус бүр тэнцүү: ${eqs}$. Эндээс $x = {x}$, $y = {y}$.", f"The coefficients of ${va}$ are equal, and so are those of ${vb}$: ${eqs}$. So $x = {x}$ and $y = {y}$."),
             (f"Нэг векторын тэнцэтгэл хоёр тооны тэгшитгэл өгнө: ${va}$-гийн хувьд ба ${vb}$-гийн хувьд.", f"One vector equality gives two equations with numbers, one for ${va}$ and one for ${vb}$."), chk)


@G_.kind("reverse", 3, [((1, 2), (3, 1), 7, None, -1), ((2, -1), (-1, 5), None, 7, -2), ((4, 1), (1, 3), -5, None, 7)])
def _(a, b, cx, cy_, k):
    c = (cx, k) if cy_ is None else (k, cy_)
    ab, ac = sub(b, a), sub(c, a)
    t = ac[0] / ab[0]
    assert k_(t, ab) == ac
    f = lambda p: cb(*p)
    sh = f"{cb(cx, 0)} + k{vb}" if cy_ is None else f"k{va} + {cb(0, cy_)}"
    dif = f"{cb(ac[0], 0)} + (k - {a[1]}){vb}" if cy_ is None else f"(k - {a[0]}){va} + {cb(0, ac[1])}"
    j = 0 if cy_ is None else 1
    zero = Q(c[j]) / a[j] * a[1 - j]  # C on the line OA
    par_ = Q(c[j]) / ab[j] * ab[1 - j]  # OC parallel to AB
    back = ac[1 - j] - a[1 - j]
    return P(f"${va}$, ${vb}$ параллель биш векторууд. ${ov('OA')} = {f(a)}$, ${ov('OB')} = {f(b)}$, ${ov('OC')} = {sh}$. $A$, $B$, $C$ цэг нэг шулуун дээр орших $k$ тоог олоорой.", f"The vectors ${va}$ and ${vb}$ are not parallel. ${ov('OA')} = {f(a)}$, ${ov('OB')} = {f(b)}$ and ${ov('OC')} = {sh}$. Find the number $k$ for which $A$, $B$ and $C$ lie on one line.", N(k),
             [(N(par_), "oc-parallel", (f"${ov('OC')}$-г ${ov('AB')}$-тэй параллель болгожээ. ${ov('AC')}$ нь параллель байх ёстой.", f"This makes ${ov('OC')}$ parallel to ${ov('AB')}$. It is ${ov('AC')}$ that must be parallel.")), (N(zero), "through-o", ("$C$-г $OA$ шулуун дээр тавьжээ.", "This puts $C$ on the line $OA$.")),
              (N(ac[1 - j]), "not-added-back", (f"Энэ нь ${ov('AC')}$-ийн коэффициент. $k$-г олохын тулд ${ov('OA')}$-ийн коэффициентийг буцааж нэмнэ.", f"That is the coefficient in ${ov('AC')}$. To get $k$, add back the coefficient from ${ov('OA')}$.")), (N(back), "sign", (f"${ov('OA')}$-ийн коэффициентийг нэмэхийн оронд хасжээ.", f"The coefficient of ${ov('OA')}$ was subtracted instead of added."))],
             (f"${ov('AB')} = {cb(*ab)}$, ${ov('AC')} = {dif.replace('- -', '+ ')}$. Эдгээр параллель тул ${ov('AC')} = {ex(t) if t != 1 else ''}{ov('AB')} = {cb(*ac)}$. Эндээс $k = {k}$.", f"${ov('AB')} = {cb(*ab)}$ and ${ov('AC')} = {dif.replace('- -', '+ ')}$. They are parallel, so ${ov('AC')} = {ex(t) if t != 1 else ''}{ov('AB')} = {cb(*ac)}$. So $k = {k}$."),
             ("$\\overrightarrow{AB}$ ба $\\overrightarrow{AC}$ векторыг $\\vec{a}$, $\\vec{b}$-ээр бичээд коэффициентүүдийг харьцуулаарай.", "Write $\\overrightarrow{AB}$ and $\\overrightarrow{AC}$ with $\\vec{a}$ and $\\vec{b}$ and compare the coefficients."),
             [f"{S(t)}*({M(b)}-{M(a)}) == {M(c)}-{M(a)}"])


@G_.kind("figure", 3, [([(Q(1, 2), Q(1, 4)), (Q(2, 3), Q(1, 2)), (Q(-1, 4), Q(1, 2)), (Q(1, 5), Q(3, 5)), (Q(1, 2), Q(1, 2))], 2),
                       ([(Q(1, 3), Q(1, 3)), (Q(1, 4), Q(2, 3)), (Q(3, 4), Q(1, 2)), (Q(1, 6), Q(1, 2)), (2, Q(-3, 2))], 3),
                       ([(Q(2, 5), Q(3, 5)), (Q(1, 3), Q(1, 2)), (Q(5, 6), Q(1, 3)), (Q(-1, 2), 1), (Q(3, 5), Q(1, 2))], 1)])
def _(l, n):
    T = lambda h: table([h, "$x$", "$y$"], [[f"$P_{i+1}$", N(x), N(y)] for i, (x, y) in enumerate(l)])
    ok = [i + 1 for i, (x, y) in enumerate(l) if x > 0 and y > 0 and x + y < 1]
    assert len(ok) == n
    pos = sum(bool(x > 0 and y > 0) for x, y in l)
    onn = sum(bool(x + y < 1) for x, y in l)
    le = sum(bool(x > 0 and y > 0 and x + y <= 1) for x, y in l)
    good = "$, $".join(f"P_{i}" for i in ok)
    pts = {"O": (0, 0), "A": (5, .6), "B": (1.4, 3.6)}
    return P(f"Цэг бүрийн хувьд ${ov('OP')} = x{ov('OA')} + y{ov('OB')}$. Хүснэгтийн хэдэн цэг зургийн $OAB$ гурвалжны дотор оршино вэ? Тал дээрх цэгийг тоолохгүй." + T("Цэг"), f"For each point ${ov('OP')} = x{ov('OA')} + y{ov('OB')}$. How many points of the table lie inside triangle $OAB$ in the figure? Do not count points on a side." + T("Point"), N(n),
             [(N(le), "side-counted", ("Коэффициентүүдийн нийлбэр яг $1$ бол цэг $AB$ тал дээр оршино, дотор биш.", "If the coefficients add up to exactly $1$, the point is on the side $AB$, not inside.")), (N(pos), "sum-ignored", ("Хоёр коэффициент эерэг байх нь хангалтгүй. Нийлбэрийг нь ч шалгаарай.", "Two positive coefficients are not enough. Check their sum too.")),
              (N(onn), "sign-ignored", ("Нийлбэрээс гадна коэффициент бүр эерэг байх ёстой.", "Besides the sum, each coefficient must be positive.")), (N(5), "all", ("Коэффициентүүдийн нийлбэр ба тэмдгийг шалгаарай.", "Check the sum and the signs of the coefficients.")), (N(0), "none", ("Дор хаяж нэг цэг дотор оршино.", "At least one of the points is inside."))],
             (f"Дотор байх нөхцөл: $x > 0$, $y > 0$, $x + y < 1$. Үүнийг ${good}$ хангана. Тоо нь ${n}$.", f"Inside means $x > 0$, $y > 0$ and $x + y < 1$. This holds for ${good}$. The number is ${n}$."),
             ("$x + y = 1$ бол цэг хаана байх вэ? Дараа нь $O$ руу ойртуулаад үзээрэй.", "Where is the point when $x + y = 1$? Then move it towards $O$."),
             ["Eq(" + "+".join(f"Max(0, sign(Min({S(x)}, {S(y)}, 1-{S(x)}-{S(y)})))" for x, y in l) + f", {n})"],
             fig=frame(pts, 150, [("O", "A", None), ("O", "B", None)], ["AB"], "OAB"))


@G_.kind("multi-step", 3, [(3, 2), (Q(1, 2), Q(1, 6)), (2, 5)])
def _(x, y):
    s = Q(x) + Q(y)
    r = (x / s, y / s)
    oa, ob = ov("OA"), ov("OB")
    ed = lambda p: f"${cb(p[0], p[1], oa, ob)}$"
    big = max(x, y)
    A0, B0 = (2.6, 0), (.7, 2)
    # not to scale on purpose: only the order of the points is shown
    q = (r[0] * Q(26, 10) + r[1] * Q(7, 10), r[1] * 2)
    pts = {"O": (0, 0), "A": A0, "B": B0, "Q": q}
    pts["P"] = k_(1.75, q) if s > 1 else k_(Q(2, 3), q)
    note_ = ("Зураг масштабгүй. ", "The figure is not to scale. ") if s > 1 else ("", "")
    return P(f"${ov('OP')} = {cb(x, y, oa, ob)}$. $OP$ шулуун $AB$ хэрчмийг $Q$ цэгт огтолно. {note_[0]}${ov('OQ')}$ векторыг ${oa}$, ${ob}$-ээр илэрхийлээрэй.", f"${ov('OP')} = {cb(x, y, oa, ob)}$. The line $OP$ cuts the segment $AB$ at $Q$. {note_[1]}Write ${ov('OQ')}$ in terms of ${oa}$ and ${ob}$.", ed(r),
             [(ed((r[1], r[0])), "crossed", ("Коэффициентүүдийг сольжээ. $Q$ цэг $OP$ шулуун дээр байх ёстой.", "The coefficients are swapped. But $Q$ must be on the line $OP$.")), (ed((Q(1, 2), Q(1, 2))), "midpoint", ("$Q$ нь $AB$-ийн дундаж цэг биш: $\\overrightarrow{OP}$-д хоёр коэффициент тэнцүү биш.", "$Q$ is not the midpoint of $AB$: the two coefficients in $\\overrightarrow{OP}$ are not equal.")),
              (ed((Q(x) / big, Q(y) / big)), "sum-not-one", ("Энэ цэг $OP$ шулуун дээр байгаа ч $AB$ дээр биш. Коэффициентүүдийн нийлбэр $1$ байх ёстой.", "This point is on the line $OP$ but not on $AB$. The coefficients must add up to $1$."))],
             (f"${ov('OQ')} = t{ov('OP')}$, $Q$ нь $AB$ дээр тул коэффициентүүдийн нийлбэр $1$: $t({ex(x)} + {ex(y)}) = 1$, $t = {ex(1/s)}$. Иймд ${ov('OQ')} = {cb(r[0], r[1], oa, ob)}$.", f"${ov('OQ')} = t{ov('OP')}$, and since $Q$ is on $AB$, the coefficients add up to $1$: $t({ex(x)} + {ex(y)}) = 1$, $t = {ex(1/s)}$. So ${ov('OQ')} = {cb(r[0], r[1], oa, ob)}$."),
             ("$\\overrightarrow{OQ}$ нь $\\overrightarrow{OP}$-г нэг тоогоор үржүүлсэн вектор. $AB$ дээр байх нөхцөл ямар вэ?", "$\\overrightarrow{OQ}$ is $\\overrightarrow{OP}$ times a number. What is the condition for being on $AB$?"),
             [f"Eq({S(r[0])}+{S(r[1])}, 1)", f"Eq({S(r[0])}*{S(y)}, {S(r[1])}*{S(x)})"],
             fig=frame(pts, 170, [("O", "P", None)], ["OA", "OB", "AB"], "OABPQ"))


@G_.kind("multi-step", 3, [(1, 2, 1, 1), (2, 1, 1, 2), (3, 2, 1, 1)])
def _(m, n, p, q):
    # D on BC with BD:DC = m:n, E on AC with AE:EC = p:q; X = AD and BE
    e = Q(p, p + q)
    dx, dy = Q(n, m + n), Q(m, m + n)
    t = 1 / (dx + dy / e)
    A_, B_, C_ = (0, 0), (6, 0), (2, Q(9, 2))
    D_ = add(k_(dx, B_), k_(dy, C_))
    pts = {"A": A_, "B": B_, "C": C_, "D": D_, "E": k_(e, C_), "X": k_(t, D_)}
    s = f"{ov('AD')} = {cb(dx, dy, ov('AB'), ov('AC'))} = {cb(dx, dy / e, ov('AB'), ov('AE'))}"
    r = ratio(t, 1 - t)
    ec = f"AE : EC = {p} : {q}"
    return P(f"$ABC$ гурвалжны $BC$, $AC$ тал дээр $D$, $E$ цэгийг $BD : DC = {m} : {n}$, ${ec}$ байхаар авчээ. $AD$ ба $BE$ хэрчим $X$ цэгт огтлолцоно. $AX : XD$ харьцааг хялбар хэлбэрээр бичээрэй.", f"The points $D$ and $E$ are on the sides $BC$ and $AC$ of triangle $ABC$ with $BD : DC = {m} : {n}$ and ${ec}$. The segments $AD$ and $BE$ meet at $X$. Write the ratio $AX : XD$ in simplest form.", r,
             [(ratio(1 - t, t), "crossed", ("Энэ нь $XD : AX$ харьцаа.", "That is the ratio $XD : AX$.")), (ratio(2, 1), "centroid", ("$2 : 1$ бол хоёр медианы огтлолцлын харьцаа. Энд $AD$ нь медиан биш.", "The ratio $2 : 1$ is the one for two medians. Here $AD$ is not a median.")), (ratio(t, 1), "whole", ("Энэ нь $AX : AD$ харьцаа.", "That is the ratio $AX : AD$.")), (ratio(m, n), "given", ("Энэ нь өгөгдсөн $BD : DC$ харьцаа.", "That is the given ratio $BD : DC$."))],
             (f"${s}$. ${ov('AX')} = t{ov('AD')}$, $X$ нь $BE$ дээр тул коэффициентүүдийн нийлбэр $1$: $t({ex(dx)} + {ex(dy / e)}) = 1$, $t = {ex(t)}$. Иймд $AX : XD = {r[1:-1]}$.", f"${s}$. Let ${ov('AX')} = t{ov('AD')}$. Since $X$ is on $BE$, the coefficients add up to $1$: $t({ex(dx)} + {ex(dy / e)}) = 1$, $t = {ex(t)}$. So $AX : XD = {r[1:-1]}$."),
             ("$\\overrightarrow{AD}$-г $\\overrightarrow{AB}$, $\\overrightarrow{AE}$-ээр бичээрэй. $X$ цэг $BE$ дээр байх нөхцөл ямар вэ?", "Write $\\overrightarrow{AD}$ with $\\overrightarrow{AB}$ and $\\overrightarrow{AE}$. What is the condition for $X$ to be on $BE$?"),
             [f"Eq({M(sub(pts['X'], B_))}.row_join({M(sub(pts['E'], B_))}).det(), 0)", f"{M(pts['X'])} == {S(t)}*{M(D_)}"],
             fig=frame(pts, 190, (), ["AB", "BC", "CA", "AD", "BE"], "ABCDEX"))


@G_.kind("multi-step", 3, [(Q(1, 2), Q(1, 4)), (Q(2, 3), Q(1, 3)), (Q(3, 5), Q(3, 4))])
def _(p, q):
    k = 2 * p * q / (p + q)
    B_, C_ = (6, 0), (2, 4)
    pts = {"A": (0, 0), "B": B_, "C": C_, "M": (4, 2), "K": k_(p, B_), "L": k_(q, C_), "X": k_(k, (4, 2))}
    c1, c2 = 1 / (2 * p), 1 / (2 * q)
    AK, AL, AM = ov("AK"), ov("AL"), ov("AM")
    return P(f"$ABC$ гурвалжны $AB$, $AC$ тал дээр $K$, $L$ цэгийг ${AK} = {ex(p)}{ov('AB')}$, ${AL} = {ex(q)}{ov('AC')}$ байхаар авчээ. $KL$ хэрчим $AM$ медианыг $X$ цэгт огтолно. ${ov('AX')} = k{AM}$ бол $k$-г олоорой.", f"The points $K$ and $L$ are on the sides $AB$ and $AC$ of triangle $ABC$ with ${AK} = {ex(p)}{ov('AB')}$ and ${AL} = {ex(q)}{ov('AC')}$. The segment $KL$ cuts the median $AM$ at $X$. Find $k$ if ${ov('AX')} = k{AM}$.", N(k),
             [(N((p + q) / 2), "mean", ("Хоёр бутархайн дундаж болохгүй: $X$ нь $KL$-ийн дундаж цэг биш.", "The mean of the two fractions does not work: $X$ is not the midpoint of $KL$.")), (N(p * q), "product", ("Хоёр бутархайг үржүүлэх үндэслэлгүй. $X$ цэг $KL$ дээр байх нөхцөлийг бичээрэй.", "There is no reason to multiply the fractions. Write the condition that $X$ is on $KL$.")), (N(1 / k), "inverted", ("Эцсийн тэгшитгэлээс $k$-г олохдоо урвуу тоог нь авчээ.", "The last equation was solved upside down.")), (N(min(p, q)), "smaller", ("Бага бутархайг авчээ. $KL$ нь $BC$-тэй параллель биш.", "This is just the smaller fraction. $KL$ is not parallel to $BC$."))],
             (f"${AM} = \\frac{{1}}{{2}}({ov('AB')} + {ov('AC')}) = {cb(c1, c2, AK, AL)}$. ${ov('AX')} = k{AM}$, $X$ нь $KL$ дээр тул $k({ex(c1)} + {ex(c2)}) = 1$. Эндээс $k = {ex(k)}$.", f"${AM} = \\frac{{1}}{{2}}({ov('AB')} + {ov('AC')}) = {cb(c1, c2, AK, AL)}$. Since ${ov('AX')} = k{AM}$ and $X$ is on $KL$, $k({ex(c1)} + {ex(c2)}) = 1$. So $k = {ex(k)}$."),
             ("$\\overrightarrow{AM}$ медианыг $\\overrightarrow{AK}$, $\\overrightarrow{AL}$-ээр илэрхийлээрэй.", "Write the median vector $\\overrightarrow{AM}$ with $\\overrightarrow{AK}$ and $\\overrightarrow{AL}$."),
             [f"Eq({M(sub(pts['X'], pts['K']))}.row_join({M(sub(pts['L'], pts['K']))}).det(), 0)", f"{M(pts['X'])} == {S(k)}*Matrix([4,2])"],
             fig=frame(pts, 180, [("A", "M", None)], ["AB", "BC", "CA", "KL"], "ABCMKLX"))


# === H: harder mixed problems ================================================
H = Part("H", 3, ("Олон санааг нэгтгэсэн бодлого", "Problems that join several ideas"),
         ("Бүх цэгийг олох гэж бүү яар. Нийлбэр, тэгш хэм, дундаж цэг бодолтыг богиносгоно.", "Do not hurry to find every point. Sums, symmetry and midpoints shorten the work."),
         ("Олон вектортой нийлбэрийг нэг вектор болгож, түүгээр зай, цэг, талбайг олно.", "Turn a sum of many vectors into one vector and use it to find a distance, a point or an area."),
         ("$\\overrightarrow{PA} + \\overrightarrow{PB} = 2\\overrightarrow{PM}$, энд $M$ нь $AB$-ийн дундаж цэг. $\\overrightarrow{PA} + \\overrightarrow{PB} + \\overrightarrow{PC} = 3\\overrightarrow{PG}$, энд $G$ нь $ABC$ гурвалжны медиануудын огтлолцлын цэг. $\\overrightarrow{PA}$-г $\\overrightarrow{OA} - \\overrightarrow{OP}$ гэж бичвэл олон бодлого хялбарчлагдана.",
          "$\\overrightarrow{PA} + \\overrightarrow{PB} = 2\\overrightarrow{PM}$, where $M$ is the midpoint of $AB$. $\\overrightarrow{PA} + \\overrightarrow{PB} + \\overrightarrow{PC} = 3\\overrightarrow{PG}$, where $G$ is the centroid of triangle $ABC$. Writing $\\overrightarrow{PA}$ as $\\overrightarrow{OA} - \\overrightarrow{OP}$ simplifies many problems."))


@H.kind("figure", 3, [(6, 2), (8, 5), (5, 3)])
def _(n, R):
    nms = "ABCDEFGH"[:n]
    pts = {"O": (0, 0), **{c: (2 * math.cos(math.radians(200 + 360 * i / n)), 2 * math.sin(math.radians(200 + 360 * i / n))) for i, c in enumerate(nms)}}
    e = " + ".join(ov("A" + c) for c in nms[1:])
    w = {5: ("таван", "pentagon"), 6: ("зургаан", "hexagon"), 8: ("найман", "octagon")}[n]
    # for the hexagon the side is given: it equals the radius
    given = (f"$ABCDEF$ зөв зургаан өнцөгтийн төв $O$, талын урт ${R}$.", f"$O$ is the centre of the regular hexagon $ABCDEF$ with side ${R}$.") if n == 6 else (f"${nms}$ зөв {w[0]} өнцөгтийн төв $O$, $OA = {R}$.", f"$O$ is the centre of the regular {w[1]} ${nms}$, and $OA = {R}$.")
    r = n * R
    return P(f"{given[0]} $|{e}|$ уртыг олоорой.", f"{given[1]} Find the length $|{e}|$.", N(r),
             [(N(0), "zero", ("Тэг болдог нь төвөөс татсан векторуудын нийлбэр. Энд векторууд $A$ оройгоос эхэлжээ.", "It is the sum of the vectors from the centre that is zero. These vectors start at the vertex $A$.")), (N((n - 1) * R), "one-less", (f"Вектор бүрийг ${ov('AO')}$ ба $O$ цэгээс гарсан векторын нийлбэрээр бичээд, ${ov('AO')}$ хэдэн удаа үлдэхийг дахин тоолоорой.", f"Write each vector as ${ov('AO')}$ plus a vector from $O$ and count again how many times ${ov('AO')}$ is left.")), (N(R), "radius", ("Энэ нь ганц $\\overrightarrow{AO}$ векторын урт.", "That is the length of the single vector $\\overrightarrow{AO}$."))],
             (f"$X$ орой бүрт $\\overrightarrow{{AX}} = \\overrightarrow{{AO}} + \\overrightarrow{{OX}}$. $\\overrightarrow{{AA}} = \\vec{{0}}$ векторыг ч оруулаад бүх ${n}$ оройгоор нэмбэл төвөөс гарсан векторууд хорогдож, ${n}\\overrightarrow{{AO}}$ үлдэнэ. {'$AO$ нь талтай тэнцүү. ' if n == 6 else ''}Урт нь ${n} \\cdot {R} = {r}$.",
              f"For every vertex $X$, $\\overrightarrow{{AX}} = \\overrightarrow{{AO}} + \\overrightarrow{{OX}}$. Include $\\overrightarrow{{AA}} = \\vec{{0}}$ and add over all ${n}$ vertices: the vectors from the centre cancel and ${n}\\overrightarrow{{AO}}$ is left. {'Here $AO$ equals the side. ' if n == 6 else ''}The length is ${n} \\cdot {R} = {r}$."),
             ("Вектор бүрийг төвөөр дайруулж, $\\overrightarrow{AO}$ ба өөр нэг векторын нийлбэр болгоорой.", "Send each vector through the centre: write it as $\\overrightarrow{AO}$ plus another vector."),
             [f"Abs(N(Abs({'+'.join(f'{R}*(exp(2*pi*I*{i}/{n})-1)' for i in range(1, n))})-{r})) < 10**(-9)"],
             fig=frame(pts, 200, [("A", c, None) for c in nms[1:]], [nms[i] + nms[(i + 1) % n] for i in range(n)], "O" + nms))


@H.kind("multi-step", 3, [((3, -2, -1), (1, 2), (4, 0), (-1, 5)), ((1, 1, -2), (2, -1), (6, 3), (1, 4)), ((2, -5, 3), (-3, 1), (0, 2), (4, -1))])
def _(c, a, b, d):
    assert sum(c) == 0
    t = lambda k, s: f"{'- ' if k < 0 else '+ '}{'' if abs(k) == 1 else abs(k)}{s}"
    e = " ".join(t(k, ov("P" + x)) for k, x in zip(c, "ABC"))[2:]
    r = add(*[k_(k, p) for k, p in zip(c, (a, b, d))])
    ab = add(k_(c[1], sub(b, a)), k_(c[2], sub(d, a)))
    assert ab == r
    ps = add(k_(c[1], b), k_(c[2], d))
    f = [add(*[k_(abs(k), p) for k, p in zip(c, (a, b, d))]), k_(-1, r), ps, (r[1], r[0])]
    s1 = " ".join(t(k, ov("A" + x)) for k, x in zip(c[1:], "BC"))
    s1 = s1[2:] if s1[0] == "+" else "-" + s1[2:]
    at = f"{ov('AB')} = {vc(*sub(b, a))}$, ${ov('AC')} = {vc(*sub(d, a))}"
    return P(f"{pts_([('A', a), ('B', b), ('C', d)])}. $P$ цэг хавтгайн хаана ч байсан ${e}$ вектор нэг ижил байдаг. Энэ векторыг координатаар бичээрэй.", f"{pts_([('A', a), ('B', b), ('C', d)])}. The vector ${e}$ is the same wherever $P$ is in the plane. Write this vector with its components.", V(r),
             [(V(f[0]), "minus-lost", ("Хасах тэмдэгтэй гишүүдийг нэмжээ.", "The terms with a minus were added.")), (V(f[1]), "opposite", ("Векторуудыг $P$-ээс биш, $P$ рүү чиглүүлсэн мэт хасжээ.", "This treats the vectors as pointing to $P$ instead of from $P$.")), (V(f[2]), "a-lost", ("$A$ цэгийн гишүүнийг орхижээ.", "The term with $A$ was left out.")), (V(f[3]), "swapped")],
             (f"$P$-г $A$ цэг дээр авбал ${ov('PA')} = \\vec{{0}}$, илэрхийлэл нь ${s1}$ болно. ${at}$ тул хариу ${vc(*r)}$.", f"Put $P$ at $A$. Then ${ov('PA')} = \\vec{{0}}$ and the expression is ${s1}$. Since ${at}$, the answer is ${vc(*r)}$."),
             ("$P$-г хаана авах нь хамаагүй бол хамгийн тохиромжтой байрыг нь авбал яасан бэ?", "If the position of $P$ does not matter, why not put it in the most convenient place?"),
             ["+".join(f"({k})*({M(p)}-Matrix([x,y]))" for k, p in zip(c, (a, b, d))).join(("simplify(", ")")) + f" == {M(r)}", "+".join(f"({k})*({M(p)}-Matrix([7,-9]))" for k, p in zip(c, (a, b, d))) + f" == {M(r)}"])


@H.kind("multi-step", 3, [((1, 5), (5, 3), 6), ((-2, 9), (12, 15), 8), ((-10, 2), (-2, 14), 10)])
def _(a, b, s):
    m = k_(Q(1, 2), add(a, b))
    d = int(math.hypot(*map(int, m)))
    r = d + s // 2
    assert d * d == m[0] ** 2 + m[1] ** 2 and s % 2 == 0
    e = f"|{ov('PA')} + {ov('PB')}| = {s}"
    return P(f"${pn('A', a)}$, ${pn('B', b)}$. $P$ цэг хавтгай дээр ${e}$ нөхцөлийг хангаж хөдөлнө. $P$ цэг координатын эхээс хамгийн ихдээ ямар зайд очих вэ?", f"${pn('A', a)}$ and ${pn('B', b)}$. The point $P$ moves in the plane so that ${e}$. What is the greatest distance of $P$ from the origin?", N(r),
             [(N(d + s), "not-halved", (f"$|{ov('PA')} + {ov('PB')}|$ нь $PM$-ээс хоёр дахин урт, $M$ нь $AB$-ийн дундаж цэг.", f"$|{ov('PA')} + {ov('PB')}|$ is twice $PM$, where $M$ is the midpoint of $AB$.")), (N(d - s // 2), "least", ("Энэ нь хамгийн бага зай.", "That is the least distance.")), (N(d), "centre", ("Энэ нь $AB$-ийн дундаж цэг хүртэлх зай. $P$ түүнээс цааш явж чадна.", "That is the distance to the midpoint of $AB$. $P$ can go further.")), (N(s // 2), "radius", ("Энэ нь $P$ цэгийн зурах тойргийн радиус.", "That is the radius of the circle on which $P$ moves."))],
             (f"$M{vc(*m)}$ нь $AB$-ийн дундаж цэг бол ${ov('PA')} + {ov('PB')} = 2{ov('PM')}$, эндээс $PM = {s//2}$. $P$ нь $M$ төвтэй, ${s//2}$ радиустай тойрог дээр байна. $OM = {d}$ тул хамгийн их зай ${d} + {s//2} = {r}$.", f"With $M{vc(*m)}$ the midpoint of $AB$, ${ov('PA')} + {ov('PB')} = 2{ov('PM')}$, so $PM = {s//2}$. $P$ is on the circle with centre $M$ and radius ${s//2}$. Since $OM = {d}$, the greatest distance is ${d} + {s//2} = {r}$."),
             ("Хоёр векторын нийлбэрийг $AB$-ийн дундаж цэг рүү чиглэсэн нэг вектороор солиорой.", "Replace the sum of the two vectors by one vector to the midpoint of $AB$."),
             [f"Eq(sqrt({S(m[0])}**2+{S(m[1])}**2)+Rational({s},2), {r})", f"Eq(({M(a)}+{M(b)}-2*({r}*{M(m)}/{d})).norm(), {s})"])


@H.kind("figure", 3, [((-4, 3), (1, 5), (6, 1), "x"), ((-5, -2), (0, -4), (2, -6), "x"), ((2, 5), (-1, -3), (5, 1), "y")])
def _(a, b, c, ax):
    g = k_(Q(1, 3), add(a, b, c))
    i = 1 if ax == "x" else 0
    r = 3 * abs(g[i])
    e = f"|{ov('PA')} + {ov('PB')} + {ov('PC')}|"
    x, y = grid(a, b, c)
    foot = [g[0], g[1]]
    foot[i] = Q(0)
    return P(f"$P$ цэг ${ax}$ тэнхлэг дээр хөдөлнө. Зураг дээрх $A$, $B$, $C$ цэгийн хувьд ${e}$-ийн хамгийн бага утгыг олоорой.", f"The point $P$ moves along the ${ax}$-axis. For the points $A$, $B$ and $C$ in the figure, find the least value of ${e}$.", N(r),
             [(N(abs(g[i])), "factor-lost", (f"Энэ нь $PG$-гийн хамгийн бага утга, $G$ нь медиануудын огтлолцлын цэг. Нийлбэр нь $3{ov('PG')}$.", f"That is the least value of $PG$, where $G$ is the centroid. The sum is $3{ov('PG')}$.")), (N(3 * abs(g[1 - i])), "wrong-axis", (f"Нөгөө тэнхлэг хүртэлх зайг авчээ. $P$ нь ${ax}$ тэнхлэг дээр байна.", f"This uses the distance to the other axis. $P$ is on the ${ax}$-axis.")),
              (N(0), "zero", ("Нийлбэр тэг байхын тулд $P$ нь медиануудын огтлолцлын цэг дээр байх ёстой, гэвч тэр цэг тэнхлэг дээр биш.", "For the sum to be zero $P$ would have to be the centroid, but that point is not on the axis.")), (f"${lat(3 * g[0], 3 * g[1])}$", "p-at-origin", ("Энэ нь $P$ координатын эх дээр байх үеийн утга. Үүнээс бага утга бий.", "That is the value when $P$ is at the origin. A smaller value is possible."))],
             (f"$ABC$ гурвалжны медиануудын огтлолцлын цэг $G{vc(*g)}$, нийлбэр нь $3{ov('PG')}$. $PG$-гийн хамгийн бага утга нь $G$-ээс ${ax}$ тэнхлэг хүртэлх зай, өөрөөр хэлбэл ${ex(abs(g[i]))}$. Энэ үед $P{vc(*foot)}$. Хариу $3 \\cdot {ex(abs(g[i]))} = {ex(r)}$.", f"The centroid of triangle $ABC$ is $G{vc(*g)}$, and the sum is $3{ov('PG')}$. The least value of $PG$ is the distance from $G$ to the ${ax}$-axis, ${ex(abs(g[i]))}$, with $P{vc(*foot)}$. The answer is $3 \\cdot {ex(abs(g[i]))} = {ex(r)}$."),
             ("Гурван векторын нийлбэрийг нэг вектороор солиорой. Тэр вектор хэзээ хамгийн богино вэ?", "Replace the three vectors by a single one. When is it shortest?"),
             [f"Eq(({M(a)}+{M(b)}+{M(c)}-3*{M(foot)}).norm(), {S(r)})", *[f"({M(a)}+{M(b)}+{M(c)}-3*({M(foot)}+{M((h, 0) if ax == 'x' else (0, h))})).norm() > {S(r)}" for h in (-1, 1)]],
             fig=plane(x=x, y=y, points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@H.kind("explain", 3, [((-3, 0), (6, 3), (0, 9), Q(1, 3)), ((-4, 1), (4, 5), (0, -3), Q(1, 4)), ((1, -5), (7, 4), (-5, 10), Q(2, 3))])
def _(a, b, c, t):
    k, l, m = (add(p, k_(t, sub(q, p))) for p, q in ((a, b), (b, c), (c, a)))
    s = add(k, l, m)
    g = k_(Q(1, 3), s)
    assert g == k_(Q(1, 3), add(a, b, c))
    return P(f"$ABC$ гурвалжны $AB$, $BC$, $CA$ тал дээр $K$, $L$, $M$ цэгийг $AK : KB = BL : LC = CM : MA$ байхаар авчээ. {pts_([('K', k), ('L', l), ('M', m)])}. $ABC$ гурвалжны медиануудын огтлолцлын цэгийн координатыг олоорой.",
             f"The points $K$, $L$, $M$ are on the sides $AB$, $BC$, $CA$ of triangle $ABC$ with $AK : KB = BL : LC = CM : MA$. {pts_([('K', k), ('L', l), ('M', m)])}. Find the coordinates of the centroid of triangle $ABC$.", V(g),
             [(V(s), "not-divided", ("Гурван цэгийн нийлбэрийг $3$-т хуваах үлдсэн.", "The sum of the three points still has to be divided by $3$.")), (V(k_(Q(1, 2), add(k, l))), "two-points", ("Зөвхөн $K$, $L$ цэгийн дундаж цэгийг авчээ.", "This is the midpoint of $K$ and $L$ only.")), (V(k_(Q(1, 2), add(l, m))), "two-points2", ("Зөвхөн $L$, $M$ цэгийн дундаж цэгийг авчээ.", "This is the midpoint of $L$ and $M$ only.")), (V(add(sub(k, l), m)), "parallelogram", ("Энэ цэг $KLM$ гурвалжныг параллелограмм болгох цэг.", "This point completes the triangle $KLM$ to a parallelogram."))],
             (f"$K = (1 - t)A + tB$, $L = (1 - t)B + tC$, $M = (1 - t)C + tA$ гэвэл $K + L + M = A + B + C$, $t$ хорогдоно. Иймд $\\frac{{1}}{{3}}(A + B + C) = \\frac{{1}}{{3}}{vc(*s)} = {vc(*g)}$.", f"Write $K = (1 - t)A + tB$, $L = (1 - t)B + tC$, $M = (1 - t)C + tA$. Then $K + L + M = A + B + C$ and $t$ cancels. So $\\frac{{1}}{{3}}(A + B + C) = \\frac{{1}}{{3}}{vc(*s)} = {vc(*g)}$."),
             ("Харьцаа нь мэдэгдэхгүй. $K$, $L$, $M$-г $A$, $B$, $C$-ээр бичээд нэмбэл юу болох вэ?", "The ratio is not known. What happens if you write $K$, $L$ and $M$ with $A$, $B$ and $C$ and add?"),
             [f"({M(a)}+{M(b)}+{M(c)})/3 == {M(g)}", f"({M(k)}+{M(l)}+{M(m)})/3 == {M(g)}"])


@H.kind("figure", 3, [(Q(1, 4), Q(1, 3), 24, "PBC"), (Q(1, 2), Q(1, 5), 30, "PAB"), (Q(3, 8), Q(1, 4), 40, "PCA")])
def _(x, y, s, t):
    z = 1 - x - y
    ar = {"PBC": z * s, "PCA": x * s, "PAB": y * s}
    B_, C_ = (6, 0), (1.8, 4.2)
    pts = {"A": (0, 0), "B": B_, "C": C_, "P": (float(x) * 6 + float(y) * 1.8, float(y) * 4.2)}
    vab, vac = ov("AB"), ov("AC")
    com = (f"$PAB$ ба $ABC$ гурвалжин нийтлэг $AB$ суурьтай, $AB$-ээс $P$ хүртэлх зай $C$ хүртэлх зайн ${ex(y)}$ хэсэг тул $S_{{PAB}} = {ex(y)} \\cdot {s} = {ex(ar['PAB'])}$. Үүнтэй адил $S_{{PCA}} = {ex(x)} \\cdot {s} = {ex(ar['PCA'])}$.",
           f"Triangles $PAB$ and $ABC$ share the base $AB$, and the distance of $P$ from $AB$ is ${ex(y)}$ of that of $C$, so $S_{{PAB}} = {ex(y)} \\cdot {s} = {ex(ar['PAB'])}$. In the same way $S_{{PCA}} = {ex(x)} \\cdot {s} = {ex(ar['PCA'])}$.")
    tail = (f" Үлдсэн нь $S_{{PBC}} = {s} - {ex(ar['PAB'])} - {ex(ar['PCA'])} = {ex(z*s)}$.", f" The rest is $S_{{PBC}} = {s} - {ex(ar['PAB'])} - {ex(ar['PCA'])} = {ex(z*s)}$.") if t == "PBC" else ("", "")
    return P(f"$P$ цэг $ABC$ гурвалжны дотор оршино, ${ov('AP')} = {cb(x, y, vab, vac)}$. $ABC$ гурвалжны талбай ${s}$ кв нэгж. ${t}$ гурвалжны талбай хэдэн кв нэгж вэ?", f"The point $P$ is inside triangle $ABC$ and ${ov('AP')} = {cb(x, y, vab, vac)}$. The area of triangle $ABC$ is ${s}$ square units. How many square units is the area of triangle ${t}$?", N(ar[t]),
             [*[(N(v), "other-triangle", (f"Энэ нь ${k}$ гурвалжны талбай.", f"That is the area of triangle ${k}$.")) for k, v in ar.items() if k != t], (N(Q(s, 3)), "third", ("Гурван гурвалжны талбай зөвхөн $P$ нь медиануудын огтлолцлын цэг байх үед тэнцүү.", "The three triangles have equal areas only when $P$ is the centroid.")), (N(s - ar[t]), "complement", ("Энэ нь үлдсэн хоёр гурвалжны нийт талбай.", "That is the area of the other two triangles together."))],
             (com[0] + tail[0], com[1] + tail[1]),
             (f"$P$ ба $C$ цэгээс $AB$ шулуун хүртэлх зайг харьцуулаарай. ${vab}$-ийн дагуу шилжихэд энэ зай өөрчлөгдөхгүй.", f"Compare the distances of $P$ and $C$ from the line $AB$. Moving along ${vab}$ does not change this distance."),
             [f"Eq({S(ar[t])}, {s}*Abs({M(pp[0])}.row_join({M(pp[1])}).det()))" for pp in [{"PBC": (sub((1, 0), (x, y)), sub((0, 1), (x, y))), "PCA": ((x, y), (0, 1)), "PAB": ((x, y), (1, 0))}[t]]],
             fig=frame(pts, 180, (), ["AB", "BC", "CA", "PA", "PB", "PC"], "ABCP"))


# === Challenge ===============================================================
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Эхлээд цөөн алхам хийж, юу давтагдаж, юу хорогдож байгааг ажиглаарай.", "Try a few steps first and see what repeats and what cancels."),
         ("Векторын нийлбэрийн чанарыг ашиглан урт тооцоог тойрч гарна.", "Use the properties of vector sums to avoid a long calculation."),
         ("Нөхцөл бүрийг эхлэл цэгүүдийн жинлэсэн нийлбэр болгож бичнэ. Үл мэдэгдэх цэг хорогдох эсвэл давтагдах газрыг хайна.", "Write each condition as a weighted sum of the starting points. Look for the place where an unknown point cancels or comes back."))


@X.kind("multi-step", 4, [((1, 2), (4, 0), (3, 5), (-1, 3), 2025), ((2, 1), (-3, 4), (1, 6), (5, -2), 1000), ((0, 3), (5, 1), (-2, -4), (1, 1), 500)])
def _(a, b, c, p, n):
    x, seq = p, [p]
    for i in range(6):
        x = sub(k_(2, (a, b, c)[i % 3]), x)
        seq.append(x)
    assert seq[6] == p
    q, r = divmod(n, 6)
    e = seq[r]
    return P(f"{pts_([('A', a), ('B', b), ('C', c)])} цэгт гурван чулуу бий. Мэлхий чулуу бүрийг давж, нөгөө талд нь яг ижил зайд буудаг тул чулуу нь үсрэлтийн дундаж цэг болно. Тэр ${vc(*p)}$ цэгээс эхлэн $A$, $B$, $C$, $A$, $B$, $C$, $\\ldots$ дарааллаар үсэрнэ. ${n}$ үсрэлтийн дараа ямар цэгт байх вэ?",
             f"There are three stones at {pts_([('A', a), ('B', b), ('C', c)])}. A frog jumps over a stone and lands at the same distance on the other side, so the stone is the midpoint of the jump. It starts at ${vc(*p)}$ and jumps over $A$, $B$, $C$, $A$, $B$, $C$, $\\ldots$ in this order. At which point is it after ${n}$ jumps?", V(e),
             [(V(seq[(r + 1) % 6]), "one-more", ("Нэг үсрэлт илүү тооцжээ.", "This is one jump too many.")), (V(seq[(r - 1) % 6]), "one-less", ("Нэг үсрэлт дутуу тооцжээ.", "This is one jump too few.")), (V(p) if r else V(a), "start", ("Мэлхий эхлэл цэгтээ $6$ үсрэлт тутамд буцна. Үлдэгдлийг шалгаарай.", "The frog is back at the start after every $6$ jumps. Check the remainder.")), (V(seq[(r + 3) % 6]), "period-three", ("Үе нь $3$ биш, $6$ үсрэлт.", "The path repeats after $6$ jumps, not after $3$."))],
             (f"$A$, $B$, $C$ гурвыг давахад $P$ цэг $2C - 2B + 2A - P$ цэгт очно. Дахин гурван үсрэлт хийвэл $P$ цэгт буцаж ирнэ: зам $6$ үсрэлт тутамд давтагдана. ${n} = 6 \\cdot {q} + {r}$ тул эхний ${r}$ үсрэлтийг хийнэ: " + ", ".join(V(z) for z in seq[1:r + 1]) + f". Хариу ${vc(*e)}$.",
              f"Three jumps over $A$, $B$, $C$ take a point $P$ to $2C - 2B + 2A - P$. Three more bring it back to $P$, so the path repeats after every $6$ jumps. Since ${n} = 6 \\cdot {q} + {r}$, make the first ${r}$ jumps: " + ", ".join(V(z) for z in seq[1:r + 1]) + f". The answer is ${vc(*e)}$."),
             ("Эхлэл цэгийг $P$ гэж тэмдэглээд, хэд хэдэн үсрэлтийн дараах байрыг томьёогоор бичээрэй.", "Call the starting point $P$ and write its place after a few jumps as a formula."),
             [f"{M(e)} == " + {3: f"2*{M(a)}-2*{M(b)}+2*{M(c)}-{M(p)}", 4: f"{M(p)}+2*{M(b)}-2*{M(c)}", 2: f"{M(p)}+2*{M(b)}-2*{M(a)}"}[r], f"Eq(Mod({n}, 6), {r})"])


@X.kind("multi-step", 4, [([(3, 1), (-2, 5), (4, -3), (1, 1)],), ([(2, -1), (6, 3), (-4, 2), (5, 0), (-3, 6)],), ([(7, -4), (1, 3), (2, -5)],)])
def _(l):
    n, s = len(l), add(*l)
    r = k_(Q(1, 2), s)
    c = 2 ** n
    T = lambda h: table(h, [[f"${i+1}$", V(v)] for i, v in enumerate(l)])
    w = {3: ("гурван", "three"), 4: ("дөрвөн", "four"), 5: ("таван", "five")}[n]
    tot = [(0, 0)]
    for v in l:
        tot += [add(t, v) for t in tot]
    assert len(tot) == c and k_(Q(1, c), add(*tot)) == r
    return P(f"Төхөөрөмж хүснэгтийн {w[0]} хөдөлгүүртэй. Хөдөлгүүр бүрийг тусад нь асааж, унтрааж болох тул нийт ${c}$ хослол бий, бүгд унтраалттай хослол ч орно." + T(["Хөдөлгүүр", "Хүч, Н"]) + f"Хослол бүрийн тэнцүү үйлчлэгч хүчийг олоод, ${c}$ векторын дундаж векторыг бодвол ямар вектор гарах вэ?",
             f"A device has the {w[1]} engines of the table. Each can be switched on or off on its own, so there are ${c}$ combinations in all, including the one with every engine off." + T(["Engine", "Force, N"]) + f"The resultant force is found for each combination. What is the average of these ${c}$ vectors?", V(r),
             [(V(s), "all-on", ("Энэ нь бүх хөдөлгүүр ажиллах үеийн хүч.", "That is the force with all the engines on.")), (V(k_(Q(1, n), s)), "mean-force", ("Энэ нь хөдөлгүүрүүдийн хүчний дундаж, хослолуудын дундаж биш.", "That is the average of the engines' forces, not of the combinations.")), (V(k_(Q(1, c), s)), "count-once", ("Хүч бүр ганц хослолд биш, олон хослолд орно.", "Each force appears in many combinations, not in just one.")), (V(k_(c // 2, s)), "not-divided", ("Энэ нь бүх тэнцүү үйлчлэгчийн нийлбэр. Хослолын тоонд хуваах үлдсэн.", "That is the sum of all the resultants. It still has to be divided by their number."))],
             (f"Хүч бүр ${c}$ хослолын яг талд нь, өөрөөр хэлбэл ${c//2}$ хослолд орно. Бүх вектор нийлээд ${c//2} \\cdot {vc(*s)}$, дундаж нь ${ex(Q(1, 2))}{vc(*s)} = {vc(*r)}$.", f"Each force is on in exactly half of the ${c}$ combinations, that is, in ${c//2}$ of them. All the vectors add up to ${c//2} \\cdot {vc(*s)}$, and the average is ${ex(Q(1, 2))}{vc(*s)} = {vc(*r)}$."),
             (f"Хослол бүрийг бичих шаардлагагүй. Нэг хөдөлгүүр хэдэн хослолд асаалттай байх вэ?", "There is no need to list the combinations. In how many of them is one given engine on?"),
             [f"({'+'.join(M(v) for v in tot)})/{c} == {M(r)}"])


@X.kind("reverse", 4, [((7, 12), (-4, 3), (2, -1)), ((1, 7), (2, 5), (-3, 1)), ((0, -7), (5, -4), (1, 2))])
def _(a, b, c):
    p = k_(Q(1, 7), add(a, k_(2, b), k_(4, c)))
    mid = lambda u, v: k_(Q(1, 2), add(u, v))
    p1, p2 = mid(p, a), mid(mid(p, a), b)
    assert mid(p2, c) == p
    s = add(a, k_(2, b), k_(4, c))
    return P(f"{pts_([('A', a), ('B', b), ('C', c)])}. Цэг $P$ байрлалаас гарч $A$ хүртэлх зайн яг хагасыг, тэндээсээ $B$ хүртэлх зайн хагасыг, дараа нь $C$ хүртэлх зайн хагасыг шулуунаар туулаад яг $P$ дээр буцаж ирэв. $P$-ийн координатыг олоорой.",
             f"{pts_([('A', a), ('B', b), ('C', c)])}. A point starts at $P$ and moves halfway to $A$, from there halfway to $B$, and then halfway to $C$. It is back exactly at $P$. Find the coordinates of $P$.", V(p),
             [(V(k_(Q(1, 3), add(a, b, c))), "centroid", ("Медиануудын огтлолцлын цэгээс эхэлбэл буцаж ирэхгүй. Цэгүүдийн жин өөр өөр.", "Starting from the centroid the point does not come back. The three points have different weights.")), (V(k_(Q(1, 7), add(k_(4, a), k_(2, b), c))), "weights-reversed", ("Жинг эсрэгээр өгчээ. Хамгийн сүүлд $C$ рүү явсан тул $C$ хамгийн их жинтэй.", "The weights are in reverse order. The last move is towards $C$, so $C$ has the greatest weight.")),
              (V(p1), "after-first", ("Энэ нь эхний шилжилтийн дараах цэг.", "That is the point after the first move.")), (V(p2), "after-second", ("Энэ нь хоёр дахь шилжилтийн дараах цэг.", "That is the point after the second move."))],
             (f"Гурван шилжилтийн дараах цэг $\\frac{{1}}{{8}}P + \\frac{{1}}{{8}}A + \\frac{{1}}{{4}}B + \\frac{{1}}{{2}}C$. Үүнийг $P$-тэй тэнцүүлбэл $7P = A + 2B + 4C = {vc(*s)}$, эндээс $P = {vc(*p)}$.", f"After the three moves the point is $\\frac{{1}}{{8}}P + \\frac{{1}}{{8}}A + \\frac{{1}}{{4}}B + \\frac{{1}}{{2}}C$. Setting this equal to $P$ gives $7P = A + 2B + 4C = {vc(*s)}$, so $P = {vc(*p)}$."),
             ("Шилжилт бүрийг дундаж цэгийн томьёогоор $P$, $A$, $B$, $C$-ээр бичээрэй.", "Write each move with the midpoint formula, in terms of $P$, $A$, $B$ and $C$."),
             [f"((({M(p)}+{M(a)})/2+{M(b)})/2+{M(c)})/2 == {M(p)}"])


@X.kind("figure", 4, [(2, 3, 4), (1, 2, 3), (5, 4, 3)])
def _(p, q, r):
    s = p + q + r
    x, y = Q(q, s), Q(r, s)
    B_, C_ = (6, 0), (1.8, 4.2)
    pts = {"A": (0, 0), "B": B_, "C": C_, "P": (float(x) * 6 + float(y) * 1.8, float(y) * 4.2)}
    vab, vac = ov("AB"), ov("AC")
    z = Q(p, s)
    return P(f"$P$ цэг $ABC$ гурвалжны дотор оршино. $PBC$, $PCA$, $PAB$ гурвалжны талбайн харьцаа дарааллаараа ${p} : {q} : {r}$. ${ov('AP')} = x{vab} + y{vac}$ байх $(x,\\ y)$ хосыг олоорой.", f"The point $P$ is inside triangle $ABC$. The areas of triangles $PBC$, $PCA$ and $PAB$ are in the ratio ${p} : {q} : {r}$, in this order. Find the pair $(x,\\ y)$ for which ${ov('AP')} = x{vab} + y{vac}$.", V((x, y)),
             [(V((y, x)), "crossed", ("$x$, $y$-ийг сольжээ. $\\overrightarrow{AC}$-ийн коэффициент $P$ цэгээс $AB$ хүртэлх зайг тодорхойлно.", "$x$ and $y$ are swapped. The coefficient of $\\overrightarrow{AC}$ decides the distance of $P$ from $AB$.")), (V((z, x)), "shifted", ("Эхний хоёр хэсгийг авчээ. $PBC$-ийн талбай $x$ ч, $y$ ч биш, $1 - x - y$-д харгалзана.", "The first two parts were used. The area of $PBC$ goes with $1 - x - y$, not with $x$ or $y$.")), (V((Q(q, p), Q(r, p))), "over-first", ("Нийт талбайд биш, $PBC$-ийн талбайд хуваажээ.", "The areas were divided by the area of $PBC$, not by the whole area.")), (V((Q(1, 3), Q(1, 3))), "centroid", ("Энэ нь медиануудын огтлолцлын цэг, тэнд гурван талбай тэнцүү байна.", "That is the centroid, where the three areas are equal."))],
             (f"$PAB$ ба $ABC$ нийтлэг $AB$ суурьтай, $AB$-ээс $P$ хүртэлх зай $C$ хүртэлх зайн $y$ хэсэг. Тиймээс $y$ нь $PAB$-ийн эзлэх хэсэг: $y = {F1(r, s)}" + (f" = {ex(y)}" if y.q != s else "") + f"$. Үүнтэй адил $x$ нь $PCA$-ийн эзлэх хэсэг: $x = {F1(q, s)}" + (f" = {ex(x)}" if x.q != s else "") + "$.",
              f"$PAB$ and $ABC$ share the base $AB$, and the distance of $P$ from $AB$ is $y$ times that of $C$. So $y$ is the share of $PAB$: $y = {F1(r, s)}" + (f" = {ex(y)}" if y.q != s else "") + f"$. In the same way $x$ is the share of $PCA$: $x = {F1(q, s)}" + (f" = {ex(x)}" if x.q != s else "") + "$."),
             ("$y$ коэффициент $P$ цэгээс $AB$ хүртэлх зайд яаж нөлөөлөх вэ?", "How does the coefficient $y$ affect the distance of $P$ from $AB$?"),
             [f"Eq({S(p)}*{M((x, y))}.row_join(Matrix([1,0])).det()/({M(sub((1, 0), (x, y)))}.row_join({M(sub((0, 1), (x, y)))}).det()), -{r})", f"Eq({S(p)}*{M((x, y))}.row_join(Matrix([0,1])).det()/({M(sub((1, 0), (x, y)))}.row_join({M(sub((0, 1), (x, y)))}).det()), {q})"],
             fig=frame(pts, 180, (), ["AB", "BC", "CA", "PA", "PB", "PC"], "ABCP"))


def F1(a, b):
    return "\\frac{%s}{%s}" % (a, b)


@X.kind("figure", 4, [([(-6, -2), (-2, -6), (6, -4), (4, 4), (-4, 6)], "A"), ([(-4, -6), (4, -6), (6, 2), (0, 6), (-6, 2)], "C"), ([(-6, 4), (-4, -4), (2, -6), (6, 0), (2, 6)], "E")])
def _(v, t):
    i = "ABCDE".index(t)
    mids = [k_(Q(1, 2), add(v[j], v[(j + 1) % 5])) for j in range(5)]  # K = AB, L = BC, M = CD, N = DE, Q = EA
    nm_ = "KLMNQ"
    sg = {(i + j) % 5: (1 if j % 2 == 0 else -1) for j in range(5)}  # from the side that starts at the vertex, going round
    r = v[i]
    assert add(*[k_(sg[j], mids[j]) for j in range(5)]) == r
    order = [(i + j) % 5 for j in range(5)]
    form = "".join((" + " if sg[j] > 0 else " - ") + nm_[j] for j in order)[3:]
    prev, nxt = v[(i - 1) % 5], v[(i + 1) % 5]
    a1, a2 = mids[(i - 1) % 5], mids[i]
    near = sub(add(a1, a2), mids[(i + 2) % 5])
    return P(f"$ABCDE$ таван өнцөгтийн $AB$, $BC$, $CD$, $DE$, $EA$ талын дундаж цэгүүд нь дарааллаараа $K$, $L$, $M$, $N$, $Q$. Зурагт зөвхөн эдгээр дундаж цэгийг өгчээ. ${t}$ оройн координатыг олоорой.", f"The midpoints of the sides $AB$, $BC$, $CD$, $DE$, $EA$ of the pentagon $ABCDE$ are $K$, $L$, $M$, $N$, $Q$, in this order. The figure shows only these midpoints. Find the coordinates of the vertex ${t}$.", V(r),
             [(V(prev), "neighbour", (f"Энэ нь хөрш ${'ABCDE'[(i-1)%5]}$ орой.", f"That is the neighbouring vertex ${'ABCDE'[(i-1)%5]}$.")), (V(nxt), "neighbour2", (f"Энэ нь хөрш ${'ABCDE'[(i+1)%5]}$ орой.", f"That is the neighbouring vertex ${'ABCDE'[(i+1)%5]}$.")), (V(near), "three-only", ("Зөвхөн гурван дундаж цэгийг ашиглажээ. Таван дундаж цэг бүгд хэрэгтэй.", "Only three of the midpoints were used. All five are needed."))],
             (f"$2K = A + B$, $2L = B + C$, $2M = C + D$, $2N = D + E$, $2Q = E + A$. Тэмдгийг ээлжлүүлэн нэмбэл бусад орой хорогдож ${t} = {form} = {vc(*r)}$.", f"$2K = A + B$, $2L = B + C$, $2M = C + D$, $2N = D + E$, $2Q = E + A$. Adding them with alternating signs cancels the other vertices: ${t} = {form} = {vc(*r)}$."),
             (f"Дундаж цэг бүрийн тэнцэтгэлийг хоёр дахин авч бичээд, ${t}$-ээс бусад оройг зайлуулаарай.", f"Write twice each midpoint as a sum of two vertices and get rid of every vertex except ${t}$."),
             ["+".join(f"({sg[j]})*({M(v[j])}+{M(v[(j+1)%5])})/2" for j in range(5)) + f" == {M(r)}"],
             fig=plane(x=(-7, 7), y=(-7, 7), points=[(*map(int, m), c) for m, c in zip(mids, nm_)]))


PARTS = [A, B, CC, D, E_, F_, G_, H, X]
