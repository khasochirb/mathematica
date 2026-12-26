# -*- coding: utf-8 -*-
"""Probability and Statistics 1 · Counting principles.

Skill: count without listing everything: an ordered list or a tree when the
rule is irregular, multiplication for steps, addition for separate cases,
the restricted place first, the opposite case taken from the total, and
inclusion-exclusion when groups overlap.
What goes wrong: steps added or cases multiplied, the exponent and the base
swapped, a free place filled before the restricted one, cases that overlap or
leave something out, the wrong opposite of "at least two", the overlap counted
twice or taken away twice.
Can do it: reads a story or a picture nobody has given a formula for, decides
how to split it, counts, and checks the count in a second way.
Every answer is counted again by brute force in an assert.
"""
from itertools import combinations, permutations, product
from math import lcm, perm, prod

from bank_kit import WHY, P, Part, W, big, circle, geo_fig, note, plane, polygon, seg, table
from chart_kit import slots, spinner, tree, venn, venn3

UNIT, PREFIX = "counting-principles", "pst-ct"
TITLE = ("Тооллын зарчим", "Counting Principles")
BLURB = ("Эмх цэгцтэй жагсаалт ба модны схем, үржвэрийн ба нийлбэрийн зарчим, тохиолдлоор задлах, хязгаарлалт, гүйцээлтээр тоолох, оруулах-хасах зарчим.",
         "Organised lists and trees, the multiplication and addition principles, cases, restrictions, counting the opposite, and inclusion-exclusion.")
MASTERY = {
    "skill": ("Бүх боломжийг нэг бүрчлэн бичихгүйгээр, алгасахгүй, давхардуулахгүй тоолно.",
              "Count all the possibilities without writing out each one, missing nothing and counting nothing twice."),
    "mistakes": [
        ("Дараалсан алхмуудыг нэмэх, эсвэл салангид тохиолдлуудыг үржүүлэх.", "Adding steps that follow each other, or multiplying separate cases."),
        ("$3^4$ ба $4^3$-ийг солих: хэн нь хэдэн боломжтойг ялгахгүй байх.", "Swapping $3^4$ and $4^3$: not seeing who has how many possibilities."),
        ("Хязгаарлалттай байрыг хамгийн сүүлд бөглөх.", "Leaving the restricted place until last."),
        ("Тохиолдлууд давхцаж байгааг эсвэл дутуу байгааг шалгахгүй нэмэх.", "Adding cases without checking that they do not overlap and that none is missing."),
        ("«Дор хаяж хоёр» гэдгийн гүйцээлтийг «нэг ч үгүй» гэж авах.", "Taking “none” as the whole opposite of “at least two”."),
        ("Давхцлыг хасахгүй орхих, эсвэл хоёр удаа хасах.", "Not taking the overlap away, or taking it away twice."),
    ],
    "canDo": ("Томьёо нь өгөгдөөгүй бодлогыг алхам, тохиолдолд задалж тоолоод, хариугаа өөр аргаар шалгана.",
              "Split a problem that comes with no formula into steps and cases, count, and check the answer in another way."),
}
WHY.update({
    "added-stages": ("Алхмуудыг нэмжээ. Дараалсан алхмын боломжийн тоог үржүүлнэ.", "The steps were added. The numbers of possibilities of steps in a row are multiplied."),
    "multiplied-cases": ("Салангид тохиолдлуудыг үржүүлжээ. Тэдгээрийг нэмнэ.", "Separate cases were multiplied. They are added."),
    "swapped-power": ("Зэргийн суурь, илтгэгчийг сольжээ. Нэг алхамд хэдэн боломж байгаа нь суурь болно.", "The base and the exponent are swapped. The number of possibilities at one step is the base."),
    "times-not-power": ("Боломжийн тоог алхмын тоогоор үржүүлжээ. Алхам бүрийн боломжийг хооронд нь үржүүлнэ.", "The number of possibilities was multiplied by the number of steps. Multiply the possibilities of the steps together."),
    "no-condition": ("Энэ нь нөхцөлгүй үеийн нийт тоо.", "That is the total without the condition."),
    "opposite-count": ("Энэ нь эсрэг тохиолдлын тоо.", "That is the number of the opposite cases."),
    "one-case": ("Зөвхөн нэг тохиолдлыг тоолжээ.", "Only one of the cases was counted."),
    "repeats-counted": ("Давтагдахыг хориглосон нөхцөлийг тооцоогүй байна.", "The condition that nothing is repeated was not used."),
    "repeats-forbidden": ("Давтаж болохгүй гэж тооцжээ. Энд давтаж болно.", "Repeats were not allowed in this count. Here they are allowed."),
    "zero-first": ("$0$-ээр эхэлсэн бичлэгийг мөн тоолжээ.", "This also counts strings that begin with $0$."),
    "neighbour": ("Нэгээр зөрсөн байна. Тооллоо шалгаарай.", "This is one out. Check your count."),
    "too-few": ("Энэ нь хүрэлцэхгүй.", "That is not enough."),
    "too-many": ("Үүнээс цөөн байхад ч хүрэлцэнэ.", "Fewer are already enough."),
    "halfway": ("Энэ нь завсрын дүн. Асуусан тоо биш.", "That is a number from the middle of the work, not the one asked for."),
    "overlap-twice": ("Давхцлыг хоёр удаа тоолжээ. Нэг удаа хасах ёстой.", "The overlap was counted twice. It has to be taken away once."),
    "overlap-lost": ("Давхцлыг хоёр удаа хасжээ. Тэр хэсэг нэг удаа тоологдох ёстой.", "The overlap was taken away twice. It should still be counted once."),
    "only-overlap": ("Энэ нь зөвхөн давхцлын тоо.", "That is only the overlap."),
    "other-region": ("Энэ нь зургийн өөр хэсгийн тоо.", "That is the number in another part of the picture."),
    "order-ignored": ("Хоёр хүн байраа солиход өөр байрлал гарна.", "When the two people swap places, the seating is different."),
    "listed": ("Энэ тоо жагсаалтад аль хэдийн байна.", "This number is already in the list."),
})


# --- helpers ----------------------------------------------------------------
def N(v):
    return f"${big(v)}$"


def ws(*pairs):
    """Wrong values with their tags; a value that cannot be a count is dropped."""
    return [(N(p[0]), *p[1:]) for p in pairs if p[0] is not None and p[0] > 0]


def eq(a, v):
    return f"Eq({a}, {v})"


def lst(xs):
    return ", ".join(f"${x}$" for x in xs)


def ls1(xs):
    """A list that is one answer: $4,\\ 5,\\ 6$."""
    return "$" + ",\\ ".join(map(str, xs)) + "$"


def pw(n, k):
    return " \\cdot ".join([str(n)] * k)


def plus(xs):
    return " + ".join(map(str, xs))


def py(s):
    return s.replace(" \\cdot ", "*")


KW = {2: ("хоёр", "two"), 3: ("гурван", "three"), 4: ("дөрвөн", "four"), 5: ("таван", "five"), 6: ("зургаан", "six"), 7: ("долоон", "seven")}


def grid_fig(rows, marks=None, height=None):
    """Unit squares from strings, top row first: '#' a square, 'x' a shaded one, anything else nothing. marks: {(row, col): text}."""
    pts, objs = {}, []
    for r, line in enumerate(rows):
        for c, s in enumerate(line):
            if s in "#x":
                for i, (dx, dy) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
                    pts[f"q{r}_{c}_{i}"] = (c + dx, -r - 1 + dy)
                objs.append(polygon(*[f"q{r}_{c}_{i}" for i in range(4)], **({"fill": True} if s == "x" else {})))
    for (r, c), t in (marks or {}).items():
        pts[f"n{r}_{c}"] = (c + .5, -r - .5)
        objs.append(note(f"n{r}_{c}", t))
    return geo_fig(pts, objs, height=height or 30 * len(rows) + 30)


def cells(rows):
    return {(r, c) for r, line in enumerate(rows) for c, s in enumerate(line) if s == "#"}


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Жагсаалт ба модны схем", "Lists and trees"),
         ("Нэг хэсгийг тогтоож, нөгөөг нь дэс дараатай өөрчилж жагсаана. Модны схемийн навч бүр нэг үр дүн.", "Hold one part fixed and change the other in order. Every leaf of a tree is one result."),
         ("Бүх үр дүнг алгасахгүй, давхардуулахгүй жагсааж тоолох.", "List and count all the results, missing none and repeating none."),
         ("Жагсаалтаа толь бичиг шиг дэс дараатай бичнэ. Салбарын тоо жигд биш бол навчийг тоолно.", "Write the list in order, as in a dictionary. When the branches are uneven, count the leaves."))

_b, _h, _t = ("бууз", "buuz"), ("хуушуур", "khuushuur"), ("цуйван", "tsuivan")
_c, _w, _j = ("цай", "tea"), ("ус", "water"), ("шүүс", "juice")
_f, _k = ("жимс", "fruit"), ("бялуу", "cake")
MENU = [  # (dish, [drinks]) or (dish, [(drink, [desserts])]); a leaf is a bare (mn, en)
    [(_b, [_c, _w]), (_h, [_c, _w, _j]), (_t, [_c, _j])],
    [(_b, [_c, _w, _j]), (_h, [_c]), (_t, [_c, _w]), (("шөл", "soup"), [_w])],
    [(_b, [(_c, [_f, _k]), (_w, [_f])]), (_h, [(_c, [_f, _k]), (_w, [_f, _k]), (_j, [_f])])],
]


def subs(menu):
    return [b if isinstance(b[1], list) else (b, []) for b in menu]


def paths(menu, pre=()):
    return [p for name, sub in subs(menu) for p in (paths(sub, pre + (name,)) if sub else [pre + (name,)])]


def as_tree(menu):
    return [(None, name, as_tree(sub)) if sub else (None, name) for name, sub in subs(menu)]


def branches(menu):
    return sum(1 + branches(sub) for name, sub in subs(menu))


@A.kind("figure", 1, [(0, None, 7), (1, _c, 4), (2, _f, 5)])
def _(i, w, v):
    ps = paths(MENU[i])
    q = [p for p in ps if w is None or (w in p) == (i == 2)]
    assert len(q) == v
    L, B_, E_ = len(ps), len(MENU[i]), branches(MENU[i])
    ask = [("Нийт хэдэн өөр захиалга өгч болох вэ?", "How many different orders are possible?"),
           ("Цай ороогүй хэдэн захиалга байна вэ?", "How many of the orders have no tea?"),
           ("Жимс орсон хэдэн захиалга байна вэ?", "How many of the orders have fruit?")][i]
    per = [sum(p[0] == b[0] for p in q) for b in MENU[i]]
    return P(f"Гуанзны боломжит захиалгуудыг зурагт модны схемээр үзүүлэв. {ask[0]}", f"The tree in the figure shows the orders you can place in a canteen. {ask[1]}",
             N(v), ws((E_, "branches-not-leaves", ("Бүх салбарыг тоолжээ. Захиалга бүр эхнээсээ навч хүртэлх нэг зам.", "All the branches were counted. One order is one whole path from the start to a leaf.")),
                      (L, "no-condition"), (L - v, "opposite-count"),
                      (B_, "one-stage", ("Зөвхөн эхний алхмын салбарыг тоолжээ.", "Only the branches of the first step were counted.")),
                      (B_ * 3, "uneven-tree", ("Хоол бүрээс ижил тооны салбар гарахгүй тул шууд үржүүлж болохгүй.", "The dishes do not all have the same number of branches, so you cannot simply multiply."))),
             (f"Хоол бүрээс гарсан тохирох навчийг тоолъё: ${plus(per)} = {v}$.", f"Count the leaves that fit for each dish: ${plus(per)} = {v}$."),
             ("Салбарыг биш, модны төгсгөл дэх навчийг тоолоорой.", "Count the leaves at the ends, not the branches."), [eq("+".join(map(str, per)), v)], fig=tree(as_tree(MENU[i]), gap=1.9 if i == 2 else 2.2, dx=6 if i == 2 else 7))


RULE = [
    ("АБ", "AB", 3, lambda w: "11" not in w, ("Хоёр Б зэрэгцэж болохгүй.", "Two letters B may not stand next to each other."),
     lambda e: 1 if e[-1] == "1" else 2, ("А үсгээр төгссөн үг хоёр, Б үсгээр төгссөн үг нэг салбар ургуулна.", "A word ending in A grows two branches, a word ending in B grows one.")),
    ("АБ", "AB", 3, lambda w: "000" not in w and "111" not in w, ("Нэг үсэг гурван удаа дараалж болохгүй.", "No letter may stand three times in a row."),
     lambda e: 1 if e[-1] == e[-2] else 2, ("Сүүлийн хоёр үсэг нь ижил үг нэг, өөр үг хоёр салбар ургуулна.", "A word whose last two letters are equal grows one branch, any other word grows two.")),
    ("АБВ", "ABC", 2, lambda w: "11" not in w and "12" not in w, ("Б үсгийн дараа зөвхөн А бичнэ.", "After the letter B only A may be written."),
     lambda e: 1 if e[-1] == "1" else 3, ("Б үсгээр төгссөн үг нэг, бусад нь гурван салбар ургуулна.", "A word ending in B grows one branch, the others grow three.")),
]


@A.kind("figure", 2, [(0, 8), (1, 10), (2, 17)])
def _(i, v):
    mn, en, ln, ok, rule, grow, how = RULE[i]
    a = "012"[:len(mn)]
    words = lambda n: [w for w in map("".join, product(a, repeat=n)) if ok(w)]
    now = words(ln)
    assert len(words(ln + 1)) == v == sum(map(grow, now))

    def br(pre):
        out = []
        for ch in a:
            if ok(pre + ch):
                t = (mn[int(ch)], en[int(ch)])
                out.append((None, t, br(pre + ch)) if len(pre) + 1 < ln else (None, t))
        return out
    g = [grow(w) for w in now]
    return P(f"{', '.join(mn)} үсгээр «үг» бичнэ. {rule[0]} Энэ дүрэмд таарах {KW[ln][0]} үсэгтэй бүх «үг»-ийг зурагт модны схемээр үзүүлэв. Дүрэмд таарах {KW[ln + 1][0]} үсэгтэй хэдэн «үг» бичиж болох вэ?", f"“Words” are written with the letters {', '.join(en)}. {rule[1]} The tree in the figure shows all {KW[ln][1]}-letter words that keep to this rule. How many {KW[ln + 1][1]}-letter words keep to it?",
             N(v), ws((len(now) * len(a), "no-condition", ("Навч бүрээс ижил тооны салбар ургуулжээ. Зарим навчид дүрэм саад болно.", "Every leaf was given the same number of branches. The rule stops some of them.")),
                      (len(now), "halfway", ("Энэ нь зурагт байгаа навчийн тоо. Дахин нэг үсэг нэмнэ.", "That is the number of leaves in the figure. One more letter has to be added.")),
                      (len(a) ** (ln + 1), "no-condition", ("Дүрмийг огт тооцоогүй байна.", "The rule was not used at all."))),
             (f"Зурагт ${len(now)}$ навч байна. {how[0]} Нийт ${plus(g)} = {v}$.", f"The figure has ${len(now)}$ leaves. {how[1]} Together ${plus(g)} = {v}$."),
             ("Навч бүрийн дараа хэдэн үсэг бичиж болохыг олоорой.", "For each leaf, find how many letters may follow."), [eq("+".join(map(str, g)), v)], fig=tree(br(""), dx=5, gap=1.7 if i != 2 else 1.6))


@A.kind("find-the-mistake", 1, [(3, 201, (("021", "z"), ("120", "l"), ("202", "s"))), (4, 310, (("031", "z"), ("130", "l"), ("311", "s"))), (5, 302, (("032", "z"), ("203", "l"), ("303", "s")))])
def _(s, miss, bad):
    al = [n for n in range(100, 1000) if sum(map(int, str(n))) == s]
    show = [n for n in al if n != miss]
    assert miss in al and all((int(b) in show) == (t == "l") for b, t in bad)
    f = {"z": "zero-first", "l": "listed", "s": "digit-sum"}
    e = ("Энэ тооны цифрийн нийлбэр өөр байна.", "The digits of this number have a different sum.")
    h = miss // 100
    same = lst([n for n in al if n // 100 == h])
    return P(f"Ану цифрүүдийнхээ нийлбэр ${s}$ байх гурван оронтой бүх тоог багаас нь их рүү жагсаав: {lst(show)}. Тэр яг нэг тоог орхижээ. Ямар тоог орхисон бэ?", f"Anu listed all three-digit numbers whose digits add up to ${s}$, from the smallest up: {lst(show)}. She left out exactly one number. What number is missing?",
             N(miss), [(f"${b}$", f[t], e) if t == "s" else (f"${b}$", f[t]) for b, t in bad],
             (f"{W(h, 'ins')} эхэлсэн тоонууд: {same}. Эндээс ${miss}$ жагсаалтад алга.", f"The numbers that begin with ${h}$ are {same}. Of these ${miss}$ is not in the list."),
             ("Эхний цифрийг тогтоогоод, хоёр дахь цифрийг $0$-ээс эхлэн өсгөж шалгаарай.", "Hold the first digit fixed and let the second grow from $0$."), [eq("+".join(str(miss)), s)])


@A.kind("figure", 2, [(90, 8), (100, 10), (120, 13)])
def _(m, v):
    al = [(a, b, (m - 50 * a - 20 * b) // 10) for a in range(m // 50, -1, -1) for b in range((m - 50 * a) // 20, -1, -1)]
    assert len(al) == v == sum(50 * a + 20 * b + 10 * c == m for a, b, c in product(range(13), repeat=3))
    ks = range(m // 50, -1, -1)
    per = [sum(x[0] == a for x in al) for a in ks]
    T = table(["$50$ ₮", "$20$ ₮", "$10$ ₮"], [[f"${x}$" for x in r] for r in al[:3]] + [["…"] * 3])
    return P(f"Кассанд $50$, $20$, $10$ төгрөгийн дэвсгэрт олон бий. ${m}$ төгрөгийн хариултыг эдгээрээр хэдэн янзаар бүрдүүлж болох вэ? Дэвсгэртийн дараалал хамаагүй, аль нэгийг нь огт хэрэглэхгүй байж болно. Хүснэгтэд эмх цэгцтэй жагсаалтын эхлэлийг өгөв: дэвсгэрт бүрээс хэдийг авсныг бичсэн.{T}", f"A cash desk has plenty of notes of $50$, $20$ and $10$ tugriks. In how many ways can ${m}$ tugriks of change be made up from them? The order of the notes does not matter, and some kinds may be left out. The table shows how an organised list begins: how many of each note are taken.{T}",
             N(v), ws((per[-1], "one-case", ("Зөвхөн $50$ төгрөг ороогүй аргуудыг тоолжээ.", "Only the ways without a $50$ note were counted.")), (v - per[-1], "one-case", ("$50$ төгрөг ороогүй аргуудыг орхижээ.", "The ways without a $50$ note were left out.")), (v - 1, "neighbour"), (v + 1, "neighbour")),
             (f"$50$ төгрөгийн дэвсгэртийн тоог {lst(ks)} гэж тогтоовол харгалзан {lst(per)} арга гарна. Нийт ${plus(per)} = {v}$.", f"With {lst(ks)} notes of $50$ there are {lst(per)} ways. Together ${plus(per)} = {v}$."),
             ("$50$ төгрөгийн тоог тогтоогоод, $20$ төгрөг хэд байж болохыг тоолоорой. $10$ төгрөг үлдсэнийг нь нөхнө.", "Fix the number of $50$ notes and count how many $20$ notes there can be. The $10$ notes make up the rest."), [eq("+".join(f"floor(Rational({m}-50*{a},20))+1" for a in ks), v)])


@A.kind("multi-step", 2, [(2, "", 6), (3, "A", 10), (3, "", 20)])
def _(k, st, v):
    out, todo = [], [st]
    while todo:
        s = todo.pop()
        if k in (s.count("A"), s.count("B")):
            out.append(s)
        else:
            todo += [s + "A", s + "B"]
    assert len(out) == v
    a = sum(s.count("A") == k for s in out)
    most = 2 * k - 1
    full = sum(len(s) == most for s in out)
    by = [sum(len(s) == n for s in out) for n in range(k, most + 1)]
    ex = (" Эхний үеийг Ану хожсон.", " Anu won the first game.") if st else ("", "")
    bl = lst(range(k, most + 1))
    ch = "+".join((f"binomial({n - 2},{k - 2})+binomial({n - 2},{k - 1})" if st else f"2*binomial({n - 1},{k - 1})") for n in range(k, most + 1))
    return P(f"Ану, Бат хоёр ширээний теннис тоглоно. Үе бүрд нэг нь хожно. {KW[k][0].capitalize()} үеийг түрүүлж хожсон нь ялж, тоглолт шууд дуусна.{ex[0]} Үе бүрийг хэн хожсоныг дарааллаар нь бичвэл тоглолт хэдэн янзаар өрнөж болох вэ?", f"Anu and Bat play table tennis. Somebody wins every game. The first to win {KW[k][1]} games wins the match, and the match ends at once.{ex[1]} In how many ways can the match go, if we write down in order who won each game?",
             N(v), ws((2 ** (most - len(st)), "no-condition", ("Ялагч тодорсны дараа тоглолт үргэлжлэхгүй.", "The match does not go on after somebody has won.")), (a, "one-case", ("Зөвхөн Ану ялах тоглолтуудыг тоолжээ.", "Only the matches that Anu wins were counted.")),
                      (full, "one-case", (f"Зөвхөн {KW[most][0]} үетэй тоглолтуудыг тоолжээ.", f"Only the matches of {KW[most][1]} games were counted.")), (v - a, "one-case", ("Зөвхөн Бат ялах тоглолтуудыг тоолжээ.", "Only the matches that Bat wins were counted."))),
             (f"Модны схемийг хэн нэг нь {KW[k][0]} үе хожих хүртэл ургуулна. {bl} үетэй тоглолт харгалзан {lst(by)} янз. Нийт ${plus(by)} = {v}$.", f"Let the tree grow until somebody has won {KW[k][1]} games. There are {lst(by)} matches with {bl} games. Together ${plus(by)} = {v}$."),
             ("Модны схем зураарай. Хэн нэг нь ялмагц тэр салбар дуусна.", "Draw a tree. A branch stops as soon as somebody has won."), [eq(ch, v)])


SPIN = [([2, 3, 4, 6], lambda a, b: b % a == 0, ("Хоёр дахь тоо нь эхний тоонд хуваагдах", "the second number is divisible by the first"), 7),
        ([1, 2, 3, 5, 8], lambda a, b: (a + b) % 2 == 0, ("Хоёр тооны нийлбэр тэгш байх", "the sum of the two numbers is even"), 13),
        ([1, 2, 3, 4, 6], lambda a, b: a * b > 10, ("Хоёр тооны үржвэр $10$-аас их байх", "the product of the two numbers is greater than $10$"), 10)]


@A.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    L, ok, q, v = SPIN[i]
    n = len(L)
    per = [sum(ok(a, b) for b in L) for a in L]
    nod = sum(ok(a, b) for a in L for b in L if a != b)
    assert sum(per) == v
    return P(f"Зурагт үзүүлсэн эргэгчийг хоёр удаа эргүүлж, гарсан хоёр тоог дарааллаар нь бичнэ. {q[0]} хэдэн үр дүн байна вэ?", f"The spinner in the figure is spun twice, and the two numbers are written down in order. In how many of the results is it true that {q[1]}?",
             N(v), ws((n * n, "no-condition"), (nod, "one-case", ("Хоёр удаад ижил тоо гарах үр дүнг орхижээ.", "The results with the same number twice were left out.")), (n * n - v, "opposite-count"), (v + 1, "neighbour")),
             (f"Эхний тоо {lst(L)} бол тохирох хоёр дахь тоо харгалзан {lst(per)} ширхэг. Нийт ${plus(per)} = {v}$.", f"If the first number is {lst(L)}, there are {lst(per)} second numbers that fit. Together ${plus(per)} = {v}$."),
             ("Эхний тоо бүрд хэдэн хоёр дахь тоо тохирохыг бичээрэй.", "For each first number, write how many second numbers fit."), [eq("+".join(map(str, per)), v)], fig=spinner([(str(x), 360 / n) for x in L]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Үржвэрийн зарчим", "The multiplication principle"),
         ("Дараалсан алхам бүрийн боломжийн тоог хооронд нь үржүүлнэ.", "Multiply the numbers of possibilities of the steps."),
         ("Ажлыг алхамд задалж, үр дүнгийн тоог үржвэрээр олох.", "Split a task into steps and find the number of results as a product."),
         ("Алхам бүрд нэг нүд зурж, боломжийн тоог нь бичээд үржүүлнэ. Нэг алхмын боломжийн тоо өмнөх алхмаас хамаарахгүй байх ёстой.", "Draw one box for each step, write the number of possibilities in it and multiply. That number must not depend on the earlier steps."))


@B.kind("reverse", 1, [(5, 4), (7, 3), (6, 9)])
def _(m, s):
    v = m * s
    return P(f"Гуанзны багц нэг шөл, нэг хоёрдугаар хоолноос бүрдэнэ. Цэсэд нэг шинэ шөл нэмбэл багцын тоо {W(m, 'ins')}, харин оронд нь нэг шинэ хоёрдугаар хоол нэмбэл {W(s, 'ins')} нэмэгдэнэ. Одоо хэдэн өөр багц байгаа вэ?", f"A set lunch is one soup and one main dish. One more soup on the menu would give ${m}$ more sets. One more main dish instead would give ${s}$ more sets. How many different sets are there now?",
             N(v), ws((m + s, "added-stages"), ((m + 1) * (s + 1), "after-change", ("Шинэ шөл, шинэ хоёрдугаар хоолыг хоёуланг нь нэмсэн үеийн тоо байна.", "That is the number after both new dishes are added.")), (v + m, "after-change", ("Шинэ шөл нэмсний дараах тоо байна. Одоогийн тоог асуусан.", "That is the number after the new soup is added. The question is about now.")), (v + s, "after-change", ("Шинэ хоёрдугаар хоол нэмсний дараах тоо байна.", "That is the number after the new main dish is added."))),
             (f"Шинэ шөл хоёрдугаар хоол бүртэй нэг багц болох тул хоёрдугаар хоол ${m}$ янз. Үүнтэй адил шөл ${s}$ янз. Багцын тоо ${s} \\cdot {m} = {v}$.", f"The new soup makes one set with each main dish, so there are ${m}$ main dishes. In the same way there are ${s}$ soups. The number of sets is ${s} \\cdot {m} = {v}$."),
             ("Шинэ шөл хэдэн хоолтой хослох вэ?", "With how many main dishes can the new soup be paired?"), [eq(f"({s}+1)*{m}-{v}", m), eq(f"{s}*({m}+1)-{v}", s)])


TRAP = [(4, 3, ("Өөр өөр хүнд бичсэн $4$ захидлыг $3$ шуудангийн хайрцагт хийнэ. Захидал бүрийг дурын хайрцагт хийж болно, хайрцаг хоосон үлдэж ч болно. Үүнийг хэдэн янзаар хийж болох вэ?", "$4$ letters to different people are dropped into $3$ different post boxes. Each letter may go into any box, and a box may stay empty. In how many ways can this be done?"),
         ("Захидал бүр $3$ боломжтой", "Each letter has $3$ possibilities")),
        (5, 2, ("$5$ сурагч тус бүр шатар, бүжиг гэсэн $2$ дугуйлангийн яг нэгэнд бүртгүүлнэ. Аль нэг дугуйлан хүнгүй үлдэж болно. Хэн хаана бүртгүүлснийг ялгавал хэдэн янз байх вэ?", "Each of $5$ pupils signs up for exactly one of $2$ clubs, chess or dance. A club may stay empty. In how many ways can this happen, if we look at who signs up where?"),
         ("Сурагч бүр $2$ боломжтой", "Each pupil has $2$ possibilities")),
        (3, 6, ("$3$ зочин $6$ өрөөтэй буудалд ирэв. Зочин бүр дурын өрөөнд орж болно, хэд хэдэн зочин нэг өрөөнд ч орж болно. Зочдыг өрөөнүүдэд хэдэн янзаар байрлуулж болох вэ?", "$3$ guests come to a hostel with $6$ rooms. Each guest may take any room, and several guests may share a room. In how many ways can the guests be placed?"),
         ("Зочин бүр $6$ боломжтой", "Each guest has $6$ possibilities"))]


@B.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    n, k, st, why = TRAP[i]
    v = k ** n
    assert v == len(list(product(range(k), repeat=n)))
    return P(*st, N(v), ws((n ** k, "swapped-power"), (n * k, "times-not-power"), (n + k, "added-stages"), (v - 1, "neighbour")),
             (f"{why[0]}: ${pw(k, n)} = {v}$.", f"{why[1]}: ${pw(k, n)} = {v}$."),
             ("Нэг алхамд юуг шийдэж байна вэ? Тийм шийдвэрийг хэдэн удаа гаргах вэ?", "What is decided in one step? How many times is that decision made?"), [eq(f"{k}**{n}", v)])


@B.kind("multi-step", 2, [(72, ((2, 3), (3, 2))), (360, ((2, 3), (3, 2), (5, 1))), (1200, ((2, 4), (3, 1), (5, 2)))])
def _(n, fs):
    v = prod(e + 1 for _, e in fs)
    assert prod(p ** e for p, e in fs) == n and v == sum(n % d == 0 for d in range(1, n + 1))
    fac = " \\cdot ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in fs)
    r = " \\cdot ".join(str(e + 1) for _, e in fs)
    return P(f"${n}$ тоог анхны тоон үржигдэхүүнд задлаад, түүний натурал хуваагчийн тоог жагсаахгүйгээр олоорой. $1$ ба ${n}$ өөрөө бас хуваагч.", f"Write ${n}$ as a product of primes and use it to find, without a list, how many natural numbers divide it. Count $1$ and ${n}$ too.",
             N(v), ws((prod(e for _, e in fs), "zero-exponent", ("Илтгэгч $0$ байж бас болно. Хуваагчид тухайн анхны тоо огт орохгүй байж болно.", "The exponent can also be $0$: a divisor need not contain that prime at all.")), (sum(e + 1 for _, e in fs), "added-stages", ("Анхны тоо бүрийн боломжийг нэмжээ. Үржүүлнэ.", "The possibilities of the primes were added. They are multiplied.")), (v - 2, "ends-lost", (f"$1$ ба {W(n, 'acc')} орхижээ.", f"$1$ and ${n}$ were left out.")), (sum(e for _, e in fs), "added-stages")),
             (f"${n} = {fac}$. Хуваагч бүр эдгээр анхны тооны зэргүүдийн үржвэр, илтгэгч нь $0$-ээс эхэлнэ. Илтгэгчийн боломж: ${r} = {v}$.", f"${n} = {fac}$. Every divisor is a product of powers of these primes, with exponents that start from $0$. The possibilities for the exponents: ${r} = {v}$."),
             ("Хуваагч байгуулна гэдэг нь анхны тоо бүрийн илтгэгчийг тогтоох явдал.", "To build a divisor, decide the exponent of each prime."), [eq(f"divisor_count({n})", v), eq(py(r), v)])


BR = [("(a + b)(c + d + e)(x + y + z + t)", (2, 3, 4), None), ("(a + b)(c + d)(x + y)(u + v + w)", (2, 2, 2, 3), None), ("(a + b + c)(x + y + z)(u + v)", (3, 3, 2), "a")]


@B.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    t, sz, w = BR[i]
    gs = [g.split(" + ") for g in t.strip("()").split(")(")]
    assert tuple(map(len, gs)) == sz
    terms = list(product(*gs))
    v = sum(w is None or w in p for p in terms)
    r = " \\cdot ".join(map(str, sz if w is None else sz[1:]))
    assert v == eval(py(r))
    q = ("Гишүүдийг бичихгүйгээр хэдэн гишүүн гарахыг олоорой.", "Without writing the terms out, find how many there are.") if w is None else ("Гарах гишүүдийн хэд нь $a$ үржигдэхүүнтэй вэ? Гишүүдийг бичих шаардлагагүй.", "How many of the terms contain the factor $a$? You do not have to write them out.")
    return P(f"${t}$ үржвэрийн бүх хаалтыг нээнэ. {q[0]}", f"All the brackets in ${t}$ are multiplied out. {q[1]}",
             N(v), ws((sum(sz), "added-stages"), (len(terms), "no-condition", ("Энэ нь бүх гишүүний тоо.", "That is the number of all the terms.")), (len(sz), "one-stage", ("Хаалтын тоог бичжээ.", "That is the number of brackets.")), (prod(sz[:-1]), "one-stage", ("Сүүлийн хаалтыг орхижээ.", "The last bracket was left out."))),
             (("Гишүүн бүрд хаалт бүрээс нэг үсэг орно: " if w is None else "Эхний хаалтаас зөвхөн $a$-г, үлдсэн хаалтуудаас дурын нэг үсгийг авна: ") + f"${r} = {v}$.", ("Every term takes one letter from each bracket: " if w is None else "Take only $a$ from the first bracket and any letter from each of the others: ") + f"${r} = {v}$."),
             ("Нэг гишүүнд хаалт бүрээс хэдэн үсэг орох вэ?", "How many letters does one term take from each bracket?"), [eq(py(r), v)])


PAT = [("xyyx", 10), ("xyxz", 10), ("xxyzz", 5)]


@B.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    p, d = PAT[i]
    L, k, z = len(p), len(set(p)), d == 10
    v = sum(len(set(t)) == k and t[0] != 0 for t in product(range(10) if z else range(1, 6), repeat=k))  # t[0] is the digit of x, the first place
    f = ([9, 9, 8] if z else [5, 4, 3])[:k]
    r = " \\cdot ".join(map(str, f))
    assert v == prod(f)
    dg = ("", "") if z else (" Зөвхөн $1$, $2$, $3$, $4$, $5$ цифрийг хэрэглэнэ.", " Only the digits $1$, $2$, $3$, $4$, $5$ are used.")
    return P(f"Зурагт {KW[L][0]} оронтой тооны загварыг өгөв. Ижил үсэг ижил цифрийг, өөр үсэг өөр цифрийг орлоно.{dg[0]} Энэ загварт таарах {KW[L][0]} оронтой хэдэн тоо байдаг вэ?", f"The figure shows a pattern for a {KW[L][1]}-digit number. Equal letters stand for equal digits and different letters for different digits.{dg[1]} How many {KW[L][1]}-digit numbers fit the pattern?",
             N(v), ws((9 * 10 ** (k - 1) if z else 5 ** k, "repeats-counted", ("Өөр үсэг өөр цифр байх ёстойг тооцоогүй байна.", "Different letters must stand for different digits. That was not used.")), (9 * 10 ** (L - 1) if z else 5 ** L, "no-condition", ("Энэ нь загваргүй үеийн бүх тоо.", "That is the number of all such numbers without the pattern.")), (perm(9, k) if z else None, "zero-never", ("$0$-ийг огт хэрэглээгүй байна. Эхнийхээс бусад оронд $0$ байж болно.", "The digit $0$ was never used. It may stand anywhere except first.")), (sum(f), "added-stages")),
             (f"Загварт ${k}$ өөр үсэг байна, давтагдсан үсэг шинэ боломж нэмэхгүй. {'Эхний цифр $0$ биш, дараагийнх нь өмнөхөөсөө өөр' if z else 'Өөр үсгийн цифр өөр'}: ${r} = {v}$.", f"The pattern has ${k}$ different letters, and a repeated letter adds no new possibility. {'The first digit is not $0$, and each new letter needs a new digit' if z else 'Each new letter needs a new digit'}: ${r} = {v}$."),
             ("Өөр үсэг бүрд нэг алхам хийнэ. Давтагдсан үсэг аль хэдийн тогтсон.", "Take one step for each different letter. A repeated letter is already fixed."), [eq(py(r), v)], fig=slots(list(p)))


def bulbs(row):
    """Bulbs in a box: True = lit (shaded), False = off, or a letter (mn, en) inside."""
    def draw(k):
        pts, objs = {}, []
        for i, (x, y) in enumerate(((-1, -1), (2 * len(row) - 1, -1), (2 * len(row) - 1, 1), (-1, 1))):
            pts[f"b{i}"] = (x, y)
        objs.append(polygon("b0", "b1", "b2", "b3"))
        for i, s in enumerate(row):
            pts[f"o{i}"], pts[f"t{i}"] = (2 * i, 0), (2 * i, 0)
            objs.append(circle(f"o{i}", .62, **({"fill": True} if s is True else {})))
            if isinstance(s, tuple):
                objs.append(note(f"t{i}", s[k]))
        return geo_fig(pts, objs, height=80)
    return draw(0), draw(1)


@B.kind("reverse", 3, [(2, 35, 6), (2, 100, 7), (3, 60, 4)])
def _(b, need, v):
    assert b ** v >= need > b ** (v - 1)
    st = ("Самбарын чийдэн бүр асаалттай эсвэл унтраалттай байна. Зурагт гурван чийдэнтэй самбарын нэг дохиог үзүүлэв, будсан нь асаалттай чийдэн.", "Each bulb of a signal board is on or off. The figure shows one signal of a board with three bulbs, and the shaded bulb is on.") if b == 2 else ("Самбарын чийдэн бүр улаан (У), ногоон (Н) өнгөөр асна эсвэл унтраалттай байна. Зурагт гурван чийдэнтэй самбарын нэг дохиог үзүүлэв, сүүлийн чийдэн нь унтраалттай.", "Each bulb of a signal board is red (R), green (G) or off. The figure shows one signal of a board with three bulbs, and the last bulb is off.")
    q = ("Монгол цагаан толгойн $35$ үсэг бүрд өөр дохио оноохын тулд", "What is the smallest number of bulbs that gives a different signal to each of the $35$ letters of the Mongolian alphabet?") if need == 35 else (f"${need}$ ажилтан бүрд өөр дохио оноохын тулд", f"What is the smallest number of bulbs that gives a different signal to each of ${need}$ workers?")
    lo = b ** (v - 1)
    return P(f"{st[0]} Бүх чийдэн унтарсныг мөн дохио гэж үзнэ. {q[0]} самбар хамгийн цөөндөө хэдэн чийдэнтэй байх вэ?", f"{st[1]} All bulbs off is a signal too. {q[1]}",
             N(v), ws((v - 1, "too-few", (f"${v - 1}$ чийдэн ${b}^{v - 1} = {lo}$ дохио л өгнө.", f"${v - 1}$ bulbs give only ${b}^{v - 1} = {lo}$ signals.")), (-(-need // b), "times-not-power", ("Чийдэн нэмэх бүрд дохионы тоо нэмэгдэх биш, үржигдэнэ.", "Each new bulb multiplies the number of signals. It does not add to it.")), (v + 1, "too-many")),
             (f"$n$ чийдэн $b^n$ дохио өгнө, энд $b = {b}$. ${b}^{v - 1} = {lo}$ хүрэлцэхгүй, ${b}^{v} = {b ** v}$ хүрэлцэнэ. Хариу ${v}$.", f"$n$ bulbs give $b^n$ signals, here $b = {b}$. ${b}^{v - 1} = {lo}$ is not enough, ${b}^{v} = {b ** v}$ is. The answer is ${v}$."),
             ("Чийдэн нэгээр нэмэгдэхэд дохионы тоо хэд дахин өсөх вэ?", "By what factor does the number of signals grow with one more bulb?"), [f"{b}**{v} >= {need}", f"{b}**({v}-1) < {need}"], fig=bulbs([False, True, False] if b == 2 else [("У", "R"), ("Н", "G"), False]))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Нэмэх үү, үржүүлэх үү", "Add or multiply"),
         ("«Дараа нь» гэвэл үржүүлнэ, «эсвэл» гэвэл нэмнэ. Нэмэхийн өмнө тохиолдлууд давхцахгүй, дутуугүйг шалгана.", "“And then” multiplies, “or” adds. Before adding, check that the cases do not overlap and that none is missing."),
         ("Бодлогыг салангид тохиолдолд задалж, тохиолдол бүрийг үржвэрээр тоолоод нэмэх.", "Split a problem into separate cases, count each as a product and add."),
         ("Нэг шинжээр (урт, эхний цифр, хэмжээ) задалж, тохиолдол бүрийг тусад нь тоолоод нэмнэ.", "Split by one feature (length, first digit, size), count each case on its own and add."))


@C.kind("stripped-drill", 1, [((3, 4), (2, 5), "or"), ((5, 3), (4, 2), "and"), ((6, 2), (3, 4), "two")])
def _(p, q, w):
    (a, b), (c, d) = p, q
    T = [table(h, [[r, f"${x}$", f"${y}$"] for r, (x, y) in zip(rs, (p, q))]) for h, rs in (
        (["Үзвэр", "Нэрийн тоо", "Нэр бүрийн цагийн тоо"], ["Кино", "Жүжиг"]), (["Show", "Titles", "Times for each"], ["Film", "Play"]))]
    m, full = f"{a} \\cdot {b} \\cdot {c} \\cdot {d}", f"{a} \\cdot {b} + {c} \\cdot {d}"
    k = {"or": full, "and": m, "two": f"{a} \\cdot {b} + {c} \\cdot {d - 1}"}[w]
    st = {"or": ("Бат амралтын өдөр ганц үзвэр үзнэ.", "On his day off Bat will see just one show."),
          "and": ("Бат бямба гарагт нэг кино, ням гарагт нэг жүжиг үзнэ. Хоёр өдрийн хуваарь ижил.", "Bat will see one film on Saturday and one play on Sunday. Both days have the same programme."),
          "two": ("Бат ганц үзвэр үзнэ. Жүжиг бүрийн нэг цагийн тасалбар дуусчээ.", "Bat will see just one show. For every play the tickets for one of its times are sold out.")}[w]
    wrong = [(f"${m}$", "multiplied-cases", ("Ганц үзвэр үзэх тул кино, жүжгийн тоог үржүүлэхгүй.", "He sees only one show, so films and plays are not multiplied.")),
             (f"${full}$", "added-stages" if w == "and" else "no-condition", ("Хоёр үзвэрийг дараалан үзэх тул нэмэхгүй, үржүүлнэ.", "He sees one show after the other, so the counts are multiplied, not added.") if w == "and" else ("Дууссан тасалбарыг тооцоогүй байна.", "The sold-out times were not used.")),
             (f"$({a} + {c}) \\cdot ({b} + {d})$", "mixed-cases", ("Киног жүжгийн цагтай хослуулсан байна.", "This pairs films with the times of plays.")),
             (f"${a} + {b} + {c} + {d}$", "added-stages", ("Нэр ба цаг хоёр дараалсан алхам тул үржүүлнэ.", "Title and time are two steps, so they are multiplied."))]
    why = {"or": ("Кино эсвэл жүжиг гэсэн хоёр салангид тохиолдол. Тохиолдол бүрд нэр, цагийн тоог үржүүлнэ", "Film or play: two separate cases. In each, multiply titles by times"),
           "and": ("Кино, дараа нь жүжиг гэсэн дараалсан алхмууд", "A film and then a play are steps in a row"),
           "two": (f"Жүжиг бүрд ${d} - 1 = {d - 1}$ цаг үлдэнэ. Кино, жүжгийн тохиолдлыг нэмнэ", f"Every play has ${d} - 1 = {d - 1}$ times left. Add the cases of film and play")}[w]
    return P(f"Хүснэгтэд соёлын төвийн нэг өдрийн үзвэрийг өгөв. {st[0]} Үзвэрийн нэр, цагийг нь ялгавал хэдэн боломж байгааг олох илэрхийллийг бичээрэй. Утгыг нь бодох шаардлагагүй.{T[0]}", f"The table lists one day's shows at a culture centre. {st[1]} Titles and times both matter. Write the expression that counts his possibilities. Do not work out its value.{T[1]}",
             f"${k}$", wrong, (f"{why[0]}: ${k}$.", f"{why[1]}: ${k}$."),
             ("Нэг үзвэр үү, хоёр үзвэр үү? «Эсвэл», «дараа нь» хоёрын аль нь тохирох вэ?", "One show or two? Does “or” fit, or “and then”?"), [eq(py(k), sum(1 for _ in product(range(a), range(b), range(c), range(d))) if w == "and" else a * b + c * (d - (w == "two")))])


NET = [({"A": (0, 0), "P": (3.5, 1.9), "Q": (3.5, -1.9), "R": (7, 0), "B": (10.5, 0)}, "AP AQ PQ PR QR RB QB", 5),
       ({"A": (0, 0), "P": (3.5, 1.9), "Q": (3.5, -1.9), "R": (7, 0), "B": (10.5, 0)}, "AP AQ PQ PR QR PB RB QB", 6),
       ({"A": (0, 0), "P": (3.2, 1.9), "Q": (3.2, -1.9), "R": (7.3, 1.9), "S": (7.3, -1.9), "B": (10.5, 0)}, "AP AQ PQ PR QR QS RS RB SB", 8)]


def routes(es, end="B", start="A"):
    return 1 if start == end else sum(routes(es, end, e[1]) for e in es if e[0] == start)


@C.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    pts, es, v = NET[i]
    es = es.split()
    assert routes(es) == v
    cnt = {p: routes(es, p) for p in pts if p not in "AB"}
    into = [e[0] for e in es if e[1] == "B"]
    say = ", ".join(f"${p}$: ${n}$" for p, n in cnt.items())
    s = plus(cnt[p] for p in into)
    return P("Зурагт нэг чиглэлтэй замуудыг үзүүлэв. Зөвхөн сумны дагуу явна. $A$ хотоос $B$ хотод хэдэн өөр маршрутаар хүрч болох вэ?", "The figure shows one-way roads. You may drive only along the arrows. How many different routes lead from town $A$ to town $B$?",
             N(v), ws((len(es), "roads-not-routes", ("Замын хэсгүүдийг тоолжээ. Нэг маршрут хэд хэдэн хэсгээс бүрдэнэ.", "The single roads were counted. One route is made of several of them.")), (routes([e for e in es if e != "PQ"]), "one-case", ("$P$ хотоос $Q$ хот руу явдаг замыг орхижээ.", "The road from $P$ to $Q$ was left out.")), (len(into), "one-stage", ("$B$ хотод ирдэг сүүлийн замуудыг л тоолжээ.", "Only the last roads into $B$ were counted."))),
             (f"$A$ хотоос хот бүрд хүрэх маршрутын тоог дараалан олно. {say}. $B$ хотод {lst(into)} хотоос ирнэ: ${s} = {v}$.", f"Find the number of routes from $A$ to each town in turn. {say}. Roads come into $B$ from {lst(into)}: ${s} = {v}$."),
             ("Хот бүрд $A$ хотоос хэдэн янзаар хүрэхийг дэргэд нь бичээрэй. Тухайн хот руу зам нь ордог хотуудын дэргэд бичсэн тоог нэмнэ.", "Write next to each town in how many ways it can be reached. For each town, add the numbers written next to the towns whose roads lead into it."), [eq(s, v)],
             fig=geo_fig(pts, [seg(e[0], e[1], arrows=1) for e in es], show=list(pts), height=190))


@C.kind("multi-step", 2, [(64, 119, 0), (250, 642, 0), (143, 321, 1)])
def _(n, t, rev):
    """Pages 1..n take t digits; rev: t is given and n is asked."""
    assert t == sum(len(str(x)) for x in range(1, n + 1))
    m = len(str(n))
    lo = 10 ** (m - 1)
    size = [9 * 10 ** (d - 1) for d in range(1, m)] + [n - lo + 1]
    dig = [c * d for d, c in enumerate(size, 1)]
    ex = ("Жишээ нь $12$, $13$ гэсэн хоёр дугаарт $4$ цифр бий.", "For example, the two numbers $12$ and $13$ have $4$ digits.")
    ch = [eq("+".join(f"{c}*{d}" for d, c in enumerate(size, 1)), t)]
    if rev:
        rest = t - sum(dig[:-1])
        assert m == 3 and rest % 3 == 0 and 99 + rest // 3 == n
        return P(f"Номын нүүрүүдийг $1$-ээс эхлэн дараалан дугаарлахад нийт ${t}$ цифр бичжээ. {ex[0]} Ном хэдэн нүүртэй вэ?", f"The pages of a book are numbered in order from $1$, and ${t}$ digits are written in all. {ex[1]} How many pages has the book?",
                 N(n), ws((t // 3, "all-longest", ("Бүх дугаарыг гурван оронтой гэж үзжээ. Нэг, хоёр оронтой дугаар ч бий.", "Every number was taken to have three digits. There are one-digit and two-digit numbers too.")), (rest // 3, "one-case", ("Зөвхөн гурван оронтой дугаартай нүүрийг тоолжээ.", "Only the pages with three-digit numbers were counted.")), (rest, "halfway", ("Энэ нь гурван оронтой дугааруудад бичсэн цифрийн тоо.", "That is the number of digits in the three-digit numbers."))),
                 (f"Нэг оронтой $9$ дугаарт $9$ цифр, хоёр оронтой $90$ дугаарт $90 \\cdot 2 = 180$ цифр орно. Үлдсэн нь ${t} - 189 = {rest}$ цифр, өөрөөр хэлбэл гурван оронтой ${rest} \\div 3 = {rest // 3}$ дугаар. $99 + {rest // 3} = {n}$.", f"The $9$ one-digit numbers take $9$ digits and the $90$ two-digit numbers take $90 \\cdot 2 = 180$. That leaves ${t} - 189 = {rest}$ digits, which makes ${rest} \\div 3 = {rest // 3}$ three-digit numbers. $99 + {rest // 3} = {n}$."),
                 ("Нэг, хоёр оронтой дугааруудад хэдэн цифр орохыг эхлээд олоорой.", "First find how many digits the one-digit and two-digit numbers take."), ch)
    nm = (["нэг", "хоёр", "гурван"], ["one", "two", "three"])
    mn = ", ".join(f"{nm[0][d]} оронтой дугаар ${c}$" for d, c in enumerate(size))
    en = ", ".join(f"${c}$ {nm[1][d]}-digit numbers" for d, c in enumerate(size))
    r = plus(["9"] + [f"{c} \\cdot {d}" for d, c in enumerate(size[1:], 2)])
    return P(f"Номын нүүрүүдийг $1$-ээс ${n}$ хүртэл дугаарлана. Нийт хэдэн цифр бичих вэ? {ex[0]}", f"The pages of a book are numbered from $1$ to ${n}$. How many digits are written in all? {ex[1]}",
             N(t), ws((n * m, "all-longest", (f"Бүх дугаарыг {nm[0][m - 1]} оронтой гэж үзжээ.", f"Every number was taken to have {nm[1][m - 1]} digits.")), (n, "numbers-not-digits", ("Энэ нь дугаарын тоо. Цифрийн тоог асуусан.", "That is how many numbers there are. The question asks for digits.")), (t - m, "end-lost", (f"{W(lo, 'abl')} ${n}$ хүртэл ${n - lo}$ биш, ${n - lo + 1}$ тоо бий.", f"From ${lo}$ to ${n}$ there are ${n - lo + 1}$ numbers, not ${n - lo}$."))),
             (f"Дугаарыг оронгийн тоогоор нь ангилъя: {mn}. Цифрийн тоо ${r} = {t}$.", f"Split the numbers by how many digits they have: {en}. The number of digits is ${r} = {t}$."),
             ("Нэг оронтой, хоёр оронтой гэх мэтээр ангилж, бүлэг бүрийн цифрийг тусад нь тоолоорой.", "Sort the numbers into one-digit, two-digit and so on, and count the digits of each group on its own."), ch)


@C.kind("multi-step", 2, [("gt", 45), ("lt", 36), ("3", 21)])
def _(w, v):
    ok = {"gt": lambda t, u: t > u, "lt": lambda t, u: t < u, "3": lambda t, u: u >= t + 3}[w]
    per = [sum(ok(t, u) for u in range(10)) for t in range(1, 10)]
    assert v == sum(per)
    q = {"gt": ("Аравтын орны цифр нь нэгжийн орны цифрээсээ их", "How many two-digit numbers have a tens digit greater than the units digit?"),
         "lt": ("Нэгжийн орны цифр нь аравтын орны цифрээсээ их", "How many two-digit numbers have a units digit greater than the tens digit?"),
         "3": ("Нэгжийн орны цифр нь аравтын орны цифрээсээ дор хаяж $3$-аар их", "How many two-digit numbers have a units digit at least $3$ greater than the tens digit?")}[w]
    bad = {"gt": [(36, "zero-lost", ("Нэгжийн оронд $0$ байх тоонуудыг орхижээ.", "The numbers with $0$ in the units place were left out.")), (54, "equal-counted", ("Хоёр цифр нь тэнцүү тоонуудыг мөн тоолжээ.", "This also counts the numbers with two equal digits.")), (90, "no-condition")],
           "lt": [(45, "equal-counted", ("Хоёр цифр нь тэнцүү тоонуудыг мөн тоолжээ.", "This also counts the numbers with two equal digits.")), (54, "opposite-count"), (90, "no-condition")],
           "3": [(28, "zero-first", ("Аравтын орны цифр $0$ байх тохиолдлыг мөн тоолжээ.", "This also counts a tens digit of $0$.")), (15, "strict", ("Яг $3$-аар их байх тоонуудыг орхижээ.", "The numbers in which it is exactly $3$ greater were left out.")), (36, "no-condition", ("Нэгжийн орны цифр их байх бүх тоог тоолжээ. Ялгавар дор хаяж $3$ байх ёстой.", "This counts every number with a greater units digit. The difference must be at least $3$."))]}[w]
    pos = [(t, x) for t, x in zip(range(1, 10), per) if x]
    ts, xs = [t for t, _ in pos], [x for _, x in pos]
    return P(f"{q[0]} хоёр оронтой хэдэн тоо байдаг вэ?", q[1], N(v), ws(*bad),
             (f"Аравтын орны цифрээр задална. Тэр нь {lst(ts)} байхад харгалзан {lst(xs)} тоо гарна. Нийт ${plus(xs)} = {v}$.", f"Split by the tens digit. When it is {lst(ts)} there are {lst(xs)} numbers. Together ${plus(xs)} = {v}$."),
             ("Аравтын орны цифрийг тогтоогоод, нэгжийн оронд хэдэн цифр тохирохыг тоолоорой.", "Fix the tens digit and count the units digits that fit."), [eq("+".join(map(str, per)), v)])


HALL = [["###.####", "###.####"], ["##.####.##", "####..####"], ["####.###", "#x##.##x"]]


@C.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    rows = HALL[i]
    free = cells(rows)
    per = [sum(a == r and (a, c + 1) in free for a, c in free) for r in (0, 1)]
    v = sum(a[0] == b[0] and abs(a[1] - b[1]) == 1 for a, b in permutations(free, 2))
    assert v == 2 * sum(per)
    sq = [x.replace(".", "") for x in rows]
    across = 2 * sum(a == b == "#" for x in sq for a, b in zip(x, x[1:]))
    busy = any("x" in r for r in rows)
    return P(f"Зурагт танхимын хоёр эгнээг дээрээс нь үзүүлэв. Квадрат бүр нэг суудал, завсар нь гарц.{' Будсан суудалд хүн суужээ.' if busy else ''} Ану, Бат хоёр нэг эгнээний зэрэгцээ хоёр суудалд, хооронд нь гарцгүйгээр сууна. Хэн нь хаана суухыг ялгавал хэдэн янзаар сууж болох вэ?", f"The figure shows two rows of a hall from above. Every square is a seat and the gaps are aisles.{' The shaded seats are taken.' if busy else ''} Anu and Bat want two seats side by side in the same row with no aisle between them. In how many ways can they sit, if it matters who sits where?",
             N(v), ws((v // 2, "order-ignored"), (across, "across-aisle", ("Гарцын хоёр талын суудлыг зэрэгцээ гэж тоолжээ.", "Seats on the two sides of an aisle were counted as neighbours.")), (len(free) * (len(free) - 1), "no-condition", ("Зэрэгцээ байх нөхцөлийг тооцоогүй байна.", "The condition that the seats are side by side was not used.")), (len(free), "halfway", ("Энэ нь сул суудлын тоо.", "That is the number of free seats."))),
             (f"Зэрэгцээ сул суудлын хос дээд эгнээнд ${per[0]}$, доод эгнээнд ${per[1]}$. Хос бүрд хоёр хүн $2$ янзаар сууна: $({per[0]} + {per[1]}) \\cdot 2 = {v}$.", f"There are ${per[0]}$ pairs of free neighbouring seats in the upper row and ${per[1]}$ in the lower one. Two people can take each pair in $2$ ways: $({per[0]} + {per[1]}) \\cdot 2 = {v}$."),
             ("Хэсэг бүрд хэдэн зэрэгцээ хос суудал байгааг тоолоорой.", "Count the pairs of neighbouring seats in each block."), [eq(f"({per[0]}+{per[1]})*2", v)], fig=grid_fig(rows))


SQ = [(["####", "####", "####"], 20), (["###.", "####", "####", "####"], 26), (["#####", "#x###", "#####"], 19)]


@C.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    rows, v = SQ[i]
    R_, C_ = len(rows), len(rows[0])

    def count(cs):
        return [n for n in (sum(all((r + a, c + b) in cs for a in range(k) for b in range(k)) for r in range(R_) for c in range(C_)) for k in range(1, 6)) if n]
    per, full = count(cells(rows)), count({(r, c) for r in range(R_) for c in range(C_)})
    assert v == sum(per)
    hole = i > 0
    cut = [("", ""), ("Нэг жижиг квадрат дутуу байна. ", "One small square is missing. "), ("Будсан жижиг квадратыг хайчилж авчээ. ", "The shaded small square has been cut out. ")][i]
    return P(f"Зургийг ижил жижиг квадратуудаар бүтээжээ. {cut[0]}Энэ дүрс дотор{' бүхлээрээ багтах' if hole else ''} том, жижиг нийлээд хэдэн квадрат байна вэ? Квадратын талууд зургийн шугамын дагуу байна.", f"The figure is made of equal small squares. {cut[1]}How many squares of all sizes are there{' that lie completely inside the figure' if hole else ' in it'}? Their sides run along the lines of the figure.",
             N(v), ws((per[0], "one-case", ("Зөвхөн хамгийн жижиг квадратуудыг тоолжээ.", "Only the smallest squares were counted.")), (sum(full), "no-condition", ("Дутуу нүдийг хамарсан квадратыг мөн тоолжээ.", "This also counts squares that cover the missing one.")), (per[0] + per[1] if len(per) > 2 else None, "one-case", ("Талын урт нь $1$ ба $2$ нүд байх квадратыг л тоолжээ.", "Only squares with sides of $1$ and $2$ small squares were counted.")), (v - 1, "neighbour"), (v + 1, "neighbour")),
             (f"Хэмжээгээр нь задална. Талын урт нь {lst(range(1, len(per) + 1))} нүд байх квадрат харгалзан {lst(per)}. Нийт ${plus(per)} = {v}$.", f"Split by size. For sides of {lst(range(1, len(per) + 1))} small squares there are {lst(per)} squares. Together ${plus(per)} = {v}$."),
             ("Нэг хэмжээг тогтоогоод, тийм квадратын зүүн дээд булан хаана байж болохыг тоолоорой.", "Fix a size and count where the top left corner of such a square can be."), [eq("+".join(map(str, per)), v)], fig=grid_fig(rows))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хязгаарлалттай тоолол", "Counting with restrictions"),
         ("Хамгийн хатуу хязгаарлалттай байр эсвэл хүнээс эхэлнэ.", "Begin with the place or the person that has the strictest restriction."),
         ("Нөхцөлтэй байрыг түрүүлж бөглөж, шаардлагатай бол тохиолдолд задлах.", "Fill the restricted place first and split into cases when needed."),
         ("Хязгаарлагдсан байрыг эхэлж бөглөнө. Дараагийн боломжийн тоо жигд биш бол тохиолдлоор задална.", "Fill the restricted place first. If the next number of possibilities is not always the same, split into cases."))


@D.kind("modelling", 2, [(4, 3, 2, 1, 1, 22), (5, 4, 3, 2, 1, 54), (6, 5, 2, 2, 2, 52)])
def _(s, t, h, r, g, v):
    # shirts 0..r-1 are red, trousers 0..g-1 are green
    assert v == sum(not (a < r and b < g) for a, b, _ in product(range(s), range(t), range(h)))
    x, y = r * (t - g) * h, (s - r) * t * h
    assert x + y == v
    red = ("нэг нь", "One shirt is") if r == 1 else (f"${r}$ нь", f"${r}$ of the shirts are")
    grn = ("нэг нь", "one pair of trousers is") if g == 1 else (f"${g}$ нь", f"${g}$ of the pairs of trousers are")
    return P(f"Бат нэг цамц, нэг өмд, нэг хос гутал өмсөнө. Түүнд ${s}$ цамц, ${t}$ өмд, ${h}$ хос гутал бий, бүгд ялгаатай. Цамцны {red[0]} улаан, өмдний {grn[0]} ногоон. Тэр улаан цамцыг ногоон өмдтэй хамт өмсөхгүй. Бат хэдэн янзаар хувцаслаж болох вэ?", f"Bat puts on one shirt, one pair of trousers and one pair of shoes. He has ${s}$ shirts, ${t}$ pairs of trousers and ${h}$ pairs of shoes, all different. {red[1]} red and {grn[1]} green. He never wears a red shirt with green trousers. In how many ways can he dress?",
             N(v), ws((s * t * h, "no-condition"), (y, "one-case", ("Улаан цамцтай тохиолдлыг бүхэлд нь орхижээ. Улаан цамцыг өөр өмдтэй өмсөж болно.", "The whole case of a red shirt was left out. A red shirt can go with other trousers.")), (s * t * h - r * g, "one-stage", ("Хориотой цамц, өмдийг хасахдаа гутлыг тооцоогүй байна.", "The shoes were forgotten when the forbidden shirts and trousers were taken away.")), (r * g * h, "opposite-count")),
             (f"Улаан цамц өмсвөл ногоон биш өмд ${t - g}$ янз: ${r} \\cdot {t - g} \\cdot {h} = {x}$. Өөр цамц өмсвөл дурын өмд болно: ${s - r} \\cdot {t} \\cdot {h} = {y}$. Нийт ${x} + {y} = {v}$.", f"With a red shirt he can wear the ${t - g}$ {'pair' if t - g == 1 else 'pairs'} of trousers that are not green: ${r} \\cdot {t - g} \\cdot {h} = {x}$. With any other shirt all trousers will do: ${s - r} \\cdot {t} \\cdot {h} = {y}$. Together ${x} + {y} = {v}$."),
             ("Улаан цамц өмсөх, өөр цамц өмсөх хоёр тохиолдлыг тусад нь тоолоорой.", "Count the case of a red shirt and the case of any other shirt separately."), [eq(f"{r}*{t - g}*{h}+{s - r}*{t}*{h}", v), eq(f"{s}*{t}*{h}-{r}*{g}*{h}", v)])


@D.kind("multi-step", 3, [((1, 3, 5, 7), 350, 1), ((2, 4, 5, 8, 9), 540, 0), ((1, 2, 3, 4, 6), 430, 1)])
def _(ds, m, up):
    L = len(ds)
    al = [int("".join(map(str, p))) for p in permutations(ds, 3)]
    v = sum((x > m) == bool(up) for x in al)
    h, t = m // 100, m // 10 % 10
    fr = [d for d in ds if (d > h if up else d < h)]
    sec = [d for d in ds if d != h and (d >= t if up else d < t)]
    a, b = len(fr) * (L - 1) * (L - 2), len(sec) * (L - 2)
    assert a + b == v and m not in al
    q = (f"{W(m, 'abl')} их", f"greater than ${m}$") if up else (f"{W(m, 'abl')} бага", f"less than ${m}$")
    return P(f"{lst(ds)} цифрээр гурван оронтой, цифрүүд нь бүгд өөр тоо зохионо. Тийм тоонуудын хэд нь {q[0]} вэ?", f"Three-digit numbers with all digits different are made from {lst(ds)}. How many of them are {q[1]}?",
             N(v), ws((a, "one-case", (f"{W(h, 'ins')} эхэлсэн тохирох тоонуудыг орхижээ.", f"The numbers beginning with ${h}$ that fit were left out.")), (len(al), "no-condition"), (len(al) - v, "opposite-count"), (a + (L - 1) * (L - 2), "first-digit-only", (f"{W(h, 'ins')} эхэлсэн бүх тоо тохирохгүй. Хоёр дахь цифрийг нь шалгана.", f"Not every number beginning with ${h}$ fits. Look at the second digit."))),
             (f"Эхний цифр {lst(fr)} бол бүгд тохирно: ${len(fr)} \\cdot {L - 1} \\cdot {L - 2} = {a}$. Эхний цифр ${h}$ бол хоёр дахь нь {lst(sec)} байж болно: ${len(sec)} \\cdot {L - 2} = {b}$. Нийт ${a} + {b} = {v}$.", f"With first digit {lst(fr)} all numbers fit: ${len(fr)} \\cdot {L - 1} \\cdot {L - 2} = {a}$. With first digit ${h}$ the second can be {lst(sec)}: ${len(sec)} \\cdot {L - 2} = {b}$. Together ${a} + {b} = {v}$."),
             (f"Эхний цифр нь ${h}$ байх, ${h}$ биш байх хоёр тохиолдлыг тусад нь үзээрэй.", f"Treat a first digit of ${h}$ and any other first digit as separate cases."), [eq(f"{len(fr)}*{L - 1}*{L - 2}+{len(sec)}*{L - 2}", v)])


def region_map(k):
    """One long region on top of k regions in a row."""
    pts, objs = {}, []
    for j, (x, y, X_, Y) in enumerate([(0, 1.6, 2.6 * k, 3)] + [(2.6 * i, 0, 2.6 * (i + 1), 1.6) for i in range(k)]):
        for i, p in enumerate(((x, y), (X_, y), (X_, Y), (x, Y))):
            pts[f"r{j}{i}"] = p
        pts[f"n{j}"] = ((x + X_) / 2, (y + Y) / 2)
        objs += [polygon(*[f"r{j}{i}" for i in range(4)]), note(f"n{j}", j + 1)]
    return geo_fig(pts, objs, height=140)


@D.kind("figure", 3, [(3, 4), (4, 4), (3, 5)])
def _(k, c):
    v = sum(all(t[0] != x for x in t[1:]) and all(x != y for x, y in zip(t[1:], t[2:])) for t in product(range(c), repeat=k + 1))
    r = " \\cdot ".join(map(str, [c, c - 1] + [c - 2] * (k - 1)))
    assert v == eval(py(r))
    return P(f"Зурагт ${k + 1}$ сумын бүдүүвч газрын зургийг өгөв. Сум бүрийг ${c}$ өнгийн нэгээр будна. Хилээрээ залгаа хоёр сум өөр өнгөтэй байх ёстой. Бүх өнгийг хэрэглэх албагүй. Хэдэн янзаар будаж болох вэ?", f"The figure is a sketch map of ${k + 1}$ districts. Each district gets one of ${c}$ colours. Two districts with a common border must have different colours, and not every colour has to be used. In how many ways can the map be coloured?",
             N(v), ws((c ** (k + 1), "no-condition"), (c * (c - 1) ** k, "one-condition", ("Доод эгнээний хөрш сумд ижил өнгөтэй байхыг мөн тоолжээ.", "This also counts maps in which neighbours in the bottom row have the same colour.")), (perm(c, k + 1), "repeats-forbidden", ("Бүх сумыг өөр өнгөтэй болгожээ. Залгаа биш сумд ижил өнгөтэй байж болно.", "All districts were given different colours. Districts that do not touch may share a colour.")), (c + c - 1 + (c - 2) * (k - 1), "added-stages")),
             (f"$1$ дугаартай сум бусад бүхэнтэй хиллэдэг тул түүнээс эхэлнэ: ${c}$ боломж. $2$ дугаартай сум ${c - 1}$ боломжтой. Дараагийнх бүр $1$ дугаартай сумаас, мөн зүүн хөршөөсөө өөр өнгөтэй тул ${c - 2}$ боломжтой. ${r} = {v}$.", f"District $1$ touches all the others, so begin with it: ${c}$ possibilities. District $2$ has ${c - 1}$. Each next one must differ from district $1$ and from its left neighbour, so it has ${c - 2}$. ${r} = {v}$."),
             ("Хамгийн олон хөрштэй сумаас эхлээрэй.", "Begin with the district that has the most neighbours."), [eq(py(r), v)], fig=region_map(k))


NM = [("Ану", "Anu"), ("Бат", "Bat"), ("Сараа", "Saraa"), ("Дорж", "Dorj"), ("Нараа", "Naraa")]
JB = [("Хөтлөгч", "Host"), ("Дуучин", "Singer"), ("Гэрэлчин", "Lights")]
JOBS = [(4, ("0123", "12", "123"), "2 \\cdot 2 \\cdot 2"), (5, ("01234", "0134", "34"), "2 \\cdot 3 \\cdot 3"), (4, ("01", "0123", "12"), "3 \\cdot 2")]


@D.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    n, can, r = JOBS[i]
    v = sum(len(set(t)) == 3 and all(str(p) in c for p, c in zip(t, can)) for t in product(range(n), repeat=3))
    assert v == eval(py(r))
    T = [table([("Ажил", "Job")[k]] + [NM[p][k] for p in range(n)], [[JB[j][k]] + ["+" if str(p) in c else " " for p in range(n)] for j, c in enumerate(can)]) for k in (0, 1)]
    order = sorted(range(3), key=lambda j: len(can[j]))
    a, b, c = (JB[j] for j in order)
    q = [len(can[j]) for j in order]
    why = (f"Хамгийн цөөн хүн хийж чадах ажлаас эхэлнэ. {a[0]}: ${q[0]}$. {b[0]}: ${q[1]} - 1 = {q[1] - 1}$. {c[0]}: ${q[2]} - 2 = {q[2] - 2}$. ${r} = {v}$.", f"Begin with the job that the fewest people can do. {a[1]}: ${q[0]}$. {b[1]}: ${q[1]} - 1 = {q[1] - 1}$. {c[1]}: ${q[2]} - 2 = {q[2] - 2}$. ${r} = {v}$.") if i < 2 else (
        "Хөтлөгч, гэрэлчинг эхэлж томилно. Ану хөтөлбөл гэрэлд Бат эсвэл Сараа: $2$. Бат хөтөлбөл гэрэлд зөвхөн Сараа: $1$. Нийт $2 + 1 = 3$. Дуучин нь үлдсэн $2$ хүний нэг: $3 \\cdot 2 = 6$.", "Fill the host and the lights first. If Anu is the host, Bat or Saraa does the lights: $2$. If Bat is the host, only Saraa can: $1$. Together $2 + 1 = 3$. The singer is one of the $2$ people left: $3 \\cdot 2 = 6$.")
    return P(f"Хүснэгтэд хэн ямар ажил хийж чадахыг + тэмдгээр заав. Ажил бүрд нэг хүн томилно, нэг хүн хоёр ажил хийхгүй. Гурван ажилд хүмүүсийг хэдэн янзаар томилж болох вэ?{T[0]}", f"In the table a + shows who can do what. Each job gets one person, and nobody does two jobs. In how many ways can the three jobs be filled?{T[1]}",
             N(v), ws((prod(q), "repeats-counted", ("Нэг хүн хоёр ажил хийх тохиолдлыг мөн тоолжээ.", "This also counts cases where one person does two jobs.")), (perm(n, 3), "no-condition", ("Хүн бүр бүх ажлыг хийж чадна гэж үзжээ.", "This lets everybody do every job.")), (sum(q), "added-stages"), (v // int(r[-1]), "one-stage", ("Нэг ажлыг орхижээ.", "One of the jobs was left out."))),
             why, ("Цөөн + тэмдэгтэй ажлаас эхлээрэй.", "Begin with a job that has few + signs."), [eq(py(r), v)])


END_ = [((1, 2, 3, 4, 5), 3, 4, True, "5"), ((0, 2, 5, 7), 4, 25, True, "3 \\cdot 4"), ((1, 2, 3, 4, 5, 6), 3, 4, False, "4")]


@D.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    ds, k, m, rep, pre = END_[i]
    nums = [p for p in (product(ds, repeat=k) if rep else permutations(ds, k)) if p[0]]
    v = sum(int("".join(map(str, p))) % m == 0 for p in nums)
    es = sorted({p[-2:] for p in nums if (10 * p[-2] + p[-1]) % m == 0})
    assert v == len(es) * eval(py(pre))
    last = sum(p[-1] % (2 if m == 4 else 5) == 0 for p in nums)
    e = lst("".join(map(str, x)) for x in es)
    md = W(m, "dat")
    return P(f"{lst(ds)} цифрээр {KW[k][0]} оронтой тоо зохионо. {'Цифр давтагдаж болно.' if rep else 'Нэг тооны цифрүүд бүгд өөр байна.'} {md} хуваагдах хэдэн тоо гарах вэ?", f"{KW[k][1].capitalize()}-digit numbers are made from the digits {lst(ds)}. {'Digits may be repeated.' if rep else 'All digits of a number are different.'} How many of the numbers are divisible by ${m}$?",
             N(v), ws((len(nums), "no-condition"), (last, "last-digit-only", (f"Сүүлийн цифрээр л шалгажээ. {md} хуваагдахыг сүүлийн хоёр цифр шийднэ.", f"Only the last digit was tested. For ${m}$ the last two digits decide.")), (len(es), "one-stage", ("Зөвхөн сүүлийн хоёр цифрийн боломжийг тоолжээ.", "Only the possibilities for the last two digits were counted.")), (len(nums) - v, "opposite-count")),
             (f"Сүүлийн хоёр цифрээс бүтсэн тоо {md} хуваагдах ёстой: {e}, нийт ${len(es)}$. Үлдсэн {'орны' if k == 3 else 'хоёр орны'} боломж ${pre}${', учир нь эхний цифр $0$ биш' if 0 in ds else ''}. ${pre} \\cdot {len(es)} = {v}$.", f"The last two digits must form a number divisible by ${m}$: {e}, that is ${len(es)}$. The other {'place has' if k == 3 else 'two places have'} ${pre}$ possibilities{', since the first digit is not $0$' if 0 in ds else ''}. ${pre} \\cdot {len(es)} = {v}$."),
             (f"{md} хуваагдах шинжийг санаарай. Хэдэн цифр үүнийг шийдэх вэ?", f"Remember the test for divisibility by ${m}$. How many digits decide it?"), [eq(f"{py(pre)}*{len(es)}", v)])


def clock(t):
    f = geo_fig({"a": (0, 0), "b": (4, 0), "c": (4, 1.7), "d": (0, 1.7), "n": (2, .85)}, [polygon("a", "b", "c", "d"), note("n", t)], height=80)
    return f, f


@D.kind("figure", 3, [("p", "13:31", 16), ("2", "01:10", 10), ("22", "19:39", 9)])
def _(w, ex, v):
    ts = [f"{h:02}:{m:02}" for h in range(24) for m in range(60)]
    s = lambda t: sum(int(c) for c in t if c != ":")
    hit = [t for t in ts if (t == t[::-1] if w == "p" else s(t) == int(w))]
    assert ex in hit and v == len(hit)
    late = sum(t[0] != "0" for t in hit)
    if w == "p":
        q = ("Зургийн цагийг урвуугаар уншихад мөн адил байна. Хоногт ийм хэдэн цаг гарах вэ?", "The time in the figure reads the same backwards. How many such times are there in one day?")
        bad = [(24, "no-condition", ("Ийм минут цаг бүрд байдаггүй: минут $60$-аас бага.", "Not every hour has such a minute, because minutes stay below $60$.")), (18, "hours-too-many", ("Цагийн хэсэг $23$-аас их болохгүй.", "The hours do not go beyond $23$.")), (late, "one-case", ("$0$-ээр эхэлсэн цагуудыг орхижээ.", "The times beginning with $0$ were left out."))]
        why = ("Минут нь цагийн хэсгийг урвуугаар бичсэн тоо, $60$-аас бага байх ёстой тул цагийн хоёр дахь цифр $5$-аас ихгүй. Цагийн хэсэг $0$, $1$, $2$ цифрээр эхлэхэд харгалзан $6$, $6$, $4$ тохиолдол. Нийт $6 + 6 + 4 = 16$.", "The minutes are the hours written backwards and must stay below $60$, so the second digit of the hours is at most $5$. For hours beginning with $0$, $1$, $2$ there are $6$, $6$, $4$ cases. Together $6 + 6 + 4 = 16$.")
        hint, ch = ("Цагийн хэсэг минутыг бүрэн тодорхойлно. Ямар цагт тийм минут байж болохгүй вэ?", "The hours fix the minutes. For what hours are those minutes impossible?"), "6+6+4"
    else:
        ks = sorted({s(t[:2]) for t in hit})
        cs = [sum(s(t[:2]) == k for t in hit) for k in ks]
        q = (f"Зургийн цагийн дөрвөн цифрийн нийлбэр ${w}$. Хоногт ийм хэдэн цаг гарах вэ?", f"The four digits of the time in the figure add up to ${w}$. How many such times are there in one day?")
        bad = [(late, "one-case", ("$0$-ээр эхэлсэн цагуудыг орхижээ.", "The times beginning with $0$ were left out.")), (v - late, "one-case", ("Зөвхөн $0$-ээр эхэлсэн цагуудыг тоолжээ.", "Only the times beginning with $0$ were counted.")), (v - 1, "neighbour"), (v + 1, "neighbour")]
        why = (f"Цагийн хэсгийн хоёр цифрийн нийлбэрээр задална. Нийлбэр нь {lst(ks)} байхад харгалзан {lst(cs)} тохиолдол. Нийт ${plus(cs)} = {v}$.", f"Split by the sum of the two digits of the hours. When it is {lst(ks)} there are {lst(cs)} times. Together ${plus(cs)} = {v}$.")
        more = (" Минутын цифрийн нийлбэр хамгийн ихдээ $5 + 9 = 14$.", " The digits of the minutes add up to at most $5 + 9 = 14$.") if w == "22" else ("", "")
        hint, ch = ("Цагийн хэсгийн цифрийн нийлбэрийг тогтоогоод, минутыг олоорой." + more[0], "Fix the sum of the digits of the hours, then find the minutes." + more[1]), "+".join(map(str, cs))
    return P(f"Цахим цаг $00$:$00$-аас $23$:$59$ хүртэл дөрвөн цифрээр заана. {q[0]}", f"A digital clock shows four digits, from $00$:$00$ to $23$:$59$. {q[1]}", N(v), ws(*bad), why, hint, [eq(ch, v)], fig=clock(ex))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Гүйцээлтээр тоолох", "Counting the opposite"),
         ("Хүссэн тоо = нийт − хүсээгүй. Эсрэг тохиолдлыг эхлээд үгээр нэрлэнэ.", "Wanted = total − unwanted. Say the opposite case in words first."),
         ("Эсрэг тохиолдол нь амархан үед нийтээс хасаж тоолох.", "Count by subtracting from the total when the opposite case is easier."),
         ("Нийтийг олно. Эсрэг тохиолдлыг илүү ч үгүй, дутуу ч үгүй тоолоод хасна.", "Find the total. Count the opposite case, no more and no less, and subtract."))


@E.kind("stripped-drill", 1, [(5, 2, None), (6, None, 3), (7, 2, 5)])
def _(n, lo, hi):
    ok = [x for x in range(n + 1) if (lo is None or x >= lo) and (hi is None or x <= hi)]
    v = [x for x in range(n + 1) if x not in ok]
    same = (ls1(ok), "not-opposite", ("Энэ нь нөхцөлийг хангах тоонууд. Эсрэгийг нь асуусан.", "These fit the condition. The question asks for the opposite."))
    if hi is None:
        q = (f"дор хаяж ${lo}$ удаа", f"at least ${lo}$ heads")
        bad = [(ls1([0]), "wrong-opposite", ("Нэг удаа буусан нь ч нөхцөлийг хангахгүй.", "One head does not fit the condition either.")), (ls1([0, 1, 2]), "end-value", ("Хоёр удаа буусан нь нөхцөлийг хангана.", "Two heads do fit the condition.")), same]
    elif lo is None:
        q = (f"хамгийн ихдээ ${hi}$ удаа", f"at most ${hi}$ heads")
        bad = [(ls1([6]), "wrong-opposite", ("Дөрөв, таван удаа буусан нь ч нөхцөлийг хангахгүй.", "Four and five heads do not fit the condition either.")), (ls1([3, 4, 5, 6]), "end-value", ("Гурван удаа буусан нь нөхцөлийг хангана.", "Three heads do fit the condition.")), same]
    else:
        q = (f"дор хаяж ${lo}$, хамгийн ихдээ ${hi}$ удаа", f"at least ${lo}$ and at most ${hi}$ heads")
        bad = [(ls1([0, 1]), "one-case", ("Хэт олон удаа буух талыг орхижээ.", "The side with too many heads was left out.")), (ls1([6, 7]), "one-case", ("Хэт цөөн удаа буух талыг орхижээ.", "The side with too few heads was left out.")), same]
    return P(f"Зоосыг ${n}$ удаа шидэхэд сүлд {q[0]} буух үр дүнг гүйцээлтээр тоолох гэж байна. Эсрэг тохиолдолд сүлд хэдэн удаа буусан байж болох вэ? Боломжит бүх тоог багаас нь эхлэн бичээрэй. Үр дүнг тоолох шаардлагагүй.", f"A coin is tossed ${n}$ times. The results with {q[1]} are to be counted through the opposite case. How many heads can there be in the opposite case? Write all the possible numbers, the smallest first. Do not count the results.",
             ls1(v), bad, (f"Сүлд $0$-ээс ${n}$ хүртэл удаа бууж болно. Нөхцөлийг хангах тоо: {lst(ok)}. Үлдсэн нь {lst(v)}.", f"There can be from $0$ to ${n}$ heads. The numbers that fit the condition are {lst(ok)}. The rest are {lst(v)}."),
             (f"$0$-ээс ${n}$ хүртэл бүх тоог бичээд, нөхцөлийг хангахыг нь дараарай.", f"Write all the numbers from $0$ to ${n}$ and cross out those that fit."), [eq(f"{plus(ok)}+{plus(v)}", n * (n + 1) // 2)] + [f"{x} {'<' if lo is not None and x < lo else '>'} {lo if lo is not None and x < lo else hi}" for x in v])


HAS = [(1, 999, 7, "1000 - 9 \\cdot 9 \\cdot 9", "$000$-ээс $999$ хүртэл $1000$ бичлэг байна. $7$ ороогүй нь $9 \\cdot 9 \\cdot 9 = 729$.", "There are $1000$ strings from $000$ to $999$. Without a $7$ there are $9 \\cdot 9 \\cdot 9 = 729$."),
       (100, 999, 5, "900 - 8 \\cdot 9 \\cdot 9", "Гурван оронтой $900$ тоо бий. $5$ ороогүй бол эхний цифр $8$, бусад нь $9$ боломжтой: $8 \\cdot 9 \\cdot 9 = 648$.", "There are $900$ three-digit numbers. Without a $5$ the first digit has $8$ possibilities and the others $9$: $8 \\cdot 9 \\cdot 9 = 648$."),
       (1000, 9999, 0, "9000 - 9 \\cdot 9 \\cdot 9 \\cdot 9", "Дөрвөн оронтой $9000$ тоо бий. $0$ ороогүй нь $9 \\cdot 9 \\cdot 9 \\cdot 9 = 6561$.", "There are $9000$ four-digit numbers. Without a $0$ there are $9 \\cdot 9 \\cdot 9 \\cdot 9 = 6561$.")]


@E.kind("direct", 2, [(0,), (1,), (2,)])
def _(i):
    lo, hi, d, r, mn, en = HAS[i]
    L = [str(x) for x in range(lo, hi + 1)]
    v = sum(str(d) in s for s in L)
    assert v == eval(py(r))
    one, tot = sum(s.count(str(d)) == 1 for s in L), sum(s.count(str(d)) for s in L)
    return P(f"{W(lo, 'abl')} ${hi}$ хүртэлх натурал тоонуудын хэд нь ${d}$ цифрийг дор хаяж нэг удаа агуулдаг вэ?", f"How many of the natural numbers from ${lo}$ to ${hi}$ contain the digit ${d}$ at least once?",
             N(v), ws((len(L) - v, "opposite-count"), (one, "one-case", (f"${d}$ цифр яг нэг удаа орсон тоонуудыг л тоолжээ.", f"Only the numbers with exactly one digit ${d}$ were counted.")), (tot, "overlap-twice", (f"${d}$ цифр олон удаа орсон тоог хэд хэдэн удаа тоолжээ.", f"A number with more than one digit ${d}$ was counted more than once."))),
             (f"{mn} Хасвал ${r} = {v}$.", f"{en} Subtract: ${r} = {v}$."),
             (f"${d}$ цифр огт ороогүй хэдэн тоо байх вэ?", f"How many numbers have no digit ${d}$ at all?"), [eq(py(r), v)])


DICE = [(2, 3, 4, ("$3$-т хуваагдах", "divisible by $3$"), ("$3$, $6$-аас бусад $4$ тооны нэг", "one of the $4$ numbers other than $3$ and $6$")), (3, 2, 3, ("тэгш байх", "even"), ("сондгой $3$ тооны нэг", "one of the $3$ odd numbers")), (3, 5, 5, ("$5$-д хуваагдах", "divisible by $5$"), ("$5$-аас бусад $5$ тооны нэг", "one of the $5$ numbers other than $5$"))]


@E.kind("multi-step", 2, [(0,), (1,), (2,)])
def _(i):
    k, p, m, q, s = DICE[i]
    al = list(product(range(1, 7), repeat=k))
    v = sum(prod(t) % p == 0 for t in al)
    assert v == 6 ** k - m ** k
    one = sum(sum(x % p == 0 for x in t) == 1 for t in al)
    n = ("Улаан, цэнхэр хоёр", "A red and a blue") if k == 2 else ("Улаан, цэнхэр, ногоон гурван", "A red, a blue and a green")
    return P(f"{n[0]} шоог зэрэг хаяв. Буусан тоонуудын үржвэр {q[0]} хэдэн үр дүн байх вэ?", f"{n[1]} die are rolled together. In how many of the results is the product of the numbers {q[1]}?",
             N(v), ws((m ** k, "opposite-count"), (k * (6 - m) * 6 ** (k - 1), "overlap-twice", ("Хэд хэдэн шоо зэрэг тохирсон үр дүнг давхар тоолжээ.", "Results in which more than one die fits were counted more than once.")), (6 ** k, "no-condition"), (one, "one-case", ("Зөвхөн яг нэг шоо тохирсон үр дүнг тоолжээ.", "Only the results in which exactly one die fits were counted."))),
             (f"Нийт $6^{k} = {6 ** k}$ үр дүн. Эсрэг тохиолдолд шоо бүрд {s[0]} буусан байна: ${m}^{k} = {m ** k}$. Хасвал ${6 ** k} - {m ** k} = {v}$.", f"There are $6^{k} = {6 ** k}$ results. In the opposite case every die shows {s[1]}: ${m}^{k} = {m ** k}$. Subtract: ${6 ** k} - {m ** k} = {v}$."),
             ("Эсрэг тохиолдолд шоо бүр ямар тоо заах вэ?", "In the opposite case, what does every die show?"), [eq(f"6**{k}-{m}**{k}", v)])


SUR = [(4, ("$4$ өөр номыг Ану, Бат хоёрт бүгдийг нь хуваарилна. Хоёулаа дор хаяж нэг ном авах ёстой. Үүнийг хэдэн янзаар хийж болох вэ?", "$4$ different books are all given to Anu and Bat. Each of the two must get at least one book. In how many ways can this be done?"), ("Ном", "book"), ("нэг хүн бүгдийг авах", "one person gets everything")),
       (5, ("Автобусанд байгаа $5$ зорчигч тус бүр дараагийн $2$ буудлын аль нэгэнд бууна. Буудал бүрд дор хаяж нэг хүн буух ёстой. Хэн хаана буухыг ялгавал хэдэн янз байх вэ?", "Each of the $5$ passengers of a bus gets off at one of the next $2$ stops. At least one person must get off at each stop. In how many ways can this happen, if we look at who gets off where?"), ("Зорчигч", "passenger"), ("бүгд нэг буудалд буух", "everybody gets off at the same stop")),
       (6, ("$6$ сурагчийг улаан, цэнхэр гэсэн $2$ багт хуваана. Баг бүр дор хаяж нэг хүнтэй байна, хүний тоо нь тэнцүү байх албагүй. Хэдэн янзаар хувааж болох вэ?", "$6$ pupils are split into $2$ teams, red and blue. Each team has at least one pupil, and the teams need not be equal. In how many ways can this be done?"), ("Сурагч", "pupil"), ("бүгд нэг багт орох", "everybody is in the same team"))]


@E.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    n, st, w, bad = SUR[i]
    v = sum(len(set(t)) == 2 for t in product(range(2), repeat=n))
    return P(*st, N(v), ws((2 ** n, "no-condition"), (2 ** n - 1, "one-case", ("Эсрэг тохиолдол хоёр янз. Нэгийг нь л хасжээ.", "There are two bad cases. Only one was taken away.")), (v // 2, "named-groups", ("Хоёр тал ялгаатай. Байрыг нь солиход өөр арга гарна.", "The two sides are different. Swapping them gives a different way.")), (n * n, "swapped-power")),
             (f"{w[0]} бүр $2$ боломжтой: $2^{n} = {2 ** n}$. Эсрэг тохиолдол нь {bad[0]}: $2$ арга. ${2 ** n} - 2 = {v}$.", f"Each {w[1]} has $2$ possibilities: $2^{n} = {2 ** n}$. The opposite case is that {bad[1]}: $2$ ways. ${2 ** n} - 2 = {v}$."),
             ("Нөхцөл ямар үед зөрчигдөх вэ? Тийм хэдэн арга бий вэ?", "When is the condition broken? In how many ways can that happen?"), [eq(f"2**{n}-2", v)])


BOARD = [["###", "###", "###"], ["###", "#x#", "###"], ["####", "####", "####"]]


@E.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    cs = cells(BOARD[i])
    n = len(cs)
    e = sum((r, c + 1) in cs for r, c in cs) + sum((r + 1, c) in cs for r, c in cs)
    v = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) > 1 for a, b in permutations(cs, 2))
    t = n * (n - 1)
    assert v == t - 2 * e
    return P(f"{'Зурагт үзүүлсэн самбарын будсан нүдэнд чулуу тавихгүй. Бусад нүдний хоёрт' if i == 1 else 'Зурагт үзүүлсэн самбарын хоёр өөр нүдэнд'} нэг улаан, нэг цэнхэр чулуу тавина. Чулуутай хоёр нүд нийтлэг талтай байж болохгүй, харин булангаараа шүргэлцэж болно. Хэдэн янзаар тавьж болох вэ?", f"{'No counter may be put on the shaded square of the board in the figure. One red and one blue counter are put on two of the other squares.' if i == 1 else 'One red and one blue counter are put on two different squares of the board in the figure.'} The two squares may not have a common side, but they may touch at a corner. In how many ways can this be done?",
             N(v), ws((t, "no-condition"), (2 * e, "opposite-count"), (t - e, "one-order", ("Хөрш хос бүрийг нэг л удаа хасжээ. Улаан, цэнхэр чулуу байраа сольж болно.", "Each pair of neighbours was taken away only once. Red and blue can swap places.")), (n * n - 2 * e, "same-square", ("Хоёр чулууг нэг нүдэнд тавихыг мөн тоолжээ.", "This also counts both counters on one square."))),
             (f"Нийт ${n} \\cdot {n - 1} = {t}$. Нийтлэг талтай хос нүд ${e}$, хос бүрд $2$ арга: ${2 * e}$. Хасвал ${t} - {2 * e} = {v}$.", f"There are ${n} \\cdot {n - 1} = {t}$ ways in all. There are ${e}$ pairs of squares with a common side, each with $2$ ways: ${2 * e}$. Subtract: ${t} - {2 * e} = {v}$."),
             ("Нийтлэг талтай хэдэн хос нүд байгааг тоолоорой.", "Count the pairs of squares with a common side."), [eq(f"{n}*{n - 1}-2*{e}", v)], fig=grid_fig(BOARD[i], height=130))


@E.kind("multi-step", 3, [(4, 6, 3), (5, 5, 3), (2, 3, 4)])
def _(a, b, k):
    s = "L" * a + "D" * b
    v = sum(len({s[x] for x in t}) == 2 for t in product(range(a + b), repeat=k))
    t = (a + b) ** k
    assert v == t - a ** k - b ** k
    return P(f"Нууц код {KW[k][0]} тэмдэгттэй. Тэмдэгт бүр нь өгөгдсөн ${a}$ үсэг, ${b}$ цифрийн аль нэг байна, давтагдаж болно. Кодод дор хаяж нэг үсэг, дор хаяж нэг цифр орох ёстой. Ийм хэдэн код байх вэ?", f"A secret code has {KW[k][1]} characters. Each is one of ${a}$ given letters or ${b}$ given digits, and may be repeated. A code must contain at least one letter and at least one digit. How many such codes are there?",
             N(v), ws((t, "no-condition"), (t - a ** k, "one-case", ("Зөвхөн цифрээс бүрдсэн кодыг хасаагүй байна.", "The codes made only of digits were not taken away.")), (t - b ** k, "one-case", ("Зөвхөн үсгээс бүрдсэн кодыг хасаагүй байна.", "The codes made only of letters were not taken away.")), (a ** k + b ** k, "opposite-count")),
             (f"Нийт ${a + b}^{k} = {t}$ код. Тохирохгүй нь: зөвхөн үсэгтэй ${a}^{k} = {a ** k}$, зөвхөн цифртэй ${b}^{k} = {b ** k}$. Эдгээр давхцахгүй. ${t} - {a ** k} - {b ** k} = {v}$.", f"There are ${a + b}^{k} = {t}$ codes in all. Those that do not fit: letters only ${a}^{k} = {a ** k}$, digits only ${b}^{k} = {b ** k}$. These do not overlap. ${t} - {a ** k} - {b ** k} = {v}$."),
             ("Код нөхцөлийг хоёр янзаар зөрчиж болно. Ямар ямар вэ?", "A code can break the condition in two ways. What are they?"), [eq(f"{a + b}**{k}-{a}**{k}-{b}**{k}", v)])


@E.kind("reverse", 3, [(2, 15, 8), (2, 23, 12), (3, 37, 4)])
def _(k, c, v):
    assert [n for n in range(2, 60) if n ** k - (n - 1) ** k == c] == [v] and c == sum(0 in t for t in product(range(v), repeat=k))
    how = (f"$n^2 - (n - 1)^2 = 2n - 1$. $2n - 1 = {c}$ тул $n = {v}$.", f"$n^2 - (n - 1)^2 = 2n - 1$. From $2n - 1 = {c}$ we get $n = {v}$.") if k == 2 else (f"$n^3 - (n - 1)^3 = 3n^2 - 3n + 1 = {c}$ тул $n^2 - n = {(c - 1) // 3}$, $n = {v}$.", f"$n^3 - (n - 1)^3 = 3n^2 - 3n + 1 = {c}$, so $n^2 - n = {(c - 1) // 3}$ and $n = {v}$.")
    return P(f"$n$ өөр үсгээр {KW[k][0]} үсэгтэй код бичнэ, тэдгээр үсгийн нэг нь $A$. Үсэг давтагдаж болно. $A$ үсэг дор хаяж нэг удаа орсон яг ${c}$ код байдаг бол $n$-ийг олоорой.", f"Codes of {KW[k][1]} letters are written with $n$ different letters, one of them $A$. Letters may be repeated. Exactly ${c}$ of the codes contain $A$ at least once. Find $n$.",
             N(v), ws((v - 1, "neighbour", ("Энэ нь $A$-аас бусад үсгийн тоо.", "That is the number of letters other than $A$.")), (c, "one-stage", ("Энэ нь кодын тоо. Үсгийн тоог асуусан.", "That is the number of codes. The question asks for the number of letters.")), (v + 1, "neighbour"), (2 * v, "neighbour", ("Энэ тоогоор кодын тоог бодож шалгаарай.", "Test this number: work out how many codes it gives."))),
             (f"Нийт $n^{k}$ код, $A$ ороогүй нь $(n - 1)^{k}$. {how[0]}", f"There are $n^{k}$ codes, and $(n - 1)^{k}$ of them have no $A$. {how[1]}"),
             ("$A$ огт ороогүй кодын тоог $n$-ээр илэрхийлээрэй.", "Write the number of codes without $A$ in terms of $n$."), [eq(f"{v}**{k}-({v}-1)**{k}", c)])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Оруулах-хасах зарчим", "Inclusion-exclusion"),
          ("Хоёр бүлэг давхцаж байвал нэмээд, давхцлыг нэг удаа хасна.", "When two groups overlap, add them and take the overlap away once."),
          ("Давхцсан бүлгүүдийг Венн диаграмм, оруулах-хасах зарчмаар тоолох.", "Count overlapping groups with a Venn diagram and inclusion-exclusion."),
          ("$|A \\cup B| = |A| + |B| - |A \\cap B|$. Энд $|A \\cup B|$ нь дор хаяж нэг бүлэгт, $|A \\cap B|$ нь хоёуланд нь байгаа зүйлийн тоо.", "$|A \\cup B| = |A| + |B| - |A \\cap B|$. Here $|A \\cup B|$ is the number in at least one group and $|A \\cap B|$ the number in both."))


@F_.kind("figure", 1, [(9, 6, 11, 4, "A"), (7, 8, 12, 5, "B"), (10, 9, 6, 3, "m")])
def _(a, x, b, o, w):
    t = a + x + b + o
    v = {"A": a + x, "B": b + x, "m": a - b}[w]
    q = {"A": ("$A$ дугуйланд нийт хэдэн сурагч явдаг вэ?", "How many pupils in all go to club $A$?"), "B": ("$B$ дугуйланд нийт хэдэн сурагч явдаг вэ?", "How many pupils in all go to club $B$?"), "m": ("$A$ дугуйланд $B$ дугуйлангаас хэдэн сурагчаар олон явдаг вэ?", "How many more pupils go to club $A$ than to club $B$?")}[w]
    both = (x, "halfway", ("Энэ нь хоёуланд нь явдаг сурагчийн тоо.", "That is the number of pupils in both clubs."))
    s0 = f"$x = {t} - {a} - {b} - {o} = {x}$."
    if w == "m":
        why = (f"{s0} $A$ дугуйланд ${a} + {x} = {a + x}$, $B$ дугуйланд ${b} + {x} = {b + x}$. ${a + x} - {b + x} = {v}$.", f"{s0} Club $A$ has ${a} + {x} = {a + x}$ and club $B$ has ${b} + {x} = {b + x}$. ${a + x} - {b + x} = {v}$.")
        bad = [both, (a + x - b, "one-case", ("Хоёуланд нь явдаг сурагчид $B$ дугуйланд ч тоологдоно.", "The pupils in both count for club $B$ as well.")), (a + b, "added-not-subtracted", ("Ялгаврыг асуусан, нэмэхгүй.", "The question asks for the difference, not the sum."))]
    else:
        p, z = (a, b) if w == "A" else (b, a)
        why = (f"{s0} Зөвхөн энэ дугуйланд явдаг ${p}$, хоёуланд нь явдаг ${x}$ сурагчийг нэмнэ: ${p} + {x} = {v}$.", f"{s0} Add the ${p}$ pupils who go only to this club and the ${x}$ who go to both: ${p} + {x} = {v}$.")
        bad = [both, (p, "one-case", ("Хоёуланд нь явдаг сурагчид ч энэ дугуйланд явдаг.", "The pupils in both clubs belong to this club too.")), (z + x, "other-region", ("Энэ нь нөгөө дугуйлангийн тоо.", "That is the number for the other club.")), (p + x + o, "forgot-outside", ("Алинд нь ч явдаггүй сурагчдыг хасахаа мартжээ.", "The pupils who go to neither club were not taken away."))]
    return P(f"Зурагт ангийн ${t}$ сурагчийг $A$, $B$ дугуйланд явдгаар нь ангилав. Тойргуудын гаднах тоо нь алинд нь ч явдаггүй сурагчдын тоо. {q[0]}", f"The figure sorts the ${t}$ pupils of a class by whether they go to clubs $A$ and $B$. The number outside the circles counts pupils who go to neither. {q[1]}",
             N(v), ws(*bad), why, ("Дөрвөн хэсгийн нийлбэр ангийн бүх сурагчийн тоотой тэнцүү.", "The four parts together make the whole class."), [eq(f"{t}-{a}-{b}-{o}", x), eq({"A": f"{a}+{x}", "B": f"{b}+{x}", "m": f"({a}+{x})-({b}+{x})"}[w], v)], fig=venn(a, "x", b, o))


@F_.kind("multi-step", 2, [(100, 4, 6, 33), (120, 6, 8, 30), (90, 6, 9, 20)])
def _(n, p, q, v):
    m = lcm(p, q)
    a, b, c = n // p, n // q, n // m
    assert v == sum(x % p == 0 or x % q == 0 for x in range(1, n + 1)) == a + b - c
    return P(f"$1$-ээс ${n}$ хүртэлх натурал тоонуудын хэд нь {W(p, 'dat')} эсвэл {W(q, 'dat')} хуваагддаг вэ? Хоёуланд нь хуваагддаг тоо мөн орно.", f"How many of the natural numbers from $1$ to ${n}$ are divisible by ${p}$ or by ${q}$? Numbers divisible by both count too.",
             N(v), ws((a + b, "overlap-twice"), (a + b - n // (p * q), "product-not-lcm", (f"{W(p * q, 'dat')} хуваагдах тоог л хасжээ. {W(m, 'dat')} хуваагдах тоо бүр хоёуланд нь хуваагдана.", f"Only the multiples of ${p * q}$ were taken away. Every multiple of ${m}$ is divisible by both.")), (a + b - 2 * c, "overlap-lost"), (c, "only-overlap")),
             (f"Хоёуланд нь хуваагдах тоо нь {W(m, 'dat')} хуваагдана, учир нь хамгийн бага ерөнхий хуваагдагч нь ${m}$. {W(p, 'dat')}, {W(q, 'dat')}, {W(m, 'dat')} хуваагдах тоо харгалзан ${a}$, ${b}$, ${c}$ ширхэг. ${a} + {b} - {c} = {v}$.", f"The least common multiple is ${m}$, so the numbers divisible by both are the multiples of ${m}$. There are ${a}$, ${b}$ and ${c}$ multiples of ${p}$, ${q}$ and ${m}$. ${a} + {b} - {c} = {v}$."),
             (f"${p}$, ${q}$ хоёуланд нь хуваагдах хамгийн бага натурал тоо хэд вэ?", f"What is the smallest natural number divisible by both ${p}$ and ${q}$?"), [eq(f"lcm({p},{q})", m), eq(f"floor(Rational({n},{p}))+floor(Rational({n},{q}))-floor(Rational({n},{m}))", v)])


@F_.kind("compare", 3, [(30, 18, 20), (25, 9, 11), (40, 35, 28)])
def _(n, a, b):
    lo, hi = max(0, a + b - n), min(a, b)
    ok = [x for x in range(n + 1) if a - x >= 0 and b - x >= 0 and a + b - x <= n]
    assert (ok[0], ok[-1]) == (lo, hi)
    f = lambda x, y: f"${x},\\ {y}$"
    first = (f"Эдгээрийн дор хаяж нэгтэй сурагч {W(n, 'abl')} олон байж болохгүй: хамгийн цөөндөө ${a} + {b} - {n} = {lo}$.", f"At most ${n}$ pupils have at least one of them, so at least ${a} + {b} - {n} = {lo}$ have both.") if lo else (f"${a} + {b} = {a + b}$ нь {W(n, 'abl')} бага тул давхцахгүй байж болно: хамгийн цөөндөө $0$.", f"${a} + {b} = {a + b}$ is less than ${n}$, so the groups need not overlap: the smallest number is $0$.")
    return P(f"${n}$ сурагчаас ${a}$ нь дугуйтай, ${b}$ нь тэшүүртэй. Дугуй, тэшүүр хоёулаа байдаг сурагч хамгийн цөөндөө хэд, хамгийн олондоо хэд байж болох вэ? Хоёр тоог энэ дарааллаар бичээрэй.", f"Of ${n}$ pupils, ${a}$ have a bicycle and ${b}$ have skates. What are the smallest and the greatest possible numbers of pupils who have both? Write the two numbers in this order.",
             f(lo, hi), [(f(0, hi), "lower-end", (f"${a} + {b} = {a + b}$ нь {W(n, 'abl')} их тул зарим сурагч заавал хоёуланг нь эзэмшинэ.", f"${a} + {b} = {a + b}$ is more than ${n}$, so some pupils must have both.")), (f(lo, max(a, b)), "upper-end", ("Хоёулаа байдаг сурагч цөөн бүлгээсээ олон байж чадахгүй.", "There cannot be more pupils with both than pupils in the smaller group.")), (f(abs(a - b), hi), "difference", ("Хоёр бүлгийн ялгавар давхцлын хамгийн бага тоог өгөхгүй.", "The difference of the two groups does not give the smallest overlap.")), (f(lo, n), "upper-end", ("Хоёулаа байдаг сурагч нэг бүлгээсээ олон байж чадахгүй.", "There cannot be more pupils with both than pupils in one of the groups."))],
             (f"{first[0]} Цөөн бүлэг нь бүтнээрээ нөгөөд багтвал хамгийн олондоо ${hi}$.", f"{first[1]} If the smaller group lies wholly inside the other, the greatest number is ${hi}$."),
             ("Хоёр бүлгийг аль болох бага, дараа нь аль болох их давхцуулж зураарай.", "Draw the two groups with as little overlap as possible, then with as much as possible."), [eq(f"Max(0,{a}+{b}-{n})", lo), eq(f"Min({a},{b})", hi)])


@F_.kind("figure", 2, [(40, 22, 17, 8, ("a", "b")), (36, 19, 15, 10, ("a",)), (50, 24, 31, 6, ("a", "b", "out"))])
def _(n, a, b, o, sh):
    x, un = a + b - (n - o), n - o
    parts = {"a": a - x, "ab": x, "b": b - x, "out": o}
    assert min(parts.values()) > 0 and sum(parts.values()) == n
    v = sum(parts[s] for s in sh)
    cal = {2: f"{a - x} + {b - x}", 1: f"{a} - {x}", 3: f"{n} - {x}"}[len(sh)]
    say = {2: ("Будсан хэсэгт яг нэг дугуйланд явдаг сурагчид байна", "The shaded part holds those who go to exactly one club"), 1: ("Будсан хэсэгт зөвхөн $A$ дугуйланд явдаг сурагчид байна", "The shaded part holds those who go only to $A$"), 3: ("Будсан хэсэгт хоёуланд нь явдгаас бусад бүх сурагч байна", "The shaded part holds everybody except those who go to both")}[len(sh)]
    return P(f"${n}$ сурагчаас ${a}$ нь $A$ дугуйланд, ${b}$ нь $B$ дугуйланд явдаг, ${o}$ нь алинд нь ч явдаггүй. Зургийн будсан хэсэгт хэдэн сурагч байна вэ?", f"Of ${n}$ pupils, ${a}$ go to club $A$, ${b}$ go to club $B$ and ${o}$ go to neither. How many pupils are in the shaded part of the figure?",
             N(v), ws((x, "only-overlap", ("Энэ нь хоёуланд нь явдаг сурагчийн тоо.", "That is the number who go to both clubs.")), (un, "other-region", ("Энэ нь дор хаяж нэг дугуйланд явдаг сурагчийн тоо.", "That is the number who go to at least one club.")), (a, "other-region", ("Энэ нь $A$ дугуйлангийн бүх сурагч, давхцал нь ч орсон.", "That is everybody in club $A$, the overlap included."))),
             (f"Дор хаяж нэг дугуйланд ${n} - {o} = {un}$, хоёуланд нь ${a} + {b} - {un} = {x}$. {say[0]}: ${cal} = {v}$.", f"At least one club: ${n} - {o} = {un}$. Both: ${a} + {b} - {un} = {x}$. {say[1]}: ${cal} = {v}$."),
             ("Эхлээд хоёуланд нь явдаг сурагчийн тоог олоорой.", "First find how many go to both clubs."), [eq(f"{a}+{b}-({n}-{o})", x), eq(cal, v)], fig=venn(shade=sh))


D3 = [dict(a=5, b=7, c=4, ab=3, ac=2, bc=6, out=9, abc=4), dict(a=8, b=6, c=9, ab=5, ac=3, bc=2, out=7, abc=4), dict(a=6, b=4, c=8, ab=2, ac=5, bc=3, out=10, abc=7)]


@F_.kind("figure", 2, [(0, "two"), (1, "all"), (2, "B")])
def _(i, w):
    d = D3[i]
    x, t = d["abc"], sum(d.values())
    A_, B_ = d["a"] + d["ab"] + d["ac"] + x, d["b"] + d["ab"] + d["bc"] + x
    three = (x, "halfway", ("Энэ нь гурвууланд нь явдаг сурагчийн тоо.", "That is the number who go to all three."))
    first = (f"Зургийн бусад тооны нийлбэр ${t - x}$ тул $x = {t} - {t - x} = {x}$.", f"The other numbers in the figure add up to ${t - x}$, so $x = {t} - {t - x} = {x}$.")
    sx = f"{t}-{t - x}"
    if w == "two":
        v, sv = d["ab"] + d["ac"] + d["bc"] + x, f"{d['ab']} + {d['ac']} + {d['bc']} + {x}"
        st = (f"Нийт ${t}$ сурагч байна. Дор хаяж хоёр дугуйланд хэдэн сурагч явдаг вэ?", f"There are ${t}$ pupils in all. How many go to at least two clubs?")
        bad = [three, (v - x, "one-case", ("Гурвууланд нь явдаг сурагч ч дор хаяж хоёрт явдаг.", "Pupils in all three clubs also go to at least two.")), (d["a"] + d["b"] + d["c"], "opposite-count", ("Энэ нь яг нэг дугуйланд явдаг сурагчийн тоо.", "That is the number who go to exactly one club."))]
    elif w == "all":
        v, sv, sx = t, f"{t - x} + {x}", f"{A_}-{d['a']}-{d['ab']}-{d['ac']}"
        st = (f"$A$ дугуйланд нийт ${A_}$ сурагч явдаг. Зурагт нийт хэдэн сурагчийг харуулсан бэ?", f"Club $A$ has ${A_}$ pupils in all. How many pupils does the whole figure show?")
        bad = [three, (t - x, "one-case", ("Гурвууланд нь явдаг сурагчдыг орхижээ.", "The pupils who go to all three clubs were left out.")), (t - d["out"], "forgot-outside", ("Алинд нь ч явдаггүй сурагчид зурагт бас бий.", "The pupils who go to no club are in the figure too."))]
        first = (f"$A$ тойрогт $x = {A_} - {d['a']} - {d['ab']} - {d['ac']} = {x}$. Бусад хэсгийн нийлбэр ${t - x}$.", f"In circle $A$ we get $x = {A_} - {d['a']} - {d['ab']} - {d['ac']} = {x}$. The other parts add up to ${t - x}$.")
    else:
        v, sv = B_, f"{d['b']} + {d['ab']} + {d['bc']} + {x}"
        st = (f"Нийт ${t}$ сурагч байна. $B$ дугуйланд хэдэн сурагч явдаг вэ?", f"There are ${t}$ pupils in all. How many of them go to club $B$?")
        bad = [three, (d["b"], "one-case", ("Зөвхөн $B$ дугуйланд явдаг сурагчдыг тоолжээ.", "Only the pupils who go to $B$ and nowhere else were counted.")), (v - x, "one-case", ("Гурвууланд нь явдаг сурагчид бас $B$ дугуйланд явдаг.", "The pupils in all three clubs go to $B$ too."))]
    return P(f"Зурагт $A$, $B$, $C$ дугуйланд явдаг сурагчдын тоог хэсэг бүрд нь бичив. Тойргуудын гаднах тоо нь алинд нь ч явдаггүй сурагчдын тоо. {st[0]}", f"The figure shows how many pupils go to clubs $A$, $B$ and $C$, part by part. The number outside the circles counts those who go to none. {st[1]}",
             N(v), ws(*bad), (f"{first[0]} ${sv} = {v}$.", f"{first[1]} ${sv} = {v}$."), ("Эхлээд $x$-ийг олоорой.", "Find $x$ first."), [eq(sx, x), eq(sv, v)], fig=venn3({**d, "abc": "x"}))


RC = [((1, 1, 6, 5), (4, 3, 9, 7), 0), ((1, 2, 7, 4), (3, 1, 5, 7), 0), ((0, 1, 6, 5), (3, 3, 9, 6), 1)]


@F_.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    r1, r2, one = RC[i]
    sq = lambda r: {(x, y) for x in range(r[0], r[2]) for y in range(r[1], r[3])}
    a, b = sq(r1), sq(r2)
    c, u = len(a & b), len(a | b)
    v = u - c if one else u
    out = lambda r: [(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3]), (r[0], r[1])]
    q = ("Яг нэг тэгш өнцөгтөд орсон хэдэн нүд байна вэ?", "How many squares of the grid lie in exactly one of the rectangles?") if one else ("Хоёр тэгш өнцөгт нийлээд хэдэн нүдийг хучсан бэ?", "How many squares of the grid do the two rectangles cover together?")
    s = f"{len(a)} + {len(b)} - " + (f"2 \\cdot {c}" if one else str(c))
    third = (u, "overlap-once", ("Давхцлыг нэг л удаа хасжээ. Давхцсан нүд хоёр тэгш өнцөгтөд ордог тул огт тоологдох ёсгүй.", "The overlap was taken away only once. Those squares lie in both rectangles, so they must not be counted at all.")) if one else (u - c, "overlap-lost", ("Давхцлыг хоёр удаа хасжээ. Давхцсан нүд ч хучигдсан.", "The overlap was taken away twice. Those squares are covered too."))
    return P(f"Дөрвөлжин шугамтай цаасан дээр зурсан хоёр тэгш өнцөгт зурагт давхцаж байна. {q[0]}", f"The figure shows two overlapping rectangles on squared paper. {q[1]}",
             N(v), ws((len(a) + len(b), "overlap-twice", ("Давхцсан нүднүүдийг хасаагүй байна.", "The squares of the overlap were not taken away.")), third, (c, "only-overlap"), (max(len(a), len(b)), "one-case", ("Зөвхөн нэг тэгш өнцөгтийг тоолжээ.", "Only one of the rectangles was counted."))),
             (f"Тэгш өнцөгтүүд ${len(a)}$ ба ${len(b)}$ нүдтэй, давхцал ${c}$ нүдтэй. {'Давхцлыг хоёулангаас нь хасна' if one else 'Давхцлыг нэг удаа хасна'}: ${s} = {v}$.", f"The rectangles have ${len(a)}$ and ${len(b)}$ squares, and the overlap has ${c}$. {'Take the overlap away from both' if one else 'Take the overlap away once'}: ${s} = {v}$."),
             ("Давхцсан хэсэг нь өөрөө тэгш өнцөгт. Хэдэн нүдтэй вэ?", "The overlap is a rectangle too. How many squares has it?"), [eq(py(s), v)], fig=plane(x=(0, 10), y=(0, 8), bare=True, paths=[out(r1), out(r2)]))


CODE = [(10, 4, (1,), (0,), ("ПИН код $0$-ээс $9$ хүртэлх дөрвөн цифрээс бүрдэнэ, $0$-ээр эхэлж болно, цифр давтагдаж болно. $1$-ээр эхэлдэг эсвэл $0$-ээр төгсдөг хэдэн код байх вэ?", "A PIN code has four digits from $0$ to $9$. It may begin with $0$, and digits may be repeated. How many codes begin with $1$ or end with $0$?")),
        (2, 8, (1,), (0, 0), ("Найман оронтой код зөвхөн $0$, $1$ цифрээс бүрдэнэ, $0$-ээр эхэлж болно. $1$-ээр эхэлдэг эсвэл сүүлийн хоёр цифр нь $0$ байх хэдэн код байх вэ?", "A code has eight places, each filled with $0$ or $1$, and may begin with $0$. How many codes begin with $1$ or have $0$ in both of the last two places?")),
        (5, 3, (0,), (0,), ("Гурван үсэгтэй кодыг $A$, $B$, $C$, $D$, $E$ үсгээр бичнэ, үсэг давтагдаж болно. $A$ үсгээр эхэлдэг эсвэл $A$ үсгээр төгсдөг хэдэн код байх вэ?", "Codes of three letters are written with $A$, $B$, $C$, $D$, $E$, and letters may be repeated. How many codes begin with $A$ or end with $A$?"))]


@F_.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    n, k, s, e, st = CODE[i]
    al = list(product(range(n), repeat=k))
    f, g = [t[:len(s)] == s for t in al], [t[-len(e):] == e for t in al]
    a, b, c, v = sum(f), sum(g), sum(x and y for x, y in zip(f, g)), sum(x or y for x, y in zip(f, g))
    assert v == a + b - c
    ea, eb, ec = k - len(s), k - len(e), k - len(s) - len(e)
    sc = f"${n}^{ec} = {c}$" if ec > 1 else f"${c}$"
    return P(f"{st[0]} Хоёр нөхцөлийг зэрэг хангасан код мөн орно.", f"{st[1]} Codes that do both count too.",
             N(v), ws((a + b, "overlap-twice"), (a + b - 2 * c, "overlap-lost"), (c, "only-overlap"), (n ** k - v, "opposite-count")),
             (f"Эхний нөхцөлийг ${n}^{ea} = {a}$, хоёр дахийг ${n}^{eb} = {b}$, хоёуланг нь {sc} код хангана. ${a} + {b} - {c} = {v}$.", f"The first condition gives ${n}^{ea} = {a}$ codes, the second ${n}^{eb} = {b}$, and both together {sc}. ${a} + {b} - {c} = {v}$."),
             ("Нөхцөл бүр зарим байрыг тогтооно. Хэдэн байр чөлөөтэй үлдэх вэ?", "Each condition fixes some places. How many places stay free?"), [eq(f"{n}**{ea}+{n}**{eb}-{n}**{ec}", v)])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Тоолсон дүн бүрийг шалгаж, алдааг олоод зөв хариуг бичээрэй.", "Check each count, find what is wrong and write the right answer."),
         ("Давхар тоолсон, дутуу тоолсон алдааг олж засах.", "Find and correct double counting and missing cases."),
         ("Тооллыг жижиг жишээ дээр жагсааж шалгана. Нэг үр дүн хоёр удаа орсон уу, нэг нь орхигдсон уу?", "Test the count on a small case by listing. Is a result counted twice, or is one left out?"))


@G.kind("find-the-mistake", 2, [(5, 3), (3, 4), (10, 2)])
def _(n, k):
    v = sum(0 in t for t in product(range(n), repeat=k))
    w = k * n ** (k - 1)
    assert v == n ** k - (n - 1) ** k and w > v
    pl = "" if k == 2 else f"^{k - 1}"
    return P(f"${n}$ өөр үсгээр {KW[k][0]} үсэгтэй код бичнэ, тэдгээр үсгийн нэг нь $A$, үсэг давтагдаж болно. $A$ үсэг дор хаяж нэг удаа орсон кодыг Бат ингэж тоолжээ: «$A$ үсгийн байр ${k}$ янз, бусад байранд дурын үсэг, ${k} \\cdot {n}{pl} = {w}$». Зөв тоог олоорой.", f"Codes of {KW[k][1]} letters are written with ${n}$ different letters, one of them $A$, and letters may be repeated. Bat counts the codes that contain $A$ at least once: “There are ${k}$ places for $A$, any letters go in the other places, so ${k} \\cdot {n}{pl} = {w}$.” Find the right number.",
             N(v), ws(((n - 1) ** k, "opposite-count"), (k * (n - 1) ** (k - 1), "one-case", ("Зөвхөн яг нэг $A$ орсон кодыг тоолжээ.", "Only the codes with exactly one $A$ were counted.")), (n ** k, "no-condition"), (v - 1, "neighbour")),
             (f"Хоёр ба түүнээс олон $A$ үсэгтэй кодыг Бат хэд хэдэн удаа тоолжээ. Гүйцээлтээр: ${n}^{k} - {n - 1}^{k} = {n ** k} - {(n - 1) ** k} = {v}$.", f"Bat counted a code with more than one $A$ several times. Use the opposite: ${n}^{k} - {n - 1}^{k} = {n ** k} - {(n - 1) ** k} = {v}$."),
             ("Бүх үсэг нь $A$ байх кодыг Бат хэдэн удаа тоолсон бэ?", "How many times did Bat count the code in which every letter is $A$?"), [eq(f"{n}**{k}-({n}-1)**{k}", v), eq(f"{k}*{n}**({k}-1)", w)])


@G.kind("find-the-mistake", 2, [(3, 7), (5, 5), (1, 9)])
def _(d, h):
    up = [n for n in range(10, 100) if n // 10 - n % 10 == d]
    dn = [n for n in range(10, 100) if n % 10 - n // 10 == d]
    v = 2 * h - 1
    assert (len(up), len(dn)) == (h, h - 1)
    return P(f"Хоёр цифр нь {W(d, 'ins')} ялгаатай хоёр оронтой тоог Сараа ингэж тоолжээ: «Аравтын орны цифр нь их байх тоо ${h}$ байна, хамгийн бага нь ${up[0]}$, хамгийн их нь ${up[-1]}$. Урвуугаар нь бичвэл дахиад ${h}$ тоо гарна. Нийт ${2 * h}$». Зөв тоог олоорой.", f"Saraa counts the two-digit numbers whose digits differ by ${d}$: “With a greater tens digit there are ${h}$. The smallest is ${up[0]}$ and the greatest is ${up[-1]}$. Written backwards they give ${h}$ more. Together ${2 * h}$.” Find the right number.",
             N(v), ws((h, "one-case", ("Нэгжийн орны цифр нь их байх тоонуудыг орхижээ.", "The numbers with a greater units digit were left out.")), (h - 1, "one-case", ("Аравтын орны цифр нь их байх тоонуудыг орхижээ.", "The numbers with a greater tens digit were left out.")), (v - 1, "neighbour", (f"${up[0]}$ өөрөө тохирно. Зөвхөн урвуу бичлэгийг нь хасна.", f"The number ${up[0]}$ itself fits. Only its reverse has to go."))),
             (f"{W(up[0], 'acc')} урвуугаар бичвэл $0{d}$ болно. Энэ нь хоёр оронтой тоо биш. Тиймээс ${h} + {h - 1} = {v}$.", f"Written backwards ${up[0]}$ becomes $0{d}$, which is not a two-digit number. So ${h} + {h - 1} = {v}$."),
             ("Сараагийн эхний хэсгийн тоо бүрийг урвуугаар бичиж үзээрэй.", "Write each number of Saraa's first group backwards and look at it."), [eq(f"{h}+{h}-1", v), eq(f"10-{d}", h)])


@G.kind("find-the-mistake", 2, [(40, 22, 17, 9), (35, 20, 18, 8), (30, 16, 11, 5)])
def _(n, a, b, x):
    u = a + b - x
    v = n - u
    assert u == len(set(range(a)) | set(range(a - x, a - x + b))) and v > 0
    c = n - a - b
    return P(f"${n}$ сурагчаас ${a}$ нь математикт, ${b}$ нь физикт дуртай, ${x}$ нь хоёуланд нь дуртай. Алинд нь ч дургүй сурагчийн тоог Дорж ${n} - ({a} + {b}) = {c}$ гэж бодов. Венн диаграммыг цаасан дээрээ хуулж бөглөөд, зөв тоог олоорой.", f"Of ${n}$ pupils, ${a}$ like maths, ${b}$ like physics and ${x}$ like both. Dorj finds the number who like neither: ${n} - ({a} + {b}) = {c}$. Copy the Venn diagram, fill it in and find the right number.",
             N(v), ws((u, "opposite-count", ("Энэ нь дор хаяж нэгд нь дуртай сурагчийн тоо.", "That is the number who like at least one of them.")), (v + x, "overlap-lost", ("Хоёуланд нь дуртай сурагчдыг огт хасаагүй байна. Тэднийг нэг удаа хасна.", "The pupils who like both were not taken away at all. They have to go once.")), (n - a, "one-case", ("Зөвхөн физикт дуртай сурагчдыг хасаагүй байна.", "Those who like only physics were not taken away.")), (n - b, "one-case", ("Зөвхөн математикт дуртай сурагчдыг хасаагүй байна.", "Those who like only maths were not taken away."))),
             (f"Хоёуланд нь дуртай ${x}$ сурагчийг Дорж хоёр удаа хасжээ. Дор хаяж нэгд нь дуртай ${a} + {b} - {x} = {u}$. ${n} - {u} = {v}$.", f"Dorj took away the ${x}$ pupils who like both twice. At least one: ${a} + {b} - {x} = {u}$. ${n} - {u} = {v}$."),
             ("Дундах хэсгээс эхэлж бөглөөрэй.", "Fill in the middle part first."), [eq(f"{n}-({a}+{b}-{x})", v), eq(f"{n}-({a}+{b})", c)], fig=venn(names=(("М", "M"), ("Ф", "P"))))


@G.kind("find-the-mistake", 2, [(4,), (5,), (6,)])
def _(n):
    v = sum(t.count("H") >= 2 for t in product("HT", repeat=n))
    assert v == 2 ** n - 1 - n
    return P(f"Зоосыг ${n}$ удаа шидэхэд сүлд дор хаяж хоёр удаа буух үр дүнг Номин ингэж тоолжээ: «Нийт $2^{n} = {2 ** n}$. Эсрэг нь сүлд нэг ч удаа буухгүй, $1$ үр дүн. ${2 ** n} - 1 = {2 ** n - 1}$». Зөв тоог олоорой.", f"A coin is tossed ${n}$ times. Nomin counts the results with at least two heads: “There are $2^{n} = {2 ** n}$ results. The opposite is no heads, $1$ result. ${2 ** n} - 1 = {2 ** n - 1}$.” Find the right number.",
             N(v), ws((2 ** n - n, "one-case", ("Нэг ч сүлдгүй үр дүнг хасаагүй байна.", "The result with no heads was not taken away.")), (n + 1, "opposite-count"), (2 ** n - 2, "one-case", (f"Яг нэг сүлдтэй үр дүн $1$ биш, ${n}$ байдаг.", f"There are ${n}$ results with exactly one head, not $1$.")), (2 ** n, "no-condition")),
             (f"Дор хаяж хоёрын эсрэг нь $0$ эсвэл $1$ сүлд. Сүлдгүй нь $1$, яг нэг сүлдтэй нь ${n}$ үр дүн. ${2 ** n} - 1 - {n} = {v}$.", f"The opposite of at least two is $0$ or $1$ heads. No heads: $1$ result. Exactly one head: ${n}$ results. ${2 ** n} - 1 - {n} = {v}$."),
             ("Яг нэг удаа сүлдтэй тал буусан үр дүн нөхцөлийг хангах уу?", "Does a result with exactly one head fit the condition?"), [eq(f"2**{n}-1-{n}", v)])


@G.kind("find-the-mistake", 3, [(((8, 3),), 6), (((12, 5),), 20), (((12, 5), (20, 6)), 60)])
def _(fs, vert):
    # fs: (number of faces, sides of each); vert: the number of vertices, for the Euler check
    KG = {3: ("гурвалжин", "triangles"), 5: ("таван өнцөгт", "pentagons"), 6: ("зургаан өнцөгт", "hexagons")}
    t, nf = sum(c * k for c, k in fs), sum(c for c, _ in fs)
    v = t // 2
    assert vert - v + nf == 2 and t % 2 == 0
    r = " + ".join(f"{c} \\cdot {k}" for c, k in fs)
    if len(fs) == 1:
        c, k = fs[0]
        st = (f"Олон талст ${c}$ талстай, талс бүр нь {KG[k][0]}.", f"A solid has ${c}$ flat faces, and all of them are {KG[k][1]}.")
    else:
        st = (f"Олон талстын {', '.join(f'${c}$ талс нь {KG[k][0]}' for c, k in fs)}, өөр талс байхгүй.", f"A solid has flat faces only: {' and '.join(f'${c}$ {KG[k][1]}' for c, k in fs)}.")
    return P(f"{st[0]} Тэмүүлэн ирмэгийн тоог ${r} = {t}$ гэж олжээ. Зөв тоог олоорой.", f"{st[1]} Temuulen finds ${r} = {t}$ edges. Find the right number.",
             N(v), ws((vert, "wrong-share", ("Энэ нь оройн тоо. Нэг ирмэг дээр яг $2$ талс нийлдэг.", "That is the number of vertices. Exactly $2$ faces meet along one edge.")), (nf, "one-stage", ("Энэ нь талсын тоо.", "That is the number of faces.")), (t - nf, "subtracted-not-halved", ("Талсын тоог хасжээ. Ирмэг бүр хоёр удаа тоологдсон тул $2$-т хуваана.", "The number of faces was taken away. Every edge was counted twice, so divide by $2$."))),
             (f"Талс бүрийн талыг нийлүүлбэл ${t}$. Гэхдээ ирмэг бүр хоёр талсад зэрэг хамаарах тул хоёр удаа тоологдсон: ${t} \\div 2 = {v}$.", f"The sides of all the faces add up to ${t}$. But every edge belongs to two faces, so it was counted twice: ${t} \\div 2 = {v}$."),
             ("Нэг ирмэг энэ тооллод хэдэн удаа орсон бэ?", "How many times is one edge counted here?"), [eq(f"Rational({py(r)},2)", v)])


W3 = {"always": ("үргэлж", "always"), "sometimes": ("заримдаа", "sometimes"), "never": ("хэзээ ч үгүй", "never")}
CLAIM = [("sometimes", ("Дор хаяж нэг дугуйланд явдаг сурагчийн тоо нь $A$ ба $B$ дугуйлангийн сурагчийн тооны нийлбэртэй тэнцүү.", "The number of pupils in at least one club is equal to the sum of the numbers in $A$ and in $B$."),
          ("Хоёуланд нь явдаг сурагч байхгүй бол тэнцүү, нэг ч байвал нийлбэр нь илүү гарна.", "It is true when nobody is in both clubs. As soon as somebody is, the sum is greater."),
          {"always": ("Хоёуланд нь явдаг нэг сурагчтай жишээ авч үзээрэй.", "Try an example with one pupil in both clubs."), "never": ("Хоёр дугуйлан огт давхцахгүй жишээ авч үзээрэй.", "Try an example in which the clubs do not overlap.")}),
         ("never", ("Дор хаяж нэг дугуйланд явдаг сурагчийн тоо нь $A$ дугуйлангийн сурагчийн тооноос бага.", "The number of pupils in at least one club is less than the number in $A$."),
          ("$A$ дугуйлангийн сурагч бүр дор хаяж нэг дугуйланд явдаг тул энэ тоо $A$ дугуйлангийнхаас бага байж чадахгүй.", "Every pupil of $A$ is in at least one club, so that number cannot be less than the number in $A$."),
          {"always": ("$A$ дугуйлангийн сурагчид өөрсдөө ч дор хаяж нэг дугуйланд явдаг.", "The pupils of $A$ are themselves in at least one club."), "sometimes": ("Тийм жишээ гаргаж үзээрэй. $A$ дугуйлангийн сурагч бүр аль хэдийн тоологдсон.", "Try to make such an example. Every pupil of $A$ is already counted.")}),
         ("always", ("Хоёуланд нь явдаг сурагчийн тоо $B$ дугуйлангийн сурагчийн тооноос ихгүй.", "The number of pupils in both clubs is not greater than the number in $B$."),
          ("Хоёуланд нь явдаг сурагч бүр $B$ дугуйланд явдаг тул тэдний тоо $B$ дугуйлангийнхаас их байж чадахгүй.", "Every pupil in both clubs is a pupil of $B$, so there cannot be more of them than pupils of $B$."),
          {"never": ("Хоёр дугуйлан давхцахгүй жишээ авч үзээрэй. Өгүүлбэр үнэн болно.", "Take two clubs that do not overlap. The sentence is then true."), "sometimes": ("Өгүүлбэр худал болох жишээ байхгүй. Хоёуланд нь явдаг хүн $B$ дугуйланд ч явдаг.", "There is no example in which it is false. A pupil in both is a pupil of $B$.")})]


@G.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    a, c, why, f = CLAIM[i]
    bad = [(W3[k], "claim", f[k]) for k in f] + [(("$A$, $B$ тэнцүү үед л", "only when $A$ and $B$ are equal"), "claim", ("Хоёр дугуйлангийн сурагчийн тоо тэнцүү эсэх нь үүнийг шийдэхгүй.", "Whether the clubs have equal numbers does not decide this."))]
    return P(f"Сурагчид $A$, $B$ хоёр дугуйланд явдаг. «{c[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"Pupils go to two clubs, $A$ and $B$. “{c[1]}” How often is this sentence true? Answer with one word: always, sometimes or never.",
             W3[a], bad, why, ("Давхцаагүй, хэсэгчлэн давхцсан, нэг нь нөгөөдөө багтсан гурван диаграмм зураад шалгаарай.", "Draw three diagrams: no overlap, some overlap, and one club inside the other."), None)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Аргуудыг хослуулах", "Mixing the methods"),
         ("Бодлогоос аргаа өөрөө олно: алхам, тохиолдол, гүйцээлт, тэгш хэм.", "Find the method yourself: steps, cases, the opposite or symmetry."),
         ("Хэд хэдэн тооллын санааг нэг бодлогод нийлүүлэх.", "Use several counting ideas in one problem."),
         ("Нэг зүйлийг хоёр талаас нь тоолох, тэнцүү хэсгүүдийг хослуулах боломжийг хайна.", "Look for a way to count one thing from two sides, or to pair off equal parts."))


def stair_fig(n, bad):
    pts, objs = {"s0": (0, 0), "g": (1.2, 0)}, [seg("s0", "g")]
    x, y, last = 1.2, 0, "g"
    for i in range(1, n + 1):
        pts[f"u{i}"], pts[f"v{i}"], pts[f"n{i}"] = (x, y + .8), (x + 1.2, y + .8), (x + .55, y + 1.25)
        objs += [seg(last, f"u{i}"), seg(f"u{i}", f"v{i}", **({"dashed": True} if i == bad else {})), note(f"n{i}", "×" if i == bad else i)]
        x, y, last = x + 1.2, y + .8, f"v{i}"
    return geo_fig(pts, objs, height=190)


@H.kind("figure", 3, [(7, 4), (9, 4), (8, 5)])
def _(n, bad):
    f = lambda k: 1 if k <= 1 else f(k - 1) + f(k - 2)

    def go(at):
        return 1 if at == n else sum(go(at + s) for s in (1, 2) if at + s <= n and at + s != bad)
    v, a, b = go(0), f(bad - 1), f(n - bad - 1)
    assert v == a * b
    ways = {-1: 0, 0: 1}
    for k in range(1, n + 1):
        ways[k] = 0 if k == bad else ways[k - 1] + ways[k - 2]
    seq = lst(ways[k] for k in range(1, n + 1))
    return P(f"Зурагт ${n}$ гишгүүртэй шатыг үзүүлэв. Болд доороос эхлээд алхам бүрдээ $1$ эсвэл $2$ гишгүүр дээшилнэ. × тэмдэг тавьсан ${bad}$ дэх гишгүүр эвдэрсэн тул түүн дээр гишгэхгүй. Тэр хамгийн дээд гишгүүрт хэдэн янзаар гарч болох вэ?", f"The figure shows a staircase with ${n}$ steps. Bold starts at the bottom and goes up $1$ or $2$ steps at a time. Step ${bad}$, marked ×, is broken, so he does not tread on it. In how many ways can he get to the top step?",
             N(v), ws((f(n), "no-condition", ("Эвдэрсэн гишгүүрийг тооцоогүй байна.", "The broken step was not taken into account.")), (f(bad) * f(n - bad), "opposite-count", ("Энэ нь эвдэрсэн гишгүүр дээр гишгэх аргуудын тоо.", "That is the number of ways that tread on the broken step.")), (a + b, "added-stages", ("Эвдэрсэн гишгүүрээс өмнөх ба дараах хэсгийн аргыг нэмжээ. Үржүүлнэ.", "The ways before and after the broken step were added. They are multiplied.")), (a, "one-stage", ("Зөвхөн эвдэрсэн гишгүүр хүртэлх хэсгийг тоолжээ.", "Only the part below the broken step was counted."))),
             (f"Нэг гишгүүрт хүрэх аргын тоо нь өмнөх хоёр байрлалд хүрэх аргын тооны нийлбэр, эвдэрсэн гишгүүрт $0$. Доороос эхлэн гишгүүр бүрд {seq} арга. Хариу ${v}$.", f"The number of ways to reach a step is the sum of the numbers for the two places below it, and it is $0$ for the broken step. From the bottom up the steps get {seq}. The answer is ${v}$."),
             ("Гишгүүр бүрд хэдэн янзаар хүрэхийг доороос нь эхлэн бичээрэй.", "Starting from the bottom, write on every step in how many ways it can be reached."), [eq(f"fibonacci({bad})*fibonacci({n - bad})", v)], fig=stair_fig(n, bad))


@H.kind("multi-step", 3, [(3, 2), (3, 5), (4, 10)])
def _(k, m):
    lo, c = 10 ** (k - 1), 10 // m
    v = sum(sum(map(int, str(x))) % m == 0 for x in range(lo, 10 * lo))
    r = " \\cdot ".join(["9"] + ["10"] * (k - 2) + [str(c)])
    assert v == eval(py(r))
    q = ("тэгш байх", "even") if m == 2 else (f"{W(m, 'dat')} хуваагдах", f"divisible by ${m}$")
    nx = {2: ("хоёр", "two"), 3: ("гурван", "three")}[k - 1]
    return P(f"Цифрүүдийн нийлбэр нь {q[0]} {KW[k][0]} оронтой хэдэн тоо байдаг вэ?", f"How many {KW[k][1]}-digit numbers have a digit sum that is {q[1]}?",
             N(v), ws((9 * lo, "no-condition"), (lo * c, "zero-first"), (9 ** (k - 1) * c, "zero-never", ("Дунд талын оронд $0$ байж болно. Түүнийг орхижээ.", "$0$ may stand in a middle place. It was left out.")), (v // c, "one-stage", ("Сүүлийн цифр нэг л янзаар тохирдог гэж үзжээ.", "This takes only one last digit that fits."))),
             (f"Эхний {nx[0]} цифр ямар ч байсан сүүлийн цифр яг ${c}$ янзаар тохирно. Эхний цифр $0$ биш: ${r} = {v}$.", f"Whatever the first {nx[1]} digits are, exactly ${c}$ last {'digit fits' if c == 1 else 'digits fit'}. The first digit is not $0$: ${r} = {v}$."),
             ("Сүүлийнхээс бусад цифрийг дурын байдлаар бичээд, сүүлийн цифр хэдэн янз байж болохыг олоорой.", "Write all digits but the last as you like. How many last digits then fit?"), [eq(py(r), v)])


ONE = [  # every step changes one number by exactly one, so count the steps through that number
    (("Багийн тэмцээнд $40$ баг оролцоно. Тоглолт бүрд хоёр баг тоглож, хожигдсон баг шууд хасагдана. Тэнцээ гарахгүй. Ганц баг үлдэх хүртэл нийт хэдэн тоглолт болох вэ?", "$40$ teams enter a competition. Two teams play in each game, and the loser is out at once. There are no draws. How many games are played until only one team is left?"),
     39, "40-1", [(20, "one-stage", ("Зөвхөн эхний шатны тоглолтыг тоолжээ.", "Only the games of the first round were counted.")), (780, "no-condition", ("Бүх баг хоорондоо тоглоно гэж үзжээ. Хожигдсон баг цааш тоглохгүй.", "This lets every team play every other. A team that has lost plays no more.")), (40, "neighbour", ("Аварга баг хасагдахгүй.", "The winner of the competition is never put out."))],
     ("Тоглолт бүрд яг нэг баг хасагдана. $40$ багаас нэг нь үлдэх тул $40 - 1 = 39$ баг хасагдана. Тиймээс $39$ тоглолт болно.", "Each game puts out exactly one team. One of the $40$ teams is left, so $40 - 1 = 39$ teams go out. That takes $39$ games."),
     ("Нэг тоглолтын дараа хэдэн баг хасагдах вэ? Нийт хэдэн баг хасагдах ёстой вэ?", "How many teams go out after one game? How many must go out in all?")),
    (("Ширээний теннисний тэмцээнд $16$ хүн оролцов. Тоглолт бүрд хоёр хүн тоглож, нэг нь хожигдоно. Хоёр дахь удаагаа хожигдсон хүн хасагдана. Ганц хүн үлдэхэд тэмцээн дуусав. Тэр хүн яг нэг удаа хожигдсон байв. Нийт хэдэн тоглолт болсон бэ?", "$16$ people entered a table tennis competition. Two people play in each game and one of them loses. A person who loses for the second time is out. The competition ended when only one person was left, and that person had lost exactly once. How many games were played?"),
     31, "15*2+1", [(30, "one-case", ("Аваргын ганц хожигдлыг орхижээ.", "The one game that the winner lost was left out.")), (32, "extra-case", ("Аварга хоёр удаа хожигдоогүй.", "The winner did not lose twice.")), (15, "one-stage", ("Хасагдсан хүн бүр нэг биш, хоёр удаа хожигдсон.", "Everybody who went out had lost twice, not once."))],
     ("Тоглолт бүрд яг нэг хожигдол гарна, тиймээс хожигдлыг тоолъё. Хасагдсан $15$ хүн тус бүр $2$, аварга $1$ удаа хожигдсон: $15 \\cdot 2 + 1 = 31$.", "Each game gives exactly one loss, so count the losses. Each of the $15$ people who went out lost $2$ times and the winner lost once: $15 \\cdot 2 + 1 = 31$."),
     ("Тоглолтын оронд хожигдлыг тоолоорой.", "Count the losses instead of the games.")),
    (("Шоколад $4$ мөр, $6$ багана жижиг хэсгээс бүрдэнэ. Нэг удаад нэг л бүтэн хэсгийг авч, шугамын дагуу хоёр хуваан хугална. Хэд хэдэн хэсгийг давхарлаж хугалахгүй. Бүх жижиг хэсгийг салгахын тулд хэдэн удаа хугалах вэ?", "A bar of chocolate has $4$ rows and $6$ columns of small pieces. You break one single part at a time along a line into two. Parts may not be stacked and broken together. How many breaks separate all the small pieces?"),
     23, "4*6-1", [(24, "neighbour", ("Эхэнд нэг бүтэн хэсэг аль хэдийн байсан.", "There was already one part at the start.")), (8, "one-stage", ("Зөвхөн шугамыг тоолжээ. Салсан хэсэг бүрийг тусад нь хугална.", "Only the lines were counted. Every separate part has to be broken on its own.")), (10, "added-stages", ("Мөр, баганын тоог нэмжээ.", "The numbers of rows and columns were added."))],
     ("Хугалах бүрд хэсгийн тоо яг нэгээр нэмэгдэнэ. Эхэнд $1$, эцэст нь $4 \\cdot 6 = 24$ хэсэг байна. $24 - 1 = 23$.", "Every break makes exactly one part more. There is $1$ part at the start and there are $4 \\cdot 6 = 24$ at the end. $24 - 1 = 23$."),
     ("Нэг удаа хугалахад хэсгийн тоо хэдээр нэмэгдэх вэ?", "By how much does the number of parts grow with one break?")),
]


@H.kind("modelling", 3, [(0,), (1,), (2,)])
def _(i):
    st, v, f, bad, sol, hint = ONE[i]
    if i == 0:  # play it: pairs in every round, an odd team waits
        n, k = 40, 0
        while n > 1:
            k, n = k + n // 2, n - n // 2
    elif i == 1:  # any order of play in which the last one left has one loss
        lost, k = [0] * 16, 0
        while sum(x < 2 for x in lost) > 1:
            a, b = [j for j in range(16) if lost[j] < 2][:2]
            j = b if lost[0] else a  # player 0 loses the first game and no other
            lost[j], k = lost[j] + 1, k + 1
        assert lost[0] == 1
    else:  # always break the first part that is still too big
        parts, k = [(4, 6)], 0
        while any(a * b > 1 for a, b in parts):
            a, b = p = next(q for q in parts if q[0] * q[1] > 1)
            parts.remove(p)
            parts += [(1, b), (a - 1, b)] if a > 1 else [(1, 1), (1, b - 1)]
            k += 1
    assert k == v
    return P(*st, N(v), ws(*bad), sol, hint, [eq(f, v)])


def domino(a, b):
    spots = {2: "ai", 5: "agdic", 6: "agdibh"}
    at = {"a": (-.55, .55), "d": (.55, .55), "g": (-.55, -.55), "i": (.55, -.55), "c": (0, 0), "b": (-.55, 0), "h": (.55, 0)}
    pts = {"p0": (-1, -1), "p1": (3, -1), "p2": (3, 1), "p3": (-1, 1), "p4": (1, -1), "p5": (1, 1)}
    objs = [polygon("p0", "p1", "p2", "p3"), seg("p4", "p5")]
    for j, n in enumerate((a, b)):
        for s in spots[n]:
            pts[f"d{j}{s}"] = (at[s][0] + 2 * j, at[s][1])
            objs.append(circle(f"d{j}{s}", .15, fill=True))
    return geo_fig(pts, objs, height=90)


@H.kind("figure", 3, [(5, "d"), (6, "d"), (6, "t")])
def _(n, w):
    T = [(a, b) for a in range(n + 1) for b in range(a, n + 1)]
    st = (f"Даалууны яс бүрийн хоёр тал тус бүр $0$-ээс ${n}$ хүртэл цэгтэй. Бүрдэлд цэгийн тоонуудын хос бүр яг нэг ясанд байна, хоёр тал нь ижил яс ч бий. Зурагт нэг ясыг үзүүлэв.", f"Each half of a domino has from $0$ to ${n}$ dots. In a full set every pair of numbers of dots is on exactly one tile, and there are also tiles with two equal halves. The figure shows one tile.")
    if w == "t":
        v = sum(a + b >= 5 for a, b in T)
        per = [sum(a == x and a + b >= 5 for a, b in T) for x in range(n + 1)]
        same, ordered = sum(a == b and a + b >= 5 for a, b in T), sum(a + b >= 5 for a in range(7) for b in range(7))
        return P(f"{st[0]} Хоёр талдаа нийт $5$ ба түүнээс олон цэгтэй хэдэн яс байна вэ?", f"{st[1]} How many tiles of the set have $5$ or more dots in all?",
                 N(v), ws((ordered, "overlap-twice", ("Хоёр тал нь өөр ясыг хоёр удаа тоолжээ.", "Tiles with two different halves were counted twice.")), (len(T), "no-condition"), (len(T) - v, "opposite-count"), (v - same, "one-case", ("Хоёр тал нь ижил ясуудыг орхижээ.", "The tiles with two equal halves were left out."))),
                 (f"Цөөн цэгтэй талаар нь задална. Тэнд {lst(range(n + 1))} цэг байхад харгалзан {lst(per)} яс тохирно. Нийт ${plus(per)} = {v}$.", f"Split by the half with fewer dots. When it has {lst(range(n + 1))} dots there are {lst(per)} tiles that fit. Together ${plus(per)} = {v}$."),
                 ("Цөөн цэгтэй талыг тогтоогоод, нөгөө тал нь хэдэн янз байж болохыг тоолоорой.", "Fix the half with fewer dots and count the possibilities for the other half."), [eq("+".join(map(str, per)), v)], fig=domino(2, 5))
    s, v = n * (n + 1) // 2, sum(a + b for a, b in T)
    assert v == (n + 2) * s
    return P(f"{st[0]} Бүрдлийн бүх ясан дээр нийт хэдэн цэг байна вэ?", f"{st[1]} How many dots are there on all the tiles of the set together?",
             N(v), ws((len(T), "halfway", ("Энэ нь ясны тоо. Цэгийн тоог асуусан.", "That is the number of tiles. The question asks for dots.")), ((n + 1) * s, "one-case", ("Хоёр тал нь ижил ясан дээр тэр тоо хоёр удаа ордог.", "On a tile with two equal halves that number appears twice.")), (2 * (n + 1) * s, "overlap-twice", ("Хоёр тал нь өөр ясыг хоёр удаа тоолжээ.", "Tiles with two different halves were counted twice."))),
             (f"Тоо бүр бусад ${n}$ тоотой, мөн өөртэйгөө хосолно. Өөртэйгөө хосолсон ясан дээр хоёр удаа орох тул тоо бүр ${n} + 2 = {n + 2}$ талд байна. ${n + 2} \\cdot ({plus(range(n + 1))}) = {n + 2} \\cdot {s} = {v}$.", f"Every number is paired with the ${n}$ other numbers and with itself. On the tile with itself it appears twice, so it stands on ${n} + 2 = {n + 2}$ halves. ${n + 2} \\cdot ({plus(range(n + 1))}) = {n + 2} \\cdot {s} = {v}$."),
             ("Нэг тоо, жишээ нь $3$, бүх ясны хэдэн талд байгааг тоолоорой.", "Count on how many halves one number, for example $3$, appears."), [eq("+".join(f"({a}+{b})" for a, b in T), v)], fig=domino(2, 5 if n == 5 else 6))


@H.kind("figure", 3, [(4,), (5,), (8,)])
def _(n):
    v = sum(0 <= r + a < n and 0 <= c + b < n for r in range(n) for c in range(n) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b)
    e, m = 4 * (n - 2), (n - 2) ** 2
    assert v == 4 * 3 + e * 5 + m * 8
    return P("Зурагт квадрат самбар үзүүлэв. Ноён (Н) нэг нүүхдээ байгаа нүдтэйгээ талаараа эсвэл булангаараа шүргэлцсэн аль нэг нүд рүү шилжинэ. Самбар дээр ганц ноён байгаа, тэр дурын нүднээс нүүж болно гэе. Эхлэх, очих нүдээр нь ялгавал ноёны нийт хэдэн өөр нүүдэл байх вэ?", "The figure shows a square board. In one move the king (K) goes to any square that touches his own square along a side or at a corner. The king is alone on the board and may start from any square. How many different moves are there in all, if moves differ by their start and end squares?",
             N(v), ws((8 * n * n, "no-condition", ("Захын нүднээс $8$ чиглэлд нүүж чадахгүй.", "From a square at the edge the king cannot go in all $8$ directions.")), (v // 2, "order-ignored", ("Нүүдэл ба түүний буцах нүүдлийг нэг гэж тоолжээ.", "A move and the move back were counted as one.")), (8 * m, "one-case", ("Зөвхөн дотор талын нүднүүдийг тоолжээ.", "Only the inner squares were counted.")), (16, "one-stage", ("Төрөл бүрийн нэг нүдийг л тоолжээ.", "Only one square of each kind was counted."))),
             (f"Булангийн $4$ нүд бүрээс $3$, захын бусад ${e}$ нүд бүрээс $5$, дотор талын ${m}$ нүд бүрээс $8$ нүүдэл. $4 \\cdot 3 + {e} \\cdot 5 + {m} \\cdot 8 = {v}$.", f"There are $3$ moves from each of the $4$ corners, $5$ from each of the other ${e}$ edge squares and $8$ from each of the ${m}$ inner squares. $4 \\cdot 3 + {e} \\cdot 5 + {m} \\cdot 8 = {v}$."),
             ("Нүднүүдийг булан, зах, дотор гэж гурав ангилаарай.", "Sort the squares into corners, edges and inner squares."), [eq(f"4*3+{e}*5+{m}*8", v)], fig=tuple(grid_fig(["#" * n] * n, {(1, 1): t}, height=150 if n < 8 else 190) for t in ("Н", "K")))


@H.kind("reverse", 3, [("g",), ("p",), ("t",)])
def _(w):
    hint = ("Нэг хосыг хоёр талаас нь тоолбол тоо нь тэнцүү гарна.", "Count the same pairs from both sides. The two counts are equal.")
    if w == "g":
        # such a club exists: boy i dances with girls 4i, 4i + 1, 4i + 2, 4i + 3 (mod 12)
        assert all(sum(g in {(4 * i + j) % 12 for j in range(4)} for i in range(9)) == 3 for g in range(12))
        v, st = 9, ("Дугуйлангийн хүү бүр яг $4$ охинтой, охин бүр яг $3$ хүүтэй хос болж бүжиглэжээ. Дугуйланд $12$ охин байгаа бол хэдэн хүү байна вэ?", "In a dance club every boy has danced with exactly $4$ of the girls and every girl with exactly $3$ of the boys. There are $12$ girls. How many boys are there?")
        why = ("Хүү, охины бүжиглэсэн хосыг хоёр талаас тоолъё. Охидын талаас $12 \\cdot 3 = 36$ хос. Хүү бүр $4$ хост орсон тул хүүгийн тоо $36 \\div 4 = 9$.", "Count the pairs that danced from both sides. From the girls: $12 \\cdot 3 = 36$ pairs. Every boy is in $4$ pairs, so there are $36 \\div 4 = 9$ boys.")
        bad = [(16, "ratio-flipped", ("Харьцааг эсрэгээр авчээ. $16$ хүү байвал $16 \\cdot 4 = 64$ хос гарах ч охидын талаас $36$ гарна.", "The ratio is upside down. With $16$ boys there would be $16 \\cdot 4 = 64$ pairs, but the girls give $36$.")), (36, "halfway", ("Энэ нь бүжиглэсэн хосын тоо.", "That is the number of pairs that danced.")), (12, "assumed-equal", ("Хүү, охины тоо тэнцүү байх албагүй.", "The numbers of boys and girls need not be equal."))]
        ch = "Eq(9*4, 12*3)"
    elif w == "p":
        assert all(sum(p in {(6 * i + j) % 15 for j in range(6)} for i in range(20)) == 8 for p in range(15))
        v, st = 15, ("Олимпиадад $20$ сурагч оролцож, тус бүр яг $6$ бодлого зөв бодов. Бодлого бүрийг яг $8$ сурагч зөв бодсон бол нийт хэдэн бодлого байсан бэ?", "$20$ pupils took part in a competition, and each solved exactly $6$ problems correctly. Every problem was solved correctly by exactly $8$ pupils. How many problems were there?")
        why = ("Зөв бодолтыг хоёр талаас тоолъё. Сурагчдын талаас $20 \\cdot 6 = 120$. Бодлого бүрд $8$ зөв бодолт байгаа тул бодлогын тоо $120 \\div 8 = 15$.", "Count the correct solutions from both sides. From the pupils: $20 \\cdot 6 = 120$. Every problem has $8$ correct solutions, so there were $120 \\div 8 = 15$ problems.")
        bad = [(120, "halfway", ("Энэ нь бүх зөв бодолтын тоо. Нэг бодлогыг олон сурагч бодсон.", "That is the number of all correct solutions. Many pupils solved the same problem.")), (6, "one-case", ("Сурагчид өөр өөр бодлого бодсон байж болно.", "Different pupils may have solved different problems.")), (48, "added-stages", ("$6$ ба $8$ хоёрыг үржүүлэхэд сурагчийн тоо орохгүй.", "Multiplying $6$ by $8$ leaves out the number of pupils."))]
        hint, ch = ("Зөв бодолт бүрийг сурагчдаар, дараа нь бодлогоор тоолоорой.", "Count the correct solutions by pupils, and then by problems."), "Eq(15*8, 20*6)"
    else:
        assert [g for g in range(1, 21) if 3 * g == 4 * (21 - g)] == [12]
        v, st = 12, ("Ангийн хүү бүр яг $4$ охинтой, охин бүр яг $3$ хүүтэй найз. Ангид нийт $21$ сурагч байгаа бол охин хэд вэ? Найзлал харилцан байдаг.", "In a class every boy is friends with exactly $4$ of the girls, and every girl with exactly $3$ of the boys. There are $21$ pupils. How many girls are there? Friendship goes both ways.")
        why = ("Найз хүү, охины хосыг хоёр талаас тоолъё. $b$ хүү, $g$ охин байвал $4b = 3g$, иймд $b : g = 3 : 4$. Нийт $3 + 4 = 7$ хэсэг, нэг хэсэг $21 \\div 7 = 3$. Охин $4 \\cdot 3 = 12$.", "Count the pairs of a boy and a girl who are friends from both sides. With $b$ boys and $g$ girls, $4b = 3g$, so $b : g = 3 : 4$. That is $3 + 4 = 7$ parts, one part is $21 \\div 7 = 3$, and there are $4 \\cdot 3 = 12$ girls.")
        bad = [(9, "ratio-flipped", ("Энэ нь хүүгийн тоо.", "That is the number of boys.")), (14, "ratio-flipped", ("$14$ охин байвал $7$ хүү үлдэнэ. $14 \\cdot 3$ ба $7 \\cdot 4$ тэнцүү биш.", "With $14$ girls there would be $7$ boys. But $14 \\cdot 3$ and $7 \\cdot 4$ are not equal.")), (3, "halfway", ("Энэ нь харьцааны нэг хэсэг.", "That is one part of the ratio."))]
        ch = "Eq(12*3, (21-12)*4)"
    return P(*st, N(v), ws(*bad), why, hint, [ch])


@H.kind("compare", 3, [(3, 19), (6, 146), (10, 670)])
def _(n, e):
    al = [0] * (2 * n)
    for a, b in product(range(n), repeat=2):
        al[a + b] += 1
    t = n ** 4
    v = (t - e) // 2
    assert e == sum(x * x for x in al) and v == sum(p[0] + p[1] > p[2] + p[3] for p in product(range(n), repeat=4))
    d = (f"$1$-ээс ${n}$ хүртэлх цифрээс", f"the digits from $1$ to ${n}$") if n < 10 else ("$0$-ээс $9$ хүртэлх цифрээс", "the digits from $0$ to $9$")
    return P(f"Дөрвөн цифртэй кодыг {d[0]} бүрдүүлнэ, цифр давтагдаж болно{', код $0$-ээр эхэлж болно' if n == 10 else ''}. Эхний хоёр цифрийн нийлбэр нь сүүлийн хоёр цифрийн нийлбэртэй тэнцүү ${e}$ код байдаг. Эхний хоёр цифрийн нийлбэр нь сүүлийн хоёрынхоос их хэдэн код байх вэ?", f"Codes of four digits are made from {d[1]}, and digits may be repeated{', also with $0$ in front' if n == 10 else ''}. In ${e}$ codes the sum of the first two digits is equal to the sum of the last two. In how many codes is the sum of the first two greater than the sum of the last two?",
             N(v), ws((t - e, "half-forgotten", ("Эхний нийлбэр нь бага байх кодыг мөн тоолжээ.", "This also counts the codes in which the first sum is smaller.")), (v + e, "equal-counted", ("Хоёр нийлбэр нь тэнцүү кодыг мөн тоолжээ.", "This also counts the codes with equal sums.")), (t, "no-condition")),
             (f"Нийт ${n}^4 = {big(t)}$ код. Эхний хоёр цифрийг сүүлийн хоёртой нь солиход эхний нийлбэр нь их код бага болж хувирна, тиймээс ийм хоёр төрлийн код тэнцүү тоотой. $({big(t)} - {e}) \\div 2 = {v}$.", f"There are ${n}^4 = {big(t)}$ codes. Swapping the first two digits with the last two turns a code with a greater first sum into one with a smaller first sum, so there are equally many of both kinds. $({big(t)} - {e}) \\div 2 = {v}$."),
             ("Кодын эхний хагасыг сүүлийн хагастай нь солиход юу болох вэ?", "What happens when the first half of a code is swapped with the second half?"), [eq(f"Rational({n}**4-{e},2)", v)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Нэг санаа хангалтгүй бодлого. Жижиг тохиолдлоос эхлээрэй.", "One idea is not enough here. Start with a small case."),
         ("Тооллын зарчмуудыг шинэ нөхцөлд хослуулж хэрэглэх.", "Combine the counting principles in a new setting."),
         ("Асуултыг өөрөөр томьёолж үзнэ: ямар ямар шийдвэрийг дараалан гаргах вэ?", "Say the question in another way: what decisions are made one after another?"))


@X.kind("figure", 4, [(3, 18), (4, 84), (5, 260)])
def _(c, v):
    ok = [t for t in product(range(c), repeat=4) if t[0] != t[1] and t[0] != t[2] and t[1] != t[3] and t[2] != t[3]]
    same, diff = sum(t[1] == t[2] for t in ok), sum(t[1] != t[2] for t in ok)
    assert len(ok) == v and same == c * (c - 1) ** 2 and diff == c * (c - 1) * (c - 2) ** 2
    return P(f"Зургийн дөрвөн нүд бүрийг ${c}$ өнгийн нэгээр будна. Нийтлэг талтай хоёр нүд өөр өнгөтэй байх ёстой, бүх өнгийг хэрэглэх албагүй. Самбарыг эргүүлэхгүй. Хэдэн янзаар будаж болох вэ?", f"Each of the four squares in the figure is painted in one of ${c}$ colours. Squares with a common side must have different colours, and not every colour has to be used. The board is not turned. In how many ways can it be painted?",
             N(v), ws((c * (c - 1) ** 3, "one-condition", ("Нүднүүд тойрог үүсгэдэг: сүүлд будсан нүд хамгийн эхнийхтэй ч хөрш.", "The squares form a ring: the last one painted is a neighbour of the first too.")), (diff, "one-case", ("$2$ ба $3$ дугаартай нүд ижил өнгөтэй байх тохиолдлыг орхижээ.", "The case in which squares $2$ and $3$ have the same colour was left out.")), (same, "one-case", ("$2$ ба $3$ дугаартай нүд өөр өнгөтэй байх тохиолдлыг орхижээ.", "The case in which squares $2$ and $3$ have different colours was left out.")), (c ** 4, "no-condition")),
             (f"$2$ ба $3$ дугаартай нүд ижил өнгөтэй бол: ${c} \\cdot {c - 1} \\cdot {c - 1} = {same}$. Өөр өнгөтэй бол: ${c} \\cdot {c - 1} \\cdot {c - 2} \\cdot {c - 2} = {diff}$. Нийт ${same} + {diff} = {v}$.", f"If squares $2$ and $3$ have the same colour: ${c} \\cdot {c - 1} \\cdot {c - 1} = {same}$. If their colours differ: ${c} \\cdot {c - 1} \\cdot {c - 2} \\cdot {c - 2} = {diff}$. Together ${same} + {diff} = {v}$."),
             ("$2$ ба $3$ дугаартай нүд ижил өнгөтэй, өөр өнгөтэй гэсэн хоёр тохиолдлыг тусад нь үзээрэй.", "Treat squares $2$ and $3$ having the same colour and having different colours as two cases."), [eq(f"{c}*({c}-1)**2+{c}*({c}-1)*({c}-2)**2", v)], fig=grid_fig(["##", "##"], {(0, 0): 1, (0, 1): 2, (1, 0): 3, (1, 1): 4}, height=130))


@X.kind("multi-step", 5, [(4, 36), (5, 150), (6, 540)])
def _(n, v):
    assert v == sum(len(set(t)) == 3 for t in product(range(3), repeat=n)) == 3 ** n - 3 * 2 ** n + 3
    return P(f"${n}$ өөр зургийг $3$ өөр цомогт хийнэ. Бүх зургийг хийх ба цомог бүрд дор хаяж нэг зураг орох ёстой. Цомог дахь зургийн дараалал хамаагүй. Үүнийг хэдэн янзаар хийж болох вэ?", f"${n}$ different photos are put into $3$ different albums. All the photos are used, and every album must get at least one. The order inside an album does not matter. In how many ways can this be done?",
             N(v), ws((3 ** n, "no-condition"), (3 ** n - 3 * 2 ** n, "overlap-lost", ("Бүх зураг нэг цомогт орох аргыг хоёр удаа хасжээ. Нэг удаа буцааж нэмнэ.", "The ways with all photos in one album were taken away twice. Add them back once.")), (3 ** n - 3, "one-case", ("Яг нэг цомог хоосон үлдэх тохиолдлыг хасаагүй байна.", "The cases with exactly one empty album were not taken away.")), (3 ** n - v, "opposite-count")),
             (f"Нийт $3^{n} = {3 ** n}$. Тодорхой нэг цомог хоосон үлдэх арга $2^{n} = {2 ** n}$, ийм $3$ цомог бий. Хоёр цомог хоосон үлдэх $3$ арга ингэхэд хоёр удаа хасагдах тул нэг удаа буцааж нэмнэ: ${3 ** n} - 3 \\cdot {2 ** n} + 3 = {v}$.", f"There are $3^{n} = {3 ** n}$ ways in all. A given album stays empty in $2^{n} = {2 ** n}$ ways, and there are $3$ albums. The $3$ ways with two empty albums are then taken away twice, so add them back once: ${3 ** n} - 3 \\cdot {2 ** n} + 3 = {v}$."),
             ("«Нэгдүгээр цомог хоосон», «хоёрдугаар цомог хоосон», «гуравдугаар цомог хоосон» гэсэн бүлгүүд хоорондоо давхцана.", "The groups “album one is empty”, “album two is empty” and “album three is empty” overlap."), [eq(f"3**{n}-3*2**{n}+3", v)])


@X.kind("multi-step", 5, [("i", 511), ("e", 170), ("d", 1022)])
def _(w, v):
    sub = [s for k in range(1, 11) for s in combinations(range(10), k)]
    assert v == sum(s != (0,) if w == "d" else s[0] > 0 and (w == "i" or s[-1] % 2 == 0) for s in sub)
    if w == "d":
        st = ("$741$, $92$, $30$ зэрэг тооны цифр бүр зүүн талынхаа цифрээс бага. Нэг оронтой тоог мөн ийм гэж үзнэ. Ийм хэдэн натурал тоо байдаг вэ?", "In numbers such as $741$, $92$ and $30$ every digit is smaller than the digit to its left. One-digit numbers count too. How many natural numbers are like this?")
        why = ("$0$-ээс $9$ хүртэлх $10$ цифр тус бүр тоонд орох эсвэл орохгүй, орсон цифрүүд ганц л дарааллаар бичигдэнэ. $2^{10} = 1024$. Нэг ч цифр ороогүй ба зөвхөн $0$ орсон хоёр тохиолдлыг хасна: $1024 - 2 = 1022$.", "Each of the $10$ digits from $0$ to $9$ is in the number or not, and the digits that are in can stand in only one order. $2^{10} = 1024$. Take away the case with no digits and the case with only $0$: $1024 - 2 = 1022$.")
        bad = [(1024, "extra-case", ("Нэг ч цифргүй, мөн зөвхөн $0$ гэсэн хоёр тохиолдол натурал тоо өгөхгүй.", "No digits at all and the digit $0$ alone do not give a natural number.")), (1023, "extra-case", ("$0$ натурал тоо биш.", "$0$ is not a natural number.")), (511, "zero-never", ("$0$ цифрийг огт хэрэглээгүй байна. $0$ төгсгөлд байж болно.", "The digit $0$ was never used. It may stand at the end."))]
        ch = "2**10-2"
    elif w == "i":
        st = ("$358$, $1469$, $27$ зэрэг тооны цифр бүр зүүн талынхаа цифрээс их. Нэг оронтой тоог мөн ийм гэж үзнэ. Ийм хэдэн натурал тоо байдаг вэ?", "In numbers such as $358$, $1469$ and $27$ every digit is greater than the digit to its left. One-digit numbers count too. How many natural numbers are like this?")
        why = ("$0$ орж чадахгүй. $1$-ээс $9$ хүртэлх $9$ цифр тус бүр тоонд орох эсвэл орохгүй, орсон цифрүүд ганц л дарааллаар бичигдэнэ. $2^9 = 512$. Нэг ч цифр ороогүй тохиолдлыг хасна: $512 - 1 = 511$.", "The digit $0$ cannot be used. Each of the $9$ digits from $1$ to $9$ is in the number or not, and the digits that are in can stand in only one order. $2^9 = 512$. Take away the case with no digits: $512 - 1 = 511$.")
        bad = [(512, "extra-case", ("Нэг ч цифр ороогүй тохиолдол тоо өгөхгүй.", "The case with no digits does not give a number.")), (1023, "zero-first", ("$0$ цифрийг мөн хэрэглэжээ. Энд $0$ зөвхөн эхэнд байх боломжтой, харин тоо $0$-ээр эхлэхгүй.", "The digit $0$ was used too. Here it could only stand first, and a number does not begin with $0$.")), (81, "times-not-power", ("Цифр бүр орох эсвэл орохгүй гэсэн $2$ боломжтой, ийм $9$ шийдвэр гаргана.", "Each digit is in or out, $2$ possibilities, and there are $9$ such decisions."))]
        ch = "2**9-1"
    else:
        st = ("$358$, $146$ зэрэг тэгш тооны цифр бүр зүүн талынхаа цифрээс их. Нэг оронтой тоог мөн ийм гэж үзнэ. Ийм хэдэн тэгш натурал тоо байдаг вэ?", "In even numbers such as $358$ and $146$ every digit is greater than the digit to its left. One-digit numbers count too. How many even natural numbers are like this?")
        why = ("Сүүлийн цифрээр задална: $2$, $4$, $6$, $8$. $0$-ээс их, сүүлийн цифрээс бага цифр бүр орох эсвэл орохгүй: харгалзан $2^1$, $2^3$, $2^5$, $2^7$ тоо. Нийт $2 + 8 + 32 + 128 = 170$.", "Split by the last digit: $2$, $4$, $6$, $8$. Every digit greater than $0$ and smaller than the last one is in or out: $2^1$, $2^3$, $2^5$, $2^7$ numbers. Together $2 + 8 + 32 + 128 = 170$.")
        bad = [(511, "no-condition", ("Сондгой тоонуудыг мөн тоолжээ.", "This also counts the odd numbers.")), (340, "zero-first", ("$0$ цифрийг мөн хэрэглэжээ. Энд $0$ зөвхөн эхэнд байх боломжтой, харин тоо $0$-ээр эхлэхгүй.", "The digit $0$ was used too. Here it could only stand first, and a number does not begin with $0$.")), (128, "one-case", ("Зөвхөн $8$-аар төгссөн тоонуудыг тоолжээ.", "Only the numbers ending in $8$ were counted."))]
        ch = "2+2**3+2**5+2**7"
    return P(*st, N(v), ws(*bad), why, ("Ямар цифрүүд орохыг мэдвэл тэдгээрээр ийм хэдэн тоо бичиж болох вэ?", "Once you know what digits are used, how many such numbers can you write with them?"), [eq(ch, v)])


@X.kind("figure", 4, [(4, 5, 1, 1), (4, 6, 2, 1), (5, 6, 1, 3)])
def _(R_, C_, r, c):
    v = sum(r1 <= r <= r2 and c1 <= c <= c2 for r1 in range(R_) for r2 in range(r1, R_) for c1 in range(C_) for c2 in range(c1, C_))
    a, b, l, m = c + 1, C_ - c, r + 1, R_ - r
    assert v == a * b * l * m
    al = R_ * (R_ + 1) // 2 * (C_ * (C_ + 1) // 2)
    rows = ["".join("x" if (i, j) == (r, c) else "#" for j in range(C_)) for i in range(R_)]
    return P("Талууд нь зургийн торны шугам дээр байрлах тэгш өнцөгтүүдийн хэд нь будсан нүдийг агуулах вэ? Квадратыг мөн тэгш өнцөгт гэж тоолно, будсан нүд өөрөө ч орно.", "How many rectangles with sides on the lines of the grid in the figure contain the shaded square? Squares count as rectangles, and so does the shaded square itself.",
             N(v), ws((a + b + l + m, "added-stages", ("Дөрвөн талын боломжийг нэмжээ. Тэдгээрийг үржүүлнэ.", "The possibilities of the four sides were added. They are multiplied.")), (al, "no-condition", ("Будсан нүдийг агуулаагүй тэгш өнцөгтийг мөн тоолжээ.", "This also counts rectangles without the shaded square.")), (a * b, "one-stage", ("Зөвхөн зүүн, баруун талыг тоолжээ. Дээд, доод тал нь ч өөр өөр байж болно.", "Only the left and right sides were counted. The top and the bottom can vary too.")), (al - v, "opposite-count")),
             (f"Тэгш өнцөгтийг дөрвөн тал нь тодорхойлно. Зүүн, баруун, дээд, доод тал нь харгалзан ${a}$, ${b}$, ${l}$, ${m}$ шугамын аль нэг дээр байна: ${a} \\cdot {b} \\cdot {l} \\cdot {m} = {v}$.", f"A rectangle is fixed by its four sides. The left, right, top and bottom sides can lie on ${a}$, ${b}$, ${l}$ and ${m}$ lines: ${a} \\cdot {b} \\cdot {l} \\cdot {m} = {v}$."),
             ("Зүүн тал нь ямар шугамууд дээр байж болох вэ? Бусад гурван талыг ч мөн адил үзээрэй.", "On what lines can the left side lie? Treat the other three sides in the same way."), [eq(f"{a}*{b}*{l}*{m}", v)], fig=grid_fig(rows, height=170))


PARTS = [A, B, C, D, E, F_, G, H, X]
