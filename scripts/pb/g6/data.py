# -*- coding: utf-8 -*-
"""Grade 6 · Data and statistics.

Skill: tell which questions need data, read tables, dot plots and histograms,
and sum up a list of numbers by its mean, median, mode and range.
What goes wrong: a dot plot's height is read as the value, a table is averaged
without its frequencies, a zero is left out of the count, the median is taken
from an unsorted list, the range is given as an interval, a value on the edge
of a histogram bar is put in the wrong interval.
Can do it: works backwards from a mean, median or range to a missing value,
sees what an outlier changes, and says which measure fits the story.
"""
from itertools import combinations_with_replacement

from bank_kit import WHY, P, Part, W, big, plane, rat, table
from sympy import Rational as Q

UNIT, PREFIX = "data-and-statistics", "g6-ds"
TITLE = ("Өгөгдөл ба статистик", "Data and Statistics")
BLURB = ("Статистик асуулт, давтамжийн хүснэгт, цэгэн диаграмм, гистограмм, дундаж, медиан, моод, далайц, онцгой утга.",
         "Statistical questions, frequency tables, dot plots, histograms, mean, median, mode, range and outliers.")
MASTERY = {
    "skill": ("Хүснэгт, диаграммаас өгөгдлийг уншиж, дундаж, медиан, моод, далайцаар нь тодорхойлно.",
              "Read data from tables and charts and describe it by its mean, median, mode and range."),
    "mistakes": [
        ("Цэгийн тоог утгатай нь андуурах.", "Mixing up the number of dots with the value."),
        ("Хүснэгтээс дундаж олохдоо давтамжийг орхих.", "Leaving out the frequencies when finding a mean from a table."),
        ("Дундаж олохдоо тэг утгыг тоололгүй орхих.", "Not counting a value of zero when finding a mean."),
        ("Эрэмбэлээгүй өгөгдлийн голын тоог медиан гэж авах.", "Taking the middle of an unsorted list as the median."),
        ("Далайцыг нэг тоогоор биш, хоёр тоогоор бичих.", "Giving the range as two numbers instead of one."),
        ("Интервалын зааг дээрх утгыг буруу баганад оруулах.", "Putting a value on the edge into the wrong bar of a histogram."),
    ],
    "canDo": ("Дундаж, медиан, далайцаас дутуу утгыг олж, онцгой утга юуг өөрчлөхийг тайлбарлаж, нөхцөлд тохирох хэмжүүрийг хэрэглэнэ.",
              "Find a missing value from a mean, median or range, explain what an outlier changes and use the measure that fits the story."),
}
WHY.update({
    "height-for-value": ("Энэ нь хэдэн удаа гарсныг заана, утга нь биш.", "That tells how often it occurs, not the value."),
    "value-for-height": ("Энэ нь утга, хэдэн удаа гарсан тоо нь биш.", "That is the value, not how often it occurs."),
    "no-counts": ("Утга бүр хэдэн удаа гарсныг тооцоогүй байна.", "How many times each value occurs was left out."),
    "not-divided": ("Нийлбэрийг утгын тоонд хуваагаагүй байна.", "The total was not divided by the number of values."),
    "divided-wrong": ("Утгуудыг дахин тоолоорой. Буруу тоонд хуваажээ.", "Count the values again. The divisor is wrong."),
    "zero-skipped": ("Тэг ч бас нэг утга. Түүнийг тоолно.", "Zero is a value too. It has to be counted."),
    "unsorted": ("Эхлээд өсөх дарааллаар бичих хэрэгтэй.", "The numbers have to be put in order first."),
    "one-middle": ("Голд хоёр утга байна. Хоёуланг нь ашиглана.", "There are two values in the middle. Use both."),
    "mean-for-median": ("Энэ нь дундаж.", "That is the mean."),
    "median-for-mean": ("Энэ нь медиан.", "That is the median."),
    "mode-instead": ("Энэ нь моод, хамгийн олон удаа гарсан утга.", "That is the mode, the most frequent value."),
    "range-instead": ("Энэ нь далайц.", "That is the range."),
    "biggest": ("Энэ нь хамгийн их утга.", "That is the greatest value."),
    "smallest": ("Энэ нь хамгийн бага утга.", "That is the least value."),
    "added-not-subtracted": ("Нэмэх биш, хасна.", "Subtract, do not add."),
    "part-missed": ("Нэг хэсгийг орхижээ.", "One part was left out."),
    "edge-value": ("Зааг дээрх утга дараагийн интервалд орно.", "A value on the edge belongs to the next interval."),
    "wrong-bar": ("Өөр интервалын баганыг уншжээ.", "The bar of a different interval was read."),
    "one-step-short": ("Бодолт дуусаагүй байна. Асуултыг дахин уншаарай.", "The solution stops too early. Read the question again."),
    "means-averaged": ("Бүлгүүд өөр хэмжээтэй тул дунджуудыг шууд дундажлахгүй.", "The groups have different sizes, so their means cannot simply be averaged."),
    "wrong-choice": ("Нөхцөлийг дахин уншаарай.", "Read the condition again."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-reason": ("Энэ шалтгаан буруу.", "This reason is not right."),
})


# --- helpers ----------------------------------------------------------------
def n_(v):
    v = Q(str(v))
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    return big(v) if v.q == 1 else f"{float(v):g}" if q == 1 else rat(v)


def m(v):
    return f"${n_(v)}$"


def ws(*items):
    """Wrong options that are numbers: (value, tag[, why]). Negative ones are dropped."""
    return [(m(i[0]), *i[1:]) for i in items if Q(str(i[0])) >= 0]


def eq(a, v):
    v = Q(str(v))
    return f"Eq({a}, Rational({v.p},{v.q}))"


def lst(xs):
    return ", ".join(m(x) for x in xs)


def plus(xs):
    return " + ".join(n_(x) for x in xs)


def add(xs):
    return "(" + "+".join(f"({Q(str(x))})" for x in xs) + ")"


def mean(xs):
    return Q(sum(xs), len(xs))


def med(xs):
    s, k = sorted(xs), len(xs)
    return Q(s[k // 2]) if k % 2 else Q(s[k // 2 - 1] + s[k // 2], 2)


def spread(c):
    return [v for v, k in sorted(c.items()) for _ in range(k)]


def pick(i, *sts):
    return sts[i]


def both(a, b):
    return (f"${n_(a)}$ ба ${n_(b)}$", f"${n_(a)}$ and ${n_(b)}$")


def nth(k):
    """A position read aloud: 11 дэх, 13 дахь."""
    return f"${k}$ " + ("дэх" if k % 10 in (1, 4, 9) else "дахь")


PU = ("Сурагчийн тоо", "Pupils")


def dots(c, x, xl, yl=PU):
    """A dot plot: c = {value: how many}."""
    pts = [(v, i) for v, k in c.items() for i in range(1, k + 1)]
    return tuple(plane(x=x, y=(0, max(c.values()) + 1), points=pts, data=True, xStep=1, yStep=1, xLabel=xl[k], yLabel=yl[k]) for k in (0, 1))


def hist(lo, w, counts, xl, yl=PU, step=1, skip=None):
    """A histogram: touching bars over equal intervals. skip: a bar left out of the drawing."""
    top = (max(counts) // step + 1) * step
    bars = [[(lo + i * w, 0), (lo + i * w, c), (lo + i * w + w, c), (lo + i * w + w, 0), (lo + i * w, 0)] for i, c in enumerate(counts) if i != skip]
    return tuple(plane(x=(lo, lo + w * len(counts)), y=(0, top), regions=[b[:-1] for b in bars if b[1][1]], paths=bars, data=True, xStep=w, yStep=step, xLabel=xl[k], yLabel=yl[k]) for k in (0, 1))


def bars(labels, vals, unit, step=1):
    return tuple({"mode": "barChart", "barChart": {"categories": [{"label": l[k], "value": v} for l, v in zip(labels, vals)], "step": step, "unit": unit[k]}} for k in (0, 1))


def freq(head, xs, fs):
    """A frequency table on its side; head = [(mn, en), (mn, en)]; an entry may be text."""
    c = lambda v: v if isinstance(v, str) else f"${v}$"
    return [table([head[0][k]] + [c(x) for x in xs], [[head[1][k]] + [c(f) for f in fs]]) for k in (0, 1)]


EDGE = ("Зааг дээрх тоо баруун талын интервалд орно.", "A number on an edge belongs to the interval on its right.")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Статистик асуулт ба өгөгдөл", "Statistical questions and data"),
         ("Статистик асуултад нэг хариулт биш, хоорондоо ялгаатай олон хариулт цугларна.", "A statistical question brings in many answers that differ, not just one."),
         ("Статистик асуултыг таних, цуглуулсан өгөгдлийг шалгах.", "Recognise a statistical question and check the data that was collected."),
         ("«Хариултууд хоорондоо ялгаатай байж болох уу?» гэж асуугаарай.", "Ask: can the answers differ from each other?"))


@A.kind("recall", 1, [(0,), (1,), (2,)])
def _(i):
    qs, k = pick(i,
        ((("Манай ангийнхан өдөрт хэдэн цаг унтдаг вэ?", "How many hours a day do my classmates sleep?"), ("Долоо хоногт хэдэн өдөр байдаг вэ?", "How many days are in a week?"), ("Багш өнөөдөр хэдэн цагт ирсэн бэ?", "At what time did the teacher arrive today?"), ("Сурагчид сургуульдаа ямар унаагаар ирдэг вэ?", "How do pupils travel to school?")), (1, 4)),
        ((("Монгол улс хэдэн аймагтай вэ?", "How many provinces does Mongolia have?"), ("Энэ номын сангийн номууд хэдэн хуудастай вэ?", "How many pages do the books in this library have?"), ("Зургаадугаар ангийнхан хэр өндөр вэ?", "How tall are sixth graders?"), ("Анугийн гутал хэдэн размер вэ?", "What size are Anu's shoes?")), (2, 3)),
        ((("Туул гол хэдэн километр урт вэ?", "How many kilometres long is the Tuul river?"), ("Манай гудамжны айлууд хэдэн нохойтой вэ?", "How many dogs do the families in our street have?"), ("Энэ хайрцагт хэдэн харандаа байна вэ?", "How many pencils are in this box?"), ("Сурагчид нэг хичээлд хэдэн асуулт асуудаг вэ?", "How many questions do pupils ask in a lesson?")), (2, 4)))
    s = lambda l: " ".join(f"${j + 1})$ {q[l]}" for j, q in enumerate(qs))
    o = lambda a, b: f"${a}$, ${b}$"
    no = [j for j in (1, 2, 3, 4) if j not in k]
    one = lambda j: (f"${j}$ дугаартай асуултад ганц хариулт бий.", f"Question ${j}$ has only one answer.")
    return P("Дөрвөн асуултын хоёр нь статистик асуулт. Тэдгээрийн дугаарыг бичээрэй. " + s(0), "Two of these four questions are statistical. Write their numbers. " + s(1), o(*k),
             [(o(*sorted((k[0], no[0]))), "wrong-choice", one(no[0])), (o(*sorted((k[1], no[1]))), "wrong-choice", one(no[1])), (o(*no), "wrong-choice", ("Эдгээр асуултад тус бүр ганц хариулт бий.", "Each of those has only one answer."))],
             (f"${k[0]}$ ба ${k[1]}$ дугаартай асуултад хүн бүр, зүйл бүр өөр хариулт өгч болно. Нөгөө хоёр нь ганц хариулттай.", f"The answers to questions ${k[0]}$ and ${k[1]}$ differ from one to the next. The other two have a single answer."), ("Нэг хариултаар шийдэгдэх асуултыг хасаарай.", "Leave out the questions that one answer settles."), None)


@A.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    h, rows, k = pick(i,
        ([("Тоглогч", "Player"), ("Өмсгөлийн дугаар", "Shirt number"), ("Нас", "Age"), ("Гоол", "Goals")], [("Бат", "Bat", 7, 12, 3), ("Тулга", "Tulga", 10, 13, 5), ("Анар", "Anar", 23, 11, 1)], 0),
        ([("Сурагч", "Pupil"), ("Замын хугацаа, мин", "Travel time, min"), ("Автобусны дугаар", "Bus number"), ("Нас", "Age")], [("Номин", "Nomin", 15, 4, 12), ("Сувд", "Suvd", 20, 27, 11), ("Хүслэн", "Khuslen", 10, 43, 12)], 1),
        ([("Хүүхэд", "Child"), ("Өндөр, см", "Height, cm"), ("Ном", "Books"), ("Өрөөний дугаар", "Room number")], [("Төгөлдөр", "Tuguldur", 148, 4, 12), ("Энэрэл", "Enerel", 152, 6, 31), ("Мөнх", "Munkh", 144, 2, 25)], 2))
    t = lambda l: table([x[l] for x in h], [[r[l], *[f"${v}$" for v in r[2:]]] for r in rows])
    low = lambda j: (h[j + 1][0].split(",")[0].lower(), h[j + 1][1].split(",")[0].lower())
    good = ("Энэ нь хэмжээ, тоо ширхэг. Дундаж нь утгатай.", "That is an amount, so its mean makes sense.")
    return P("Хүснэгтийн аль баганын тоонуудын дундаж утгагүй вэ? Баганын нэрийг бичээрэй." + t(0), "For which column of numbers does the mean make no sense? Write the name of the column." + t(1), low(k),
             [(low(j), "wrong-choice", good) for j in range(3) if j != k] + [(("бүгд утгатай", "all of them make sense"), "wrong-choice", ("Дугаар нь нэр шиг ялгах тэмдэг.", "A number can be just a name."))],
             (f"«{h[k+1][0]}» нь хэмжээ биш, ялгах тэмдэг. Дундаж нь юуг ч хэлэхгүй.", f"“{h[k+1][1]}” is a label, not an amount. Its mean tells nothing."), ("Аль тоо нь зүгээр л нэр шиг хэрэглэгдэж байна вэ?", "Which number is used just like a name?"), None)


@A.kind("figure", 1, [((9, 5, 7, 4), 0, 3, 0), ((6, 10, 3, 8), 1, 2, 1), ((4, 7, 12, 5), 2, 0, 2)])
def _(v, a, b, i):
    L = pick(i, [("Өвөл", "Winter"), ("Хавар", "Spring"), ("Зун", "Summer"), ("Намар", "Autumn")], [("Сагс", "Basketball"), ("Бөх", "Wrestling"), ("Шатар", "Chess"), ("Бүжиг", "Dance")], [("Алим", "Apple"), ("Банан", "Banana"), ("Тарвас", "Watermelon"), ("Усан үзэм", "Grapes")])
    d = v[a] - v[b]
    what = pick(i, ("дуртай улирлыг", "favourite season"), ("дуртай хичээллэх зүйлийг", "favourite activity"), ("дуртай жимсийг", "favourite fruit"))
    return P(f"Диаграммд сурагчдын {what[0]} үзүүлэв. {L[a][0]} гэж хариулсан сурагч {L[b][0].lower()} гэж хариулснаас хэдээр олон бэ?", f"The chart shows the {what[1]} of some pupils. How many more pupils answered “{L[a][1].lower()}” than “{L[b][1].lower()}”?", m(d),
             ws((v[a], "one-step-short", ("Энэ нь зөвхөн нэг баганын өндөр.", "That is the height of one bar only.")), (v[a] + v[b], "added-not-subtracted"), (sum(v), "wrong-choice", ("Энэ нь бүх сурагчийн тоо.", "That is the number of all the pupils.")), (d + 1, "arith")),
             (f"${v[a]} - {v[b]} = {d}$.",) * 2, ("Хоёр баганын өндрийг уншаарай.", "Read the heights of the two bars."), [eq(f"{v[a]} - {v[b]}", d)], fig=bars(L, v, ("сурагч", "pupils"), 2))


@A.kind("reverse", 1, [(28, (9, 6, 8), 0), (32, (11, 4, 7), 1), (25, (3, 10, 5), 2)])
def _(n, f, i):
    v = n - sum(f)
    lab = pick(i, (("Улаан", "Red"), ("Ногоон", "Green"), ("Шар", "Yellow"), ("Цэнхэр", "Blue")), (("Нохой", "Dog"), ("Загас", "Fish"), ("Шувуу", "Bird"), ("Муур", "Cat")), (("Морь", "Horse"), ("Явган", "On foot"), ("Машин", "Car"), ("Автобус", "Bus")))
    hd = pick(i, [("Өнгө", "Colour"), ("Давтамж", "Frequency")], [("Амьтан", "Pet"), ("Давтамж", "Frequency")], [("Унаа", "Transport"), ("Давтамж", "Frequency")])
    t = [table([hd[0][k], hd[1][k]], [[l[k], f"${x}$"] for l, x in zip(lab, [*f, "x"])]) for k in (0, 1)]
    q = pick(i, ("хамгийн дуртай өнгийг", "their favourite colour"), ("хамгийн дуртай тэжээвэр амьтныг", "their favourite pet"), ("сургуульд юугаар ирдгийг", "how they come to school"))
    return P(f"${n}$ сурагчаас {q[0]} асуув. Хүн бүр нэг хариулт өгсөн бол $x$ хэд вэ?" + t[0], f"${n}$ pupils were asked about {q[1]}. Everyone gave one answer. What is $x$?" + t[1], m(v),
             ws((sum(f), "one-step-short", ("Энэ нь бусад гурван давтамжийн нийлбэр.", "That is the sum of the other three frequencies.")), (n + sum(f), "added-not-subtracted"), (Q(n, 4), "wrong-choice", ("Давтамжууд тэнцүү байх албагүй.", "The frequencies need not be equal.")), (n - f[0] - f[1], "part-missed"), (v + 1, "arith")),
             (f"${plus(f)} = {sum(f)}$, ${n} - {sum(f)} = {v}$.",) * 2, ("Бүх давтамжийн нийлбэр хэд байх ёстой вэ?", "What should all the frequencies add up to?"), [eq(f"{add(f)} + {v}", n)])


@A.kind("find-the-mistake", 2, [((9, 8, 85, 7, 10, 9), 85, 24, 0), ((31, 28, 30, 42, 31, 30), 42, 31, 1), ((6, 4, 7, 5, 13, 3), 13, 7, 2)])
def _(xs, bad, top, i):
    st = pick(i, ("Сурагчдаас өдөрт хэдэн цаг унтдагийг асуув", "Pupils were asked how many hours a day they sleep"), ("Сурагчдаас төрсөн сар нь хэдэн өдөртэйг асуув", "Pupils were asked how many days there are in the month of their birthday"), ("Сурагчдаас долоо хоногт хэдэн өдөр дасгал хийдгийг асуув", "Pupils were asked on how many days of a week they exercise"))
    why = pick(i, ("Өдөрт $24$ цаг байдаг.", "A day has $24$ hours."), ("Нэг сар хамгийн ихдээ $31$ өдөртэй.", "A month has at most $31$ days."), ("Долоо хоног $7$ өдөртэй.", "A week has $7$ days."))
    ok = sorted(set(xs) - {bad})
    fine = ("Ийм хариулт байж болно.", "That answer is possible.")
    return P(f"{st[0]}: {lst(xs)}. Нэг хариулт гарцаагүй буруу бичигджээ. Тэр аль тоо вэ?", f"{st[1]}: {lst(xs)}. One answer must have been written down wrongly. Which number is it?", m(bad),
             ws((ok[0], "wrong-choice", fine), (ok[-1], "wrong-choice", fine), (ok[1], "wrong-choice", fine)),
             (f"{why[0]} Иймд ${bad}$ байж болохгүй.", f"{why[1]} So ${bad}$ is impossible."), ("Аль хариулт бодит амьдралд боломжгүй вэ?", "Which answer cannot happen in real life?"), [f"{bad} > {top}", f"Max({', '.join(str(x) for x in ok)}) <= {top}"])


@A.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    st = pick(i, ("Батаа улаан өнгийг $1$, хөхийг $2$, шарыг $3$ гэж дугаарлаад, ангийнхаа дуртай өнгийг бичив. Дараа нь «Дундаж нь $1.8$» гэв. Энэ дундаж яагаад утгагүй вэ?", "Bataa wrote red as $1$, blue as $2$ and yellow as $3$ and listed the favourite colours of his class. Then he said, “The mean is $1.8$.” Why does this mean make no sense?"),
              ("Саруул нохойг $1$, муурыг $2$, загасыг $3$ гэж дугаарлаад, айлуудын тэжээвэр амьтныг бичив. Дараа нь «Дундаж амьтан $1.5$» гэв. Энэ дундаж яагаад утгагүй вэ?", "Saruul wrote dog as $1$, cat as $2$ and fish as $3$ and listed the pets of some families. Then she said, “The mean pet is $1.5$.” Why does this mean make no sense?"),
              ("Тэмүүжин өвлийг $1$, хаврыг $2$, зуныг $3$, намрыг $4$ гэж дугаарлаад, ангийнхаа төрсөн улирлыг бичив. Дараа нь «Дундаж улирал $2.6$» гэв. Энэ дундаж яагаад утгагүй вэ?", "Temuujin wrote winter as $1$, spring as $2$, summer as $3$ and autumn as $4$ and listed the seasons in which his classmates were born. Then he said, “The mean season is $2.6$.” Why does this mean make no sense?"))
    w = pick(i, ("өнгө", "colours"), ("амьтан", "animals"), ("улирал", "seasons"))
    return P(*st, (f"{w[0]} бол нэр, хэмжээ биш", f"{w[1]} are names, not amounts"), [(("дундаж бүхэл тоо байх ёстой", "a mean must be a whole number"), "wrong-reason", ("Дундаж бутархай байж болно.", "A mean can be a decimal.")), (("цөөн хүнээс асуусан", "too few people were asked"), "wrong-reason", ("Олон хүнээс асуусан ч утгагүй хэвээр.", "It would make no sense with many people either.")), (("нийлбэрийг буруу хуваасан", "the total was divided wrongly"), "wrong-reason", ("Тооцоо зөв байсан ч утгагүй хэвээр.", "It would make no sense even if the sum was right."))],
             ("Дугаарыг өөрөөр өгвөл дундаж ч өөрчлөгдөнө. Ийм өгөгдөлд хамгийн олон удаа гарсныг буюу моодыг хэлнэ.", "With other code numbers the mean would change. For such data, give the most frequent one, the mode."), ("Дугааруудыг өөрөөр өгвөл дундаж яах вэ?", "What happens to the mean if the code numbers are changed?"), None)


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Давтамжийн хүснэгт ба цэгэн диаграмм", "Frequency tables and dot plots"),
         ("Цэгэн диаграммд цэг бүр нэг утгыг заана. Цэгийн доорх тоо нь утга, цэгийн тоо нь давтамж.", "In a dot plot every dot is one answer. The number below is the value and the number of dots is the frequency."),
         ("Давтамжийн хүснэгт, цэгэн диаграммыг уншиж, хэрэглэх.", "Read and use frequency tables and dot plots."),
         ("Эхлээд тэнхлэгүүдийн нэрийг уншина. Дараа нь цэгүүдийг тоолно.", "Read the names of the axes first. Then count the dots."))


@B.kind("direct", 1, [((3, 5, 4, 3, 2, 5, 3, 4, 3, 2, 5, 3), 3, 0), ((8, 7, 9, 8, 10, 8, 7, 9, 10, 8, 9, 7), 9, 1), ((1, 0, 2, 1, 1, 3, 0, 2, 1, 0, 1, 0), 0, 2)])
def _(xs, k, i):
    v = xs.count(k)
    vs = sorted(set(xs))
    fs = [xs.count(u) if u != k else "x" for u in vs]
    st = pick(i, ("Сурагчид энэ сард хэдэн ном уншсанаа хэлэв", "Pupils said how many books they read this month", ("Ном", "Books")), ("Сурагчдын сорилын оноо", "These are test scores", ("Оноо", "Score")), ("Сурагчид хэдэн ахтайгаа хэлэв", "Pupils said how many older brothers they have", ("Ах", "Brothers")))
    t = freq([st[2], PU], vs, [f if f != "x" else "$x$" for f in fs])
    return P(f"{st[0]}: {lst(xs)}. Хүснэгтийн $x$-ийг олоорой." + t[0], f"{st[1]}: {lst(xs)}. Find $x$ in the table." + t[1], m(v),
             ws((v - 1, "arith", ("Нэгийг орхижээ. Тоолсноо зураад дараалан яваарай.", "One was missed. Cross them off as you count.")), (v + 1, "arith", ("Нэгийг хоёр удаа тоолжээ.", "One was counted twice.")), (k, "value-for-height"), (len(xs) - v, "wrong-choice", ("Энэ нь бусад сурагчийн тоо.", "That is the number of the other pupils."))),
             (f"${k}$ нь жагсаалтад ${v}$ удаа гарсан. Шалгавал бүх давтамжийн нийлбэр ${len(xs)}$ болно.", f"${k}$ occurs ${v}$ times in the list. Check: all the frequencies add up to ${len(xs)}$."), ("Бүх давтамжийн нийлбэр жагсаалтын тооны ширхэгтэй тэнцэх ёстой.", "The frequencies must add up to how many numbers are in the list."),
             [eq(f"{len(xs)} - " + " - ".join(str(f) for f in fs if f != "x"), v)])


@B.kind("figure", 1, [({0: 2, 1: 5, 2: 4, 3: 1, 4: 3}, 3, 0), ({5: 1, 6: 3, 7: 6, 8: 4, 9: 2}, 8, 1), ({1: 3, 2: 2, 3: 5, 4: 0, 5: 4}, 3, 2)])
def _(c, k, i):
    v = sum(f for u, f in c.items() if u >= k)
    xl = pick(i, ("Дүүгийн тоо", "Younger siblings"), ("Унтсан цаг", "Hours of sleep"), ("Дасгал хийсэн өдөр", "Days of exercise"))
    st = pick(i, ("Цэгэн диаграммд сурагчдын дүүгийн тоог үзүүлэв", "The dot plot shows how many younger siblings some pupils have", "дүүтэй вэ", "younger siblings"), ("Цэгэн диаграммд сурагчид өчигдөр хэдэн цаг унтсаныг үзүүлэв", "The dot plot shows how many hours some pupils slept last night", "цаг унтсан бэ", "hours"), ("Цэгэн диаграммд сурагчид долоо хоногт хэдэн өдөр дасгал хийснийг үзүүлэв", "The dot plot shows on how many days of a week some pupils exercised", "өдөр дасгал хийсэн бэ", "days"))
    en = pick(i, f"How many pupils have ${k}$ or more?", f"How many pupils slept ${k}$ hours or more?", f"How many pupils exercised on ${k}$ or more days?")
    return P(f"{st[0]}. Хэдэн сурагч ${k}$ ба түүнээс олон {st[2]}?", f"{st[1]}. {en}", m(v),
             ws((v - c[k], "part-missed", (f"${k}$ ч бас орно.", f"${k}$ itself is included.")), (c[k], "part-missed", (f"Зөвхөн ${k}$ утгыг тоолжээ.", f"Only the value ${k}$ was counted.")), (sum(c.values()) - v, "wrong-choice", ("Энэ нь бусад сурагчийн тоо.", "That is the number of the other pupils.")), (sum(c.values()), "wrong-choice", ("Бүх цэгийг тоолжээ.", "All the dots were counted.")), (v + 1, "arith")),
             (f"${k}$ ба түүнээс баруун тийших цэгүүд: ${' + '.join(str(c[u]) for u in sorted(c) if u >= k)} = {v}$.", f"The dots at ${k}$ and to its right: ${' + '.join(str(c[u]) for u in sorted(c) if u >= k)} = {v}$."), (f"${k}$ тооноос баруун тийш бүх цэгийг тоолоорой.", f"Count every dot from ${k}$ to the right."),
             [eq(f"{sum(c.values())} - {add([f for u, f in c.items() if u < k])}", v)], fig=dots(c, (min(c) - (1 if min(c) else 0), max(c) + 1), xl))


@B.kind("figure", 2, [({1: 3, 2: 4, 3: 2, 5: 1}, 0), ({2: 2, 3: 3, 4: 1, 6: 2}, 1), ({1: 2, 3: 4, 4: 3, 5: 1}, 2)])
def _(c, i):
    v = sum(a * b for a, b in c.items())
    n = sum(c.values())
    xl = pick(i, ("Ном", "Books"), ("Гоол", "Goals"), ("Зурсан зураг", "Drawings"))
    st = pick(i, ("Цэгэн диаграммд сурагчид амралтаараа хэдэн ном уншсаныг үзүүлэв. Бүгд нийлээд хэдэн ном уншсан бэ?", "The dot plot shows how many books some pupils read in the holidays. How many books did they read altogether?"), ("Цэгэн диаграммд тоглогчид улиралд хэдэн гоол оруулсныг үзүүлэв. Бүгд нийлээд хэдэн гоол оруулсан бэ?", "The dot plot shows how many goals some players scored in a season. How many goals did they score altogether?"), ("Цэгэн диаграммд хүүхдүүд хэдэн зураг зурсныг үзүүлэв. Бүгд нийлээд хэдэн зураг зурсан бэ?", "The dot plot shows how many drawings some children made. How many drawings did they make altogether?"))
    yl = pick(i, PU, ("Тоглогчийн тоо", "Players"), ("Хүүхдийн тоо", "Children"))
    ex = " + ".join(f"{a} \\cdot {b}" for a, b in sorted(c.items()))
    return P(*st, m(v), ws((n, "height-for-value", ("Энэ нь хүний тоо. Цэг бүрийн утгыг нэмнэ.", "That is the number of people. Add the value of every dot.")), (sum(c), "no-counts"), (v - max(c), "part-missed"), (v + min(c), "arith")),
             (f"${ex} = {v}$.",) * 2, ("Цэг бүр нэг хүн. Тэр хүн хэдийг хийсэн бэ?", "Each dot is one person. How many did that person have?"), [eq("+".join(f"{a}*{b}" for a, b in c.items()), v)], fig=dots(c, (0, 7), xl, yl))


@B.kind("figure", 1, [({2: 3, 3: 5, 4: 2, 6: 4, 7: 1}, 5, 0), ({10: 2, 11: 4, 13: 5, 14: 3}, 12, 1), ({4: 2, 5: 3, 6: 6, 7: 1, 9: 2}, 8, 2)])
def _(c, v, i):
    xl = pick(i, ("Оноо", "Points"), ("Нас", "Age"), ("Цаг", "Hours"))
    st = pick(i, ("Цэгэн диаграммд тоглолтод авсан оноог үзүүлэв. Хамгийн бага, хамгийн их онооны хооронд аль оноог хэн ч аваагүй вэ?", "The dot plot shows the points scored in a game. Which score between the lowest and the highest did nobody get?"), ("Цэгэн диаграммд дугуйлангийн хүүхдүүдийн насыг үзүүлэв. Хамгийн бага, хамгийн их насны хооронд аль насны хүүхэд алга байна вэ?", "The dot plot shows the ages of the children in a club. Which age between the youngest and the oldest is missing?"), ("Цэгэн диаграммд ажилчид хэдэн цаг ажилласныг үзүүлэв. Хамгийн бага, хамгийн их цагийн хооронд аль цагийг хэн ч ажиллаагүй вэ?", "The dot plot shows how many hours some workers worked. Which number of hours between the lowest and the highest did nobody work?"))
    yl = pick(i, PU, ("Хүүхдийн тоо", "Children"), ("Ажилчны тоо", "Workers"))
    few = min(c, key=lambda u: c[u])
    return P(*st, m(v), ws((few, "wrong-choice", ("Энэ утга цөөн ч гарсан.", "That value is rare, but it does occur.")), (0, "height-for-value", ("Энэ нь давтамж нь. Утгыг асуусан.", "That is its frequency. The value is asked for.")), (max(c) + 1, "wrong-choice", ("Энэ нь хамгийн их утгаас их.", "That is above the greatest value.")), (min(c) - 1, "wrong-choice", ("Энэ нь хамгийн бага утгаас бага.", "That is below the least value."))),
             (f"${v}$ дээр нэг ч цэг байхгүй, давтамж нь $0$.", f"There is no dot above ${v}$, so its frequency is $0$."), ("Цэггүй хоосон зайг хайгаарай.", "Look for a gap with no dots."),
             [eq(f"{sum(range(min(c), max(c) + 1))} - {add(c)}", v)], fig=dots(c, (min(c) - 1, max(c) + 1), xl, yl))


@B.kind("multi-step", 2, [({6: 2, 7: 5, 8: 7, 9: 4, 10: 2}, 9, 0), ({1: 6, 2: 4, 3: 7, 4: 3}, 3, 1), ({5: 3, 6: 4, 7: 5, 8: 9, 9: 4}, 8, 2)])
def _(c, k, i):
    n = sum(c.values())
    a = sum(f for u, f in c.items() if u >= k)
    v = Q(100 * a, n)
    st = pick(i, (f"Хүснэгтэд сурагчдын сорилын оноог үзүүлэв. ${k}$ ба түүнээс дээш оноо авсан нь бүх сурагчийн хэдэн хувь вэ?", f"The table shows the test scores of some pupils. What percent of the pupils scored ${k}$ or more?", ("Оноо", "Score")), (f"Хүснэгтэд сурагчид долоо хоногт хэдэн удаа усанд сэлдгийг үзүүлэв. ${k}$ ба түүнээс олон удаа сэлдэг нь бүх сурагчийн хэдэн хувь вэ?", f"The table shows how many times a week some pupils swim. What percent of the pupils swim ${k}$ or more times?", ("Удаа", "Times")), (f"Хүснэгтэд сурагчдын унтсан цагийг үзүүлэв. ${k}$ ба түүнээс олон цаг унтсан нь бүх сурагчийн хэдэн хувь вэ?", f"The table shows how many hours some pupils slept. What percent of the pupils slept ${k}$ hours or more?", ("Цаг", "Hours")))
    t = freq([st[2], PU], sorted(c), [c[u] for u in sorted(c)])
    p = lambda x: f"${n_(x)}\\%$"
    return P(st[0] + t[0], st[1] + t[1], p(v), [(p(a), "one-step-short", ("Энэ нь сурагчийн тоо, хувь биш.", "That is a number of pupils, not a percent.")), (p(100 - v), "wrong-choice", ("Энэ нь үлдсэн сурагчдын хувь.", "That is the percent of the others.")), (p(Q(100 * c[k], n)), "part-missed", (f"Зөвхөн ${k}$ утгыг тооцжээ.", f"Only the value ${k}$ was counted.")), (p(v + 5), "arith")],
             (f"Нийт ${plus([c[u] for u in sorted(c)])} = {n}$ сурагчийн ${a}$ нь: ${a} \\div {n} = {n_(Q(a, n))} = {n_(v)}\\%$.", f"${a}$ of the ${plus([c[u] for u in sorted(c)])} = {n}$ pupils: ${a} \\div {n} = {n_(Q(a, n))} = {n_(v)}\\%$."), ("Нийт хэдэн сурагч байгааг эхлээд олоорой.", "Find how many pupils there are in all first."), [eq(f"100*{a}/{add(c.values())}", v)])


@B.kind("reverse", 3, [({1: 2, 2: 3, 4: 2}, 20, 0), ({0: 1, 2: 4, 3: 2}, 19, 1), ({3: 3, 4: 1, 5: 2}, 29, 2)])
def _(c, T, i):
    s = sum(a * b for a, b in c.items())
    v = T - s
    n = sum(c.values())
    st = pick(i, (f"${n+1}$ сурагч нийлээд ${T}$ ном уншжээ. Диаграммд нэг сурагчийн цэгийг тавихаа мартсан байна. Тэр сурагч хэдэн ном уншсан бэ?", f"${n+1}$ pupils read ${T}$ books altogether. The dot of one pupil was forgotten in the plot. How many books did that pupil read?", ("Ном", "Books")),
              (f"Баг ${n+1}$ тоглолтод нийт ${T}$ гоол оруулжээ. Диаграммд нэг тоглолтын цэгийг тавихаа мартсан байна. Тэр тоглолтод хэдэн гоол оруулсан бэ?", f"A team scored ${T}$ goals in ${n+1}$ games. The dot of one game was forgotten in the plot. How many goals did the team score in that game?", ("Гоол", "Goals")),
              (f"${n+1}$ хүүхэд нийлээд ${T}$ алим түүжээ. Диаграммд нэг хүүхдийн цэгийг тавихаа мартсан байна. Тэр хүүхэд хэдэн алим түүсэн бэ?", f"${n+1}$ children picked ${T}$ apples altogether. The dot of one child was forgotten in the plot. How many apples did that child pick?", ("Алим", "Apples")))
    yl = pick(i, PU, ("Тоглолтын тоо", "Games"), ("Хүүхдийн тоо", "Children"))
    ex = " + ".join(f"{a} \\cdot {b}" for a, b in sorted(c.items()))
    return P(st[0], st[1], m(v), ws((s, "one-step-short", ("Энэ нь зурсан цэгүүдийн нийлбэр.", "That is the total of the dots that are drawn.")), (T - n, "height-for-value", ("Цэгийн тоог биш, утгуудыг хасна.", "Take away the values, not the number of dots.")), (T - sum(c), "no-counts"), (v + 1, "arith")),
             (f"Зурсан цэгүүд: ${ex} = {s}$. ${T} - {s} = {v}$.", f"The dots drawn give ${ex} = {s}$. ${T} - {s} = {v}$."), ("Диаграммд байгаа утгуудын нийлбэрийг эхлээд олоорой.", "First add up the values that are in the plot."), [eq(f"{'+'.join(f'{a}*{b}' for a, b in c.items())} + {v}", T)], fig=dots(c, (0, 7), st[2], yl))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Бодлогыг бүтнээр нь бодохгүй. Зөвхөн асуусан алхмыг хийнэ.", "Do not solve the whole problem. Do only the step that is asked for."),
         ("Медиан, дундаж, интервалын нэг алхмыг зөв хийх.", "Do one step of a median, a mean or an interval correctly."),
         ("Юу асуусныг уншаад тэр алхмыг л бичнэ.", "Read what is asked and write only that step."))


@C.kind("stripped-drill", 1, [((12, 5, 9, 5, 16, 7, 10), 3), ((21, 34, 18, 27, 18, 30, 25), 3), ((6, 0, 4, 11, 4, 8, 2, 9), 2)])
def _(xs, k):
    s = sorted(xs)
    v = s[k - 1]
    u = sorted(set(xs))
    return P(f"{lst(xs)} тоонуудыг өсөх дарааллаар бичвэл зүүнээс ${k}$ дахь нь аль тоо вэ?", f"Write {lst(xs)} in increasing order. Which number is in position ${k}$ from the left?", m(v),
             ws((xs[k - 1], "unsorted"), (u[k - 1], "arith", ("Давтагдсан тоог нэг л удаа бичжээ. Хоёуланг нь бичнэ.", "A repeated number was written only once. Write it both times.")), (s[-k], "wrong-choice", ("Баруун талаас тоолжээ.", "Counted from the right.")), (s[k], "arith"), (s[k - 2], "arith")),
             (f"Өсөх дарааллаар: {lst(s)}. ${k}$ дахь нь ${v}$.", f"In order: {lst(s)}. Number ${k}$ is ${v}$."), ("Давтагдсан тоог хоёр удаа бичээрэй.", "Write a repeated number twice."),
             [f"{sum(1 for x in xs if x < v)} < {k}", f"{sum(1 for x in xs if x <= v)} >= {k}"])


@C.kind("stripped-drill", 1, [(11,), (14,), (20,)])
def _(n):
    h = n // 2
    if n % 2:
        ans, wr = m(h + 1), ws((h, "arith", ("Хоёр талд нь ижил тооны утга үлдэж байна уу?", "Are equally many values left on both sides?")), (h + 2, "arith", ("Хоёр талд нь ижил тооны утга үлдэж байна уу?", "Are equally many values left on both sides?")), (Q(n, 2), "arith", ("Байрны дугаар бүхэл тоо байна.", "A position is a whole number.")))
        q = ("Медиан зүүнээс хэд дэх утга вэ?", "What is the position of the median, counting from the left?")
        why = (f"Голын утгын хоёр талд ${h}$ утга үлдэнэ. Байр нь ${h} + 1 = {h+1}$.", f"There are ${h}$ values on each side of the middle one. Its position is ${h} + 1 = {h+1}$.")
        chk = [eq(f"{h} + 1 + {h}", n)]
    else:
        ans = both(h, h + 1)
        wr = [(both(h - 1, h), "arith", ("Хоёр талд нь ижил тооны утга үлдэж байна уу?", "Are equally many values left on both sides?")), (both(h + 1, h + 2), "arith", ("Хоёр талд нь ижил тооны утга үлдэж байна уу?", "Are equally many values left on both sides?")), (both(1, n), "wrong-choice", ("Эдгээр нь хоёр захын байр.", "Those are the two ends."))]
        q = ("Медианыг олоход хэрэгтэй хоёр утга зүүнээс хэд, хэд дэх вэ?", "The median needs two of them. What are their positions, counting from the left?")
        why = (f"Голын хоёр утгын хоёр талд ${h-1}$ утга үлдэнэ. Байр нь ${h}$ ба ${h+1}$.", f"There are ${h-1}$ values on each side of the middle two. Their positions are ${h}$ and ${h+1}$.")
        chk = [eq(f"{h-1} + 2 + {h-1}", n)]
    return P(f"${n}$ утгыг өсөх дарааллаар бичжээ. {q[0]}", f"${n}$ values are written in increasing order. {q[1]}", ans, wr, why, ("Хоёр захаас нь нэг нэгээр нь хасаж үзээрэй.", "Cross them off in pairs, one from each end."), chk)


@C.kind("stripped-drill", 1, [((4, 0, 3, 5, 0, 6), 0), ((2, 7, 0, 1, 5), 1), ((0, 8, 0, 3, 9, 0, 1), 2)])
def _(xs, i):
    n = len(xs)
    st = pick(i, ("Тоглогч тоглолтууддаа {} гоол оруулжээ.", "A player scored {} goals in his games."), ("Дэлгүүр хэд хэдэн өдөр {} дугуй зарав.", "A shop sold {} bicycles on some days."), ("Автобус зогсоолуудаас {} хүн авав.", "A bus picked up {} people at its stops."))
    z = xs.count(0)
    return P(st[0].format(lst(xs)) + " Дунджийг олохын тулд нийлбэрийг хэдэд хуваах вэ? Дунджийг бодох шаардлагагүй.", st[1].format(lst(xs)) + " To find the mean, by what number do you divide the total? Do not work out the mean.", m(n),
             ws((n - z, "zero-skipped"), (sum(xs), "wrong-choice", ("Энэ нь нийлбэр. Хуваагч нь утгын тоо.", "That is the total. The divisor is the number of values.")), (max(xs), "biggest"), (n - 1, "divided-wrong"), (n + 1, "divided-wrong")),
             (f"Тэгийг оролцуулаад ${n}$ утга байна.", f"There are ${n}$ values, zeros included."), ("Тэг ч бас нэг утга.", "Zero is a value too."), [eq(" + ".join(["1"] * (n - z)) + f" + {z}", n)])


@C.kind("stripped-drill", 1, [((12, 20, 25, 10, 19, 30, 18, 20), 10, 20, 0), ((45, 50, 62, 55, 60, 48, 59, 50, 53), 50, 60, 1), ((5, 9, 10, 14, 15, 7, 12, 10), 10, 15, 2)])
def _(xs, a, b, i):
    v = sum(a <= x < b for x in xs)
    st = pick(i, ("Сурагчид сургуульдаа ирэхэд зарцуулсан минут", "Minutes that some pupils take to get to school"), ("Сурагчдын жин килограммаар", "Weights of some pupils in kilograms"), ("Нэг хичээлд гар өргөсөн тоо", "Numbers of raised hands in some lessons"))
    return P(f"{st[0]}: {lst(xs)}. Гистограммын ${a}$-${b}$ интервалд хэдэн утга орох вэ? {EDGE[0]}", f"{st[1]}: {lst(xs)}. How many values fall in the interval ${a}$-${b}$ of a histogram? {EDGE[1]}", m(v),
             ws((sum(a <= x <= b for x in xs), "edge-value", (f"${b}$ дараагийн интервалд орно.", f"${b}$ belongs to the next interval.")), (sum(a < x < b for x in xs), "edge-value", (f"${a}$ энэ интервалд орно.", f"${a}$ belongs to this interval.")), (sum(bool(x >= b) for x in xs), "wrong-bar", ("Өөр интервалын утгыг тоолжээ.", "Values of a different interval were counted.")), (sum(a < x <= b for x in xs), "edge-value"), (v + 1, "arith"), (len(xs), "wrong-choice", ("Энэ нь бүх утгын тоо.", "That is the number of all the values."))),
             (f"Эдгээр нь {lst(sorted(x for x in xs if a <= x < b))}, нийт ${v}$.", f"They are {lst(sorted(x for x in xs if a <= x < b))}, ${v}$ in all."), (f"${a}$ орно, ${b}$ орохгүй.", f"${a}$ is in, ${b}$ is not."),
             [eq("+".join(f"Piecewise((1, ({x} >= {a}) & ({x} < {b})), (0, True))" for x in xs), v)])


@C.kind("figure", 1, [({3: 2, 4: 5, 5: 3, 7: 1}, 0), ({6: 1, 7: 2, 8: 6, 9: 4, 10: 2}, 1), ({0: 4, 1: 3, 2: 5, 5: 2}, 2)])
def _(c, i):
    lo, hi = min(c), max(c)
    fs = list(c.values())
    xl = pick(i, ("Оноо", "Points"), ("Цаг", "Hours"), ("Удаа", "Times"))
    st = pick(i, ("сурагчдын авсан оноог", "the points some pupils got"), ("сурагчдын унтсан цагийг", "how many hours some pupils slept"), ("сурагчид хэдэн удаа хоцорсныг", "how many times some pupils were late"))
    return P(f"Цэгэн диаграммд {st[0]} үзүүлэв. Далайцыг олоход хэрэгтэй хоёр утгыг бичээрэй.", f"The dot plot shows {st[1]}. Write the two values needed to find the range.", both(lo, hi),
             [(both(min(fs), max(fs)), "height-for-value"), (both(lo, max(c, key=c.get)), "mode-instead", ("Хамгийн олон цэгтэй утга биш, хамгийн их утга хэрэгтэй.", "The greatest value is needed, not the one with the most dots.")), (both(sorted(c)[1], hi), "wrong-choice", ("Хамгийн зүүн талын цэгийг хараарай.", "Look at the dot furthest to the left."))],
             (f"Хамгийн зүүн талын цэг ${lo}$, хамгийн баруун талынх ${hi}$ дээр байна.", f"The dot furthest left is at ${lo}$ and the one furthest right is at ${hi}$."), ("Далайц нь хамгийн их, хамгийн бага утгаар тодорхойлогдоно.", "The range comes from the greatest and the least value."), [f"Eq(Min({', '.join(map(str, c))}), {lo})", f"Eq(Max({', '.join(map(str, c))}), {hi})"], fig=dots(c, (max(lo - 1, 0), hi + 1), xl))


@C.kind("stripped-drill", 1, [(14, 19), (8, 13), (26, 30)])
def _(a, b):
    v = Q(a + b, 2)
    return P(f"Өсөх дарааллаар бичсэн өгөгдлийн голын хоёр тоо нь ${a}$ ба ${b}$. Медиан хэд вэ?", f"In a sorted list the two middle numbers are ${a}$ and ${b}$. What is the median?", m(v),
             ws((a, "one-middle"), (b, "one-middle"), (a + b, "not-divided", ("Нийлбэрийг хоёрт хуваагаагүй байна.", "The sum was not divided by two.")), (b - a, "wrong-choice", ("Энэ нь хоёр тооны зөрүү.", "That is the difference of the two."))),
             (f"$({a} + {b}) \\div 2 = {n_(v)}$.",) * 2, ("Хоёр тооны яг дундах тоог олоорой.", "Find the number exactly halfway between them."), [eq(f"Rational({a}+{b},2)", v)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Дундаж", "The mean"),
         ("Дундаж нь бүгдийг тэнцүү хуваахад нэгд ногдох хэмжээ.", "The mean is what each one gets when everything is shared equally."),
         ("Дундаж олох, дунджаар нийлбэр ба дутуу утгыг олох.", "Find a mean, and use a mean to find a total or a missing value."),
         ("Нийлбэрийг утгын тоонд хуваана. Урвуугаар нь дунджийг утгын тоогоор үржүүлбэл нийлбэр гарна.", "Divide the total by the number of values. The other way round, mean times count gives the total."))


@D.kind("figure", 1, [((3, 7, 4, 6), 0), ((8, 2, 5, 9), 1), ((10, 4, 1, 9), 2)])
def _(v, i):
    L = [("Ану", "Anu"), ("Бат", "Bat"), ("Дулам", "Dulam"), ("Тэмүүлэн", "Temuulen")]
    a = mean(v)
    st = pick(i, ("Дөрвөн хүүхдийн чихрийн тоог диаграммд үзүүлэв. Чихрээ нийлүүлээд тэнцүү хуваавал хүүхэд бүрд хэд ногдох вэ?", "The chart shows how many sweets four children have. They put them together and share equally. How many does each child get?", ("чихэр", "sweets")), ("Дөрвөн хүүхдийн цуглуулсан наалтын тоог диаграммд үзүүлэв. Наалтаа нийлүүлээд тэнцүү хуваавал хүүхэд бүрд хэд ногдох вэ?", "The chart shows how many stickers four children have. They put them together and share equally. How many does each child get?", ("наалт", "stickers")), ("Дөрвөн хүүхдийн түүсэн самрын тоог диаграммд үзүүлэв. Самраа нийлүүлээд тэнцүү хуваавал хүүхэд бүрд хэд ногдох вэ?", "The chart shows how many nuts four children picked. They put them together and share equally. How many does each child get?", ("самар", "nuts")))
    return P(st[0], st[1], m(a), ws((sum(v), "not-divided"), (Q(max(v) + min(v), 2), "part-missed", ("Зөвхөн хамгийн их, хамгийн бага хоёрыг ашигласан.", "Only the greatest and the least were used.")), (max(v) - min(v), "range-instead"), (Q(sum(v), 2), "divided-wrong"), (a + 1, "arith")),
             (f"${plus(v)} = {sum(v)}$, ${sum(v)} \\div 4 = {n_(a)}$.",) * 2, ("Нийт хэд байна вэ?", "How many are there in all?"), [eq(f"{add(v)}/4", a)], fig=bars(L, v, st[2], 2))


@D.kind("direct", 1, [((6, 9, 7, 10, 5), 0), ((24, 18, 30, 20), 1), ((3, 8, 2, 6, 4, 4), 2)])
def _(xs, i):
    n, a = len(xs), mean(xs)
    st = pick(i, (f"Энхжин таван өдөр {lst(xs)} минут гүйв. Өдөрт дунджаар хэдэн минут гүйсэн бэ?", f"Enkhjin ran for {lst(xs)} minutes on five days. What is the mean number of minutes a day?"), (f"Дөрвөн ангид {lst(xs)} ном байна. Нэг ангид дунджаар хэдэн ном байна вэ?", f"Four classrooms have {lst(xs)} books. What is the mean number of books in a classroom?"), (f"Дэлгэр зургаан удаа загасчлахдаа {lst(xs)} загас барьжээ. Нэг удаад дунджаар хэдэн загас барьсан бэ?", f"Delger went fishing six times and caught {lst(xs)} fish. What is the mean number of fish a trip?"))
    return P(*st, m(a), ws((sum(xs), "not-divided"), (xs[n // 2], "median-for-mean", ("Энэ нь жагсаалтын голд бичигдсэн тоо.", "That is the number written in the middle.") if n % 2 else ("Энэ нь жагсаалтын зөвхөн нэг тоо. Бүгдийг нэмээд, хэдэн тоо байгаад нь хуваана.", "That is only one number from the list. Add them all and divide by how many there are.")), (med(xs), "median-for-mean"), (Q(sum(xs), n - 1), "divided-wrong"), (max(xs) - min(xs), "range-instead"), (a + 1, "arith")),
             (f"${plus(xs)} = {sum(xs)}$, ${sum(xs)} \\div {n} = {n_(a)}$.",) * 2, ("Бүгдийг нэмээд, хэдэн тоо байгаад нь хуваана.", "Add them all and divide by how many there are."), [eq(f"{add(xs)}/{n}", a)])


@D.kind("reverse", 2, [((8, 6, 9), 7, 0), ((12, 15, 10, 14), 13, 1), ((20, 26, 17), 22, 2)])
def _(xs, a, i):
    n = len(xs) + 1
    v = a * n - sum(xs)
    nm = pick(i, ("Дөрвөн сорилын дундаж оноо", "The mean score of four tests is", "Гурван сорилын оноо", "Three of the scores are", "Дөрөв дэх оноо", "What is the fourth score?"), ("Таван өдрийн дундаж температур", "The mean temperature of five days is", "Дөрвөн өдрийнх нь", "On four of the days it was", "Тав дахь өдрийнх", "What was it on the fifth day?"), ("Дөрвөн хайрцаг дахь алимны дундаж тоо", "The mean number of apples in four boxes is", "Гурван хайрцагт", "Three of the boxes hold", "Дөрөв дэх хайрцагт хэдэн алим", "How many are in the fourth box?"))
    end = pick(i, "хэд вэ?", "хэдэн градус вэ?", "байна вэ?")
    mid = pick(i, "", " градус", " алим байна")
    d = pick(i, "", "$^\\circ$", "")
    return P(f"{nm[0]} ${a}$. {nm[2]} {lst(xs)}{mid if i != 1 else ''}. {nm[4]} {end}", f"{nm[1]} ${a}$. {nm[3]} {lst(xs)}. {nm[5]}", m(v),
             ws((a, "wrong-choice", ("Дундаж нь өөрөө дутуу утга биш.", "The mean itself is not the missing value.")), (a * n, "one-step-short", ("Энэ нь бүх утгын нийлбэр.", "That is the total of all the values.")), (a * (n - 1) - sum(xs), "divided-wrong", (f"Дунджийг {W(n - 1, 'ins')} үржүүлжээ. Нийт ${n}$ утга байгаа.", f"The mean was multiplied by ${n-1}$. There are ${n}$ values in all.")) if a * (n - 1) > sum(xs) else (v + 2, "arith"), (abs(sum(xs) - a), "arith"), (v + 1, "arith")),
             (f"Нийлбэр нь ${a} \\cdot {n} = {a*n}$ байх ёстой. ${a*n} - ({plus(xs)}) = {a*n} - {sum(xs)} = {v}$.", f"The total must be ${a} \\cdot {n} = {a*n}$. ${a*n} - ({plus(xs)}) = {a*n} - {sum(xs)} = {v}$."), ("Дунджаас нийлбэрийг эхлээд олоорой.", "Turn the mean into a total first."), [eq(f"({add(xs)} + {v})/{n}", a)])


@D.kind("figure", 2, [({1: 2, 2: 4, 3: 1, 5: 1}, 0), ({2: 3, 3: 1, 4: 4, 6: 2}, 1), ({0: 3, 1: 2, 4: 3, 5: 2}, 2)])
def _(c, i):
    S, n = sum(a * b for a, b in c.items()), sum(c.values())
    v = Q(S, n)
    xl = pick(i, ("Тэжээвэр амьтан", "Pets"), ("Гоол", "Goals"), ("Ирээгүй өдөр", "Days missed"))
    st = pick(i, ("Цэгэн диаграммд айлуудын тэжээвэр амьтны тоог үзүүлэв. Нэг айл дунджаар хэдэн амьтантай вэ?", "The dot plot shows how many pets some families have. What is the mean number of pets in a family?"), ("Цэгэн диаграммд багийн тоглолт бүрд оруулсан гоолыг үзүүлэв. Нэг тоглолтод дунджаар хэдэн гоол оруулсан бэ?", "The dot plot shows how many goals a team scored in each game. What is the mean number of goals in a game?"), ("Цэгэн диаграммд сурагчид хэдэн өдөр хичээлд ирээгүйг үзүүлэв. Нэг сурагч дунджаар хэдэн өдөр ирээгүй вэ?", "The dot plot shows how many days some pupils missed school. What is the mean number of days a pupil missed?"))
    yl = pick(i, ("Айлын тоо", "Families"), ("Тоглолтын тоо", "Games"), PU)
    ex = " + ".join(f"{a} \\cdot {b}" for a, b in sorted(c.items()))
    return P(*st, m(v), ws((mean(list(c)), "no-counts"), (Q(S, len(c)), "divided-wrong", ("Бүх цэгийн тоонд хуваана.", "Divide by the number of all the dots.")), (S, "not-divided"), (Q(n, len(c)), "height-for-value", ("Энэ нь давтамжуудын дундаж.", "That is the mean of the frequencies.")), (max(c, key=c.get), "mode-instead"), (v + 1, "arith")),
             (f"${ex} = {S}$. Нийт ${n}$ цэг: ${S} \\div {n} = {n_(v)}$.", f"${ex} = {S}$. There are ${n}$ dots: ${S} \\div {n} = {n_(v)}$."), ("Цэг бүр нэг утга. Давтагдсан утгыг давтагдсан тоогоор нь нэмнэ.", "Every dot is one value. Add a repeated value as often as it occurs."), [eq("(" + "+".join(f"{a}*{b}" for a, b in c.items()) + f")/{add(c.values())}", v)], fig=dots(c, (0, 7), xl, yl))


@D.kind("multi-step", 2, [(4, 7, 12, 0), (5, 10, 4, 1), (3, 20, 28, 2)])
def _(n, a, x, i):
    v = Q(n * a + x, n + 1)
    st = pick(i, (f"${n}$ хүүхдийн дундаж нас ${a}$. Тэдэнд ${x}$ настай хүүхэд нэгдэв. Одоо дундаж нас хэд вэ?", f"The mean age of ${n}$ children is ${a}$. A child aged ${x}$ joins them. What is the mean age now?"), (f"Анужин ${n}$ тоглолтод дунджаар ${a}$ оноо авчээ. Дараагийн тоглолтод ${x}$ оноо авав. Одоо дундаж оноо нь хэд вэ?", f"Anujin's mean score in ${n}$ games is ${a}$. In the next game she scores ${x}$. What is her mean now?"), (f"${n}$ шуудай дунджаар ${a}$ кг жинтэй. Дээр нь ${x}$ кг жинтэй шуудай нэмэв. Одоо нэг шуудай дунджаар хэдэн килограмм вэ?", f"${n}$ sacks have a mean weight of ${a}$ kg. A sack of ${x}$ kg is added. What is the mean weight of a sack in kilograms now?"))
    return P(*st, m(v), ws((Q(a + x, 2), "means-averaged", (f"Өмнөх ${n}$ утгыг нэг мэт тоолжээ.", f"The ${n}$ earlier values were counted as one.")), (Q(n * a + x, n), "divided-wrong", ("Одоо нэг утга нэмэгдсэн.", "There is one more value now.")), (n * a + x, "not-divided"), (a, "wrong-choice", ("Шинэ утга дунджаас өөр тул дундаж өөрчлөгдөнө.", "The new value is not the mean, so the mean changes."))),
             (f"Өмнөх нийлбэр ${n} \\cdot {a} = {n*a}$. Одоо ${n*a} + {x} = {n*a+x}$, ${n*a+x} \\div {n+1} = {n_(v)}$.", f"The old total is ${n} \\cdot {a} = {n*a}$. Now ${n*a} + {x} = {n*a+x}$ and ${n*a+x} \\div {n+1} = {n_(v)}$."), ("Өмнөх утгуудын нийлбэр хэд байсан бэ?", "What was the total of the earlier values?"), [eq(f"({n}*{a} + {x})/{n+1}", v)])


@D.kind("find-the-mistake", 2, [((3, 0, 4, 2, 1), 0), ((6, 5, 0, 9, 4, 0), 1), ((7, 0, 9, 8), 2)])
def _(xs, i):
    n, S = len(xs), sum(xs)
    k = sum(bool(x > 0) for x in xs)
    v, w = Q(S, n), Q(S, k)
    st = pick(i, (f"Баг таван тоглолтод {lst(xs)} гоол оруулжээ. Содон дунджийг ${S} \\div {k} = {n_(w)}$ гэж олов. Алдааг засаж, зөв дунджийг бичээрэй.", f"A team scored {lst(xs)} goals in five games. Sodon found the mean as ${S} \\div {k} = {n_(w)}$. Correct the mistake and write the right mean."), (f"Зургаан хүүхэд {lst(xs)} ном уншжээ. Содон дунджийг ${S} \\div {k} = {n_(w)}$ гэж олов. Алдааг засаж, зөв дунджийг бичээрэй.", f"Six children read {lst(xs)} books. Sodon found the mean as ${S} \\div {k} = {n_(w)}$. Correct the mistake and write the right mean."), (f"Сувд дөрвөн долоо хоногт {lst(xs)} мянган төгрөг хуримтлуулжээ. Содон дунджийг ${S} \\div {k} = {n_(w)}$ гэж олов. Алдааг засаж, зөв дунджийг бичээрэй. Хариуг мянган төгрөгөөр бичээрэй.", f"In four weeks Suvd saved {lst(xs)} thousand tugriks. Sodon found the mean as ${S} \\div {k} = {n_(w)}$. Correct the mistake and write the right mean. Give the answer in thousand tugriks."))
    return P(*st, m(v), ws((Q(S, n + 1), "divided-wrong"), (S, "not-divided"), (v + 1, "arith"), (med(xs), "median-for-mean"), (max(xs), "biggest")),
             (f"Тэг утгыг тоолоогүй байна. Нийт ${n}$ утга: ${S} \\div {n} = {n_(v)}$.", f"The zeros were not counted. There are ${n}$ values: ${S} \\div {n} = {n_(v)}$."), ("Нийт хэдэн утга байгааг дахин тоолоорой.", "Count again how many values there are."), [eq(f"{add(xs)}/{n}", v), eq(f"{add(xs)}/{k}", w)])


@D.kind("multi-step", 3, [(10, 6, 20, 9, 0), (5, 14, 15, 10, 1), (30, 4, 10, 8, 2)])
def _(n, a, k, b, i):
    v = Q(n * a + k * b, n + k)
    st = pick(i, (f"Нэг бүлгийн ${n}$ сурагч дунджаар ${a}$ ном, нөгөө бүлгийн ${k}$ сурагч дунджаар ${b}$ ном уншжээ. Хоёр бүлгийг нийлүүлбэл нэг сурагч дунджаар хэдэн ном уншсан бэ?", f"In one group ${n}$ pupils read a mean of ${a}$ books and in another ${k}$ pupils read a mean of ${b}$ books. What is the mean number of books per pupil in the two groups together?"), (f"${n}$ том хайрцаг дунджаар ${a}$ кг, ${k}$ жижиг хайрцаг дунджаар ${b}$ кг жинтэй. Бүх хайрцгийн дундаж жин хэдэн килограмм вэ?", f"${n}$ big boxes have a mean weight of ${a}$ kg and ${k}$ small boxes a mean weight of ${b}$ kg. What is the mean weight of all the boxes in kilograms?"), (f"Цэцэрлэгийн ${n}$ хүүхдийн дундаж нас ${a}$, сургуулийн ${k}$ хүүхдийн дундаж нас ${b}$. Бүх хүүхдийн дундаж нас хэд вэ?", f"The mean age of ${n}$ children from a kindergarten is ${a}$ and the mean age of ${k}$ children from a school is ${b}$. What is the mean age of all the children?"))
    return P(*st, m(v), ws((Q(a + b, 2), "means-averaged"), (n * a + k * b, "not-divided"), (a + b, "arith"), (v + 1, "arith")),
             (f"${n} \\cdot {a} + {k} \\cdot {b} = {n*a+k*b}$. Нийт ${n} + {k} = {n+k}$: ${n*a+k*b} \\div {n+k} = {n_(v)}$.", f"${n} \\cdot {a} + {k} \\cdot {b} = {n*a+k*b}$. There are ${n} + {k} = {n+k}$ in all: ${n*a+k*b} \\div {n+k} = {n_(v)}$."), ("Бүлэг бүрийн нийлбэрийг олоорой.", "Find the total of each group."), [eq(f"({n}*{a} + {k}*{b})/({n}+{k})", v)])


@D.kind("recall", 2, [(5, 12, 3, "+"), (4, 9, 2, "x"), (6, 20, 5, "-")])
def _(n, a, k, o):
    v = {"+": a + k, "x": a * k, "-": a - k}[o]
    st = {"+": (f"${n}$ хүүхэд дунджаар ${a}$ бөмбөлөгтэй. Хүүхэд бүрд ${k}$ бөмбөлөг нэмж өгөв. Одоо дундаж хэд вэ?", f"${n}$ children have a mean of ${a}$ balloons. Each child gets ${k}$ more. What is the mean now?"),
          "x": (f"${n}$ тоглогчийн дундаж оноо ${a}$. Тоглогч бүрийн оноог ${k}$ дахин ихэсгэв. Одоо дундаж хэд вэ?", f"The mean score of ${n}$ players is ${a}$. Every score is made ${k}$ times as big. What is the mean now?"),
          "-": (f"${n}$ хүүхэд дунджаар ${a}$ чихэртэй. Хүүхэд бүр ${k}$ чихрээ идэв. Одоо дундаж хэд вэ?", f"${n}$ children have a mean of ${a}$ sweets. Each child eats ${k}$ of them. What is the mean now?")}[o]
    new = {"+": n * a + n * k, "x": n * a * k, "-": n * a - n * k}[o]
    w = {"+": (a, a + n * k, Q(n * a + k, n), a - k), "x": (a, a + k, n * a * k, a * k * 2), "-": (a, n * a - n * k, a + k, a - k - 1)}[o]
    return P(*st, m(v), ws((w[0], "wrong-choice", ("Утга бүр өөрчлөгдсөн тул дундаж ч өөрчлөгдөнө.", "Every value changes, so the mean changes too.")), *[(x, "not-divided" if x == new else "arith") for x in w[1:]]),
             (f"Нийлбэр ${n*a}$ байснаа ${new}$ болов. ${new} \\div {n} = {v}$.", f"The total goes from ${n*a}$ to ${new}$. ${new} \\div {n} = {v}$."), ("Нийлбэр хэдээр өөрчлөгдөх вэ?", "How does the total change?"), [eq({"+": f"({n}*{a} + {n}*{k})/{n}", "x": f"{n}*{a}*{k}/{n}", "-": f"({n}*{a} - {n}*{k})/{n}"}[o], v)])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Медиан ба моод", "Median and mode"),
         ("Медиан нь эрэмбэлсэн өгөгдлийн голын утга. Моод нь хамгийн олон удаа гарсан утга.", "The median is the middle of the sorted data. The mode is the most frequent value."),
         ("Медиан, моодыг олох, тэдгээрээр дутуу утгыг тогтоох.", "Find the median and the mode and use them to find a missing value."),
         ("Өсөх дарааллаар бичнэ. Утгын тоо тэгш бол голын хоёр тооны дунджийг авна.", "Put the values in order. With an even number of values, take the mean of the two in the middle."))


@E.kind("direct", 1, [((14, 9, 17, 6, 12), 0), ((38, 25, 31, 40, 25, 33, 29), 1), ((7, 3, 8, 3, 5), 2)])
def _(xs, i):
    s, n = sorted(xs), len(xs)
    v = med(xs)
    st = pick(i, (f"Таван хүүхэд {lst(xs)} удаа гар дээрээ суниав. Медианыг олоорой.", f"Five children did {lst(xs)} push-ups. Find the median."), (f"Долоон сурагчийн сорилын оноо {lst(xs)}. Медианыг олоорой.", f"Seven pupils scored {lst(xs)} in a test. Find the median."), (f"Номын сангаас таван өдөр {lst(xs)} ном авчээ. Медианыг олоорой.", f"On five days {lst(xs)} books were borrowed from a library. Find the median."))
    return P(*st, m(v), ws((xs[n // 2], "unsorted"), (mean(xs), "mean-for-median"), (max(xs) - min(xs), "range-instead"), (s[n // 2 - 1], "arith"), (s[n // 2 + 1], "arith")),
             (f"Өсөх дарааллаар: {lst(s)}. Голд нь ${n_(v)}$.", f"In order: {lst(s)}. The middle one is ${n_(v)}$."), ("Эхлээд өсөх дарааллаар бичээрэй.", "Put them in order first."), [f"Eq({sum(bool(x < v) for x in xs)}, {n // 2})", f"Eq({sum(bool(x > v) for x in xs)}, {n // 2})"])


@E.kind("direct", 2, [((12, 7, 15, 10, 8, 20), 0), ((45, 60, 30, 50), 1), ((3, 9, 4, 8, 6, 3, 7, 10), 2)])
def _(xs, i):
    s, h = sorted(xs), len(xs) // 2
    v = med(xs)
    st = pick(i, (f"Зургаан өдрийн агаарын температур {lst(xs)} градус байв. Медианыг олоорой.", f"The temperature on six days was {lst(xs)} degrees. Find the median."), (f"Дөрвөн сурагч гэрийн даалгавартаа {lst(xs)} минут зарцуулжээ. Медианыг олоорой.", f"Four pupils spent {lst(xs)} minutes on homework. Find the median."), (f"Найман тоглогчийн оноо {lst(xs)}. Медианыг олоорой.", f"Eight players scored {lst(xs)} points. Find the median."))
    return P(*st, m(v), ws((Q(xs[h - 1] + xs[h], 2), "unsorted"), (s[h - 1], "one-middle"), (s[h], "one-middle"), (mean(xs), "mean-for-median")),
             (f"Өсөх дарааллаар: {lst(s)}. $({s[h-1]} + {s[h]}) \\div 2 = {n_(v)}$.", f"In order: {lst(s)}. $({s[h-1]} + {s[h]}) \\div 2 = {n_(v)}$."), ("Голд нь хоёр тоо үлдэнэ.", "Two numbers are left in the middle."), [eq(f"Rational({s[h-1]}+{s[h]},2)", v), eq(sum(bool(x <= s[h - 1]) for x in xs), h)])


@E.kind("figure", 2, [({1: 2, 2: 5, 3: 1, 4: 3, 6: 2}, 0), ({5: 4, 6: 1, 7: 2, 8: 1, 9: 3}, 1), ({0: 1, 1: 3, 2: 2, 3: 1, 5: 4}, 2)])
def _(c, i):
    s = spread(c)
    n = len(s)
    md, mo = med(s), max(c, key=c.get)
    xl = pick(i, ("Хүүхдийн тоо", "Children"), ("Оноо", "Score"), ("Дуудлага", "Calls"))
    st = pick(i, ("айлуудын хүүхдийн тоог", "the number of children in some families"), ("сурагчдын оноог", "the scores of some pupils"), ("хүмүүс өдөрт хэдэн удаа утсаар ярьсныг", "how many phone calls some people made in a day"))
    yl = pick(i, ("Айлын тоо", "Families"), PU, ("Хүний тоо", "People"))
    o = lambda a, b: (f"медиан ${n_(a)}$, моод ${n_(b)}$", f"median ${n_(a)}$, mode ${n_(b)}$")
    return P(f"Цэгэн диаграммд {st[0]} үзүүлэв. Медиан ба моодыг олоорой.", f"The dot plot shows {st[1]}. Find the median and the mode.", o(md, mo),
             [(o(mo, md), "wrong-choice", ("Медиан, моод хоёрыг сольжээ.", "Median and mode are swapped.")), (o(md, c[mo]), "height-for-value"), (o(med(list(c)), mo), "no-counts", ("Давтагдсан утгыг ч тоолж байж голыг олно.", "Repeated values count when you look for the middle.")), (o(md, max(c)), "biggest"), (o(md + 1, mo), "arith")],
             (f"Нийт ${n}$ цэг, голынх нь {nth(n//2+1)} цэг: ${n_(md)}$. Хамгийн олон цэгтэй утга ${mo}$.", f"There are ${n}$ dots and the middle one is dot number ${n//2+1}$: ${n_(md)}$. The value with the most dots is ${mo}$."), ("Цэгүүдийг зүүнээс нь тоолж, голын цэгт хүрээрэй.", "Count the dots from the left until you reach the middle one."), [f"{sum(bool(x < md) for x in s)} <= {n//2}", f"{sum(bool(x > md) for x in s)} <= {n//2}", f"Eq(Max({', '.join(map(str, c.values()))}), {c[mo]})"], fig=dots(c, (max(min(c) - 1, 0), max(c) + 1), xl, yl))


@E.kind("modelling", 2, [((35, 36, 37, 38, 39), (4, 7, 12, 9, 3), 0), ((128, 134, 140, 146, 152), (3, 8, 6, 11, 5), 1), ((18, 20, 22, 24, 26), (5, 6, 14, 10, 8), 2)])
def _(xs, fs, i):
    k = fs.index(max(fs))
    v = xs[k]
    st = pick(i, ("Дэлгүүр өчигдөр зарсан гутлын размерыг бичжээ. Дэлгүүр нэг размерын гутлыг бусдаас олноор захиална. Аль размерыг захиалах нь зөв бэ?", "A shop wrote down the sizes of the shoes it sold yesterday. It will order more of one size than of the others. Which size should that be?", ("Размер", "Size"), ("Зарсан тоо", "Sold")), ("Оёдлын газар өнгөрсөн сард оёсон хүүхдийн дээлийн размерыг бичжээ. Нэг размерын дээлийг бусдаас олноор бэлдэнэ. Аль размерыг бэлдэх нь зөв бэ?", "A tailor wrote down the sizes of the children's deels sewn last month. More of one size will be prepared than of the others. Which size should that be?", ("Размер", "Size"), ("Оёсон тоо", "Sewn")), ("Дугуйн засварын газар сольсон дугуйн хэмжээг бичжээ. Нэг хэмжээний дугуйг бусдаас олноор нөөцөлнө. Аль хэмжээг нөөцлөх нь зөв бэ?", "A bicycle repair shop wrote down the sizes of the wheels it replaced. It will stock more of one size than of the others. Which size should that be?", ("Хэмжээ", "Size"), ("Сольсон тоо", "Replaced")))
    t = freq(st[2:], xs, fs)
    s = spread(dict(zip(xs, fs)))
    return P(st[0] + t[0], st[1] + t[1], m(v), ws((max(fs), "height-for-value"), (max(xs), "biggest"), (xs[k - 1], "wrong-choice", (pick(i, "Энэ размер", "Энэ размер", "Энэ хэмжээ") + " арай цөөн гарсан.", "That size occurs less often.")), (xs[k + 1], "wrong-choice", ("Энэ нь арай цөөн гарсан.", "That one occurs less often."))),
             (f"${v}$ хамгийн олон буюу ${max(fs)}$ удаа гарсан. Энэ нь моод.", f"${v}$ occurs most often, ${max(fs)}$ times. It is the mode."), ("Хамгийн олон удаа гарсныг хайгаарай.", "Look for the one that occurs most often."), [f"{max(fs)} > {f}" for j, f in enumerate(fs) if j != k])


@E.kind("find-the-mistake", 2, [((10, 3, 15, 6, 11), 0), ((25, 40, 18, 32, 21), 1), ((9, 14, 5, 12, 6, 10, 8), 2)])
def _(xs, i):
    s, n = sorted(xs), len(xs)
    v, w = med(xs), xs[n // 2]
    nm = pick(i, ("Ариун", "Ariun"), ("Маралмаа", "Maralmaa"), ("Очир", "Ochir"))
    return P(f"{nm[0]} {lst(xs)} тоонуудын медианыг ${w}$ гэж олжээ. Алдааг засаж, зөв медианыг бичээрэй.", f"{nm[1]} says that the median of {lst(xs)} is ${w}$. Correct the mistake and write the right median.", m(v),
             ws((mean(xs), "mean-for-median"), (s[n // 2 + 1], "arith"), (s[n // 2 - 1], "arith"), (max(xs) - min(xs), "range-instead")),
             (f"Эрэмбэлээгүй байна. Өсөх дарааллаар: {lst(s)}. Голд нь ${n_(v)}$.", f"The numbers were not sorted. In order: {lst(s)}. The middle one is ${n_(v)}$."), ("Медиан олохын өмнө юу хийх ёстой вэ?", "What has to be done before finding a median?"), [f"Eq({sum(bool(x < v) for x in xs)}, {n // 2})", f"Eq({sum(bool(x > v) for x in xs)}, {n // 2})", f"Ne({w}, {n_(v)})"])


@E.kind("reverse", 3, [((3, 5), (14,), 7), ((10, 12), (25,), 15), ((6, 9, 13), (22, 30), 16)])
def _(a, b, v):
    x = 2 * v - a[-1]
    assert a[-1] <= x <= b[0]
    s = [*map(str, a), "x", *map(str, b)]
    L = ", ".join(f"${t}$" for t in s)
    return P(f"{L} тоонуудыг өсөх дарааллаар бичжээ. Медиан нь ${v}$ бол $x$ хэд вэ?", f"The numbers {L} are in increasing order. Their median is ${v}$. What is $x$?", m(x),
             ws((v, "wrong-choice", (f"Голд хоёр тоо байна: ${a[-1]}$ ба $x$.", f"There are two numbers in the middle: ${a[-1]}$ and $x$.")), (2 * v, "one-step-short", (f"Энэ нь $x$ ба ${a[-1]}$ хоёрын нийлбэр.", f"That is the sum of $x$ and ${a[-1]}$.")), (x + 1, "arith"), (v - a[-1], "one-step-short", ("Энэ нь медиан хүртэлх зай.", "That is the distance to the median."))),
             (f"Голын хоёр тоо ${a[-1]}$ ба $x$. Медиан нь тэдний яг дунд тул $x = {v} + ({v} - {a[-1]}) = {x}$.", f"The two middle numbers are ${a[-1]}$ and $x$. The median is exactly halfway, so $x = {v} + ({v} - {a[-1]}) = {x}$."), ("Хэдэн тоо байна вэ? Голд нь аль хоёр тоо байна вэ?", "How many numbers are there? Which ones are in the middle?"), [eq(f"Rational({a[-1]}+{x},2)", v)])


@E.kind("reverse", 2, [((4, 6, 7, 6, 4, 9), 4, 0), ((12, 10, 15, 12, 10, 11), 10, 1), ((8, 5, 5, 3, 8, 2), 8, 2)])
def _(xs, v, i):
    o = next(x for x in xs if xs.count(x) == 2 and x != v)
    rest = [x for x in xs if xs.count(x) == 1]
    return P(f"{lst(xs)}, $x$ өгөгдөл ганц моодтой, тэр нь ${v}$. $x$ хэд вэ?", f"The data {lst(xs)}, $x$ has only one mode and it is ${v}$. What is $x$?", m(v),
             ws((o, "wrong-choice", (f"Тэгвэл моод нь ${o}$ болно.", f"Then the mode would be ${o}$.")), (rest[0], "wrong-choice", ("Тэгвэл гурван тоо хоёр удаа гарна.", "Then three numbers would occur twice.")), (rest[1], "wrong-choice", ("Тэгвэл гурван тоо хоёр удаа гарна.", "Then three numbers would occur twice.")), (3, "height-for-value", ("Энэ нь хэдэн удаа гарах тоо.", "That is how many times it would occur."))),
             (f"${v}$ ба ${o}$ хоёр удаа гарсан. Моод нь зөвхөн ${v}$ байхын тулд ${v}$ дахин нэг удаа гарах ёстой.", f"${v}$ and ${o}$ both occur twice. For ${v}$ to be the only mode, it has to occur once more."), ("Одоо аль тоонууд хамгийн олон удаа гарсан байна вэ?", "Which numbers occur most often now?"), [f"{(*xs, v).count(v)} > {(*xs, v).count(o)}", eq(xs.count(v), xs.count(o))])


@E.kind("multi-step", 3, [((20, 25, 25, 30, 150), 0), ((3, 4, 5, 6, 32), 1), ((40, 50, 55, 60, 295), 2)])
def _(xs, i):
    v = mean(xs) - med(xs)
    st = pick(i, (f"Таван хүүхэд {lst(xs)} мянган төгрөг хуримтлуулжээ. Дундаж нь медианаас хэдэн мянган төгрөгөөр их вэ?", f"Five children have saved {lst(xs)} thousand tugriks. By how many thousand tugriks is the mean greater than the median?"), (f"Таван айл {lst(xs)} үхэртэй. Дундаж нь медианаас хэдээр их вэ?", f"Five families have {lst(xs)} cows. By how much is the mean greater than the median?"), (f"Дэлгүүрт таван цүнхний үнэ {lst(xs)} мянган төгрөг. Дундаж үнэ медианаас хэдэн мянган төгрөгөөр их вэ?", f"Five bags in a shop cost {lst(xs)} thousand tugriks. By how many thousand tugriks is the mean price greater than the median?"))
    return P(*st, m(v), ws((mean(xs), "one-step-short", ("Энэ нь дундаж.", "That is the mean.")), (med(xs), "one-step-short", ("Энэ нь медиан.", "That is the median.")), (mean(xs) + med(xs), "added-not-subtracted"), (max(xs) - min(xs), "range-instead"), (v + 1, "arith")),
             (f"Дундаж ${sum(xs)} \\div 5 = {n_(mean(xs))}$, медиан ${n_(med(xs))}$. ${n_(mean(xs))} - {n_(med(xs))} = {n_(v)}$. Нэг онцгой их утга дунджийг өсгөжээ.", f"The mean is ${sum(xs)} \\div 5 = {n_(mean(xs))}$ and the median is ${n_(med(xs))}$. ${n_(mean(xs))} - {n_(med(xs))} = {n_(v)}$. One very large value pulls the mean up."), ("Дундаж ба медианыг тус тусад нь олоорой.", "Find the mean and the median separately."), [eq(f"{add(xs)}/5 - {xs[2]}", v)])


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Далайц ба онцгой утга", "Range and outliers"),
          ("Далайц нь хамгийн их, хамгийн бага утгын зөрүү. Энэ нь нэг тоо.", "The range is the greatest value minus the least. It is one number."),
          ("Далайцаар тархалтыг хэмжих, онцгой утгын нөлөөг харах.", "Measure spread with the range and see what an outlier does."),
          ("Хамгийн их утгаас хамгийн багыг нь хасна. Бусдаасаа хол орших утгыг онцгой утга гэнэ.", "Take the least value from the greatest. A value far away from the rest is an outlier."))


@FF.kind("direct", 1, [((14, 9, 17, 21, 12), 0), ((250, 180, 320, 210), 1), ((3.5, 2.8, 4.2, 3.1), 2)])
def _(xs, i):
    xs = [Q(str(x)) for x in xs]
    v = max(xs) - min(xs)
    d = pick(i, ("Да Мя Лх Пү Ба".split(), "Mon Tue Wed Thu Fri".split()), ("Ном Дэвтэр Цүнх Хайрцаг".split(), "Book Notebook Bag Box".split()), ("Бат Ану Тулга Нараа".split(), "Bat Anu Tulga Naraa".split()))
    h = pick(i, (("Өдөр", "Day"), ("Температур, °C", "Temperature, °C")), (("Зүйл", "Item"), ("Жин, г", "Weight, g")), (("Нэр", "Name"), ("Харайлт, м", "Jump, m")))
    tb = [table([h[0][k], *d[k]], [[h[1][k], *[m(x) for x in xs]]]) for k in (0, 1)]
    st = pick(i, ("Таван өдрийн температурын далайц хэдэн градус вэ?", "What is the range of the temperatures in degrees?"), ("Эдгээр зүйлийн жингийн далайц хэдэн грамм вэ?", "What is the range of the weights in grams?"), ("Уртын харайлтын үр дүнгийн далайц хэдэн метр вэ?", "What is the range of the long jump results in metres?"))
    return P(st[0] + tb[0], st[1] + tb[1], m(v), ws((max(xs), "biggest"), (abs(xs[0] - xs[-1]), "wrong-choice", ("Эхний ба сүүлийн утгыг авчээ. Хамгийн их, хамгийн багыг хайна.", "The first and the last value were used. Look for the greatest and the least.")), (max(xs) + min(xs), "added-not-subtracted"), (min(xs), "smallest"), (v + 1, "arith")),
             (f"${n_(max(xs))} - {n_(min(xs))} = {n_(v)}$.",) * 2, ("Хамгийн их, хамгийн бага утгыг олоорой.", "Find the greatest and the least value."), [f"Eq(Max({', '.join(f'Rational({x.p},{x.q})' for x in xs)}) - Min({', '.join(f'Rational({x.p},{x.q})' for x in xs)}), Rational({v.p},{v.q}))"])


@FF.kind("reverse", 1, [(14, 9, "lo", 0), (25, 60, "hi", 1), (38, 145, "lo", 2)])
def _(r, k, w, i):
    v = k + r if w == "lo" else k - r
    st = pick(i, (f"Клубийн гишүүдийн насны далайц ${r}$ жил. Хамгийн залуу гишүүн ${k}$ настай бол хамгийн ахмад нь хэдэн настай вэ?", f"The range of the ages in a club is ${r}$ years. The youngest member is ${k}$ years old. How old is the oldest?"), (f"Сорилын онооны далайц ${r}$. Хамгийн өндөр оноо ${k}$ бол хамгийн бага оноо хэд вэ?", f"The range of some test scores is ${r}$. The highest score is ${k}$. What is the lowest score?"), (f"Багийн тоглогчдын өндрийн далайц ${r}$ см. Хамгийн намхан тоглогч ${k}$ см бол хамгийн өндөр нь хэдэн сантиметр вэ?", f"The range of the heights in a team is ${r}$ cm. The shortest player is ${k}$ cm tall. How many centimetres tall is the tallest?"))
    return P(*st, m(v), ws((2 * k - v if w == "lo" else k + r, "wrong-choice", ("Буруу зүг рүү тоолжээ.", "Counted in the wrong direction.")), (r, "range-instead"), (Q(k + r, 2), "arith"), (v + 1, "arith"), (v - 1, "arith")),
             (f"${k} {'+' if w == 'lo' else '-'} {r} = {v}$.",) * 2, ("Далайц нь хамгийн их, хамгийн бага утгын хоорондох зай.", "The range is the distance between the greatest and the least."), [eq(f"Abs({v} - {k})", r)])


@FF.kind("open", 3, [((5, 9, 12), 10), ((20, 26, 23), 8), ((7, 15, 11, 13), 12)])
def _(xs, r):
    lo, hi = min(xs), max(xs)
    a, b = hi - r, lo + r
    return P(f"{lst(xs)}, $x$ өгөгдлийн далайц ${r}$. $x$-ийн байж болох хоёр утгыг бичээрэй.", f"The range of {lst(xs)}, $x$ is ${r}$. Write the two possible values of $x$.", both(a, b),
             [(both(lo - r, hi + r) if lo - r > 0 else both(a, hi + r), "wrong-choice", ("Хамгийн их утгаас хасаж, хамгийн бага утгад нэмнэ.", "Subtract from the greatest value and add to the least.")), (both(a + 1, b + 1), "arith"), (both(r, b), "range-instead", (f"${r}$ нь далайц, $x$-ийн утга биш.", f"${r}$ is the range, not a value of $x$.")), (both(a, b - 1), "arith")],
             (f"$x$ хамгийн бага бол ${hi} - {r} = {a}$, хамгийн их бол ${lo} + {r} = {b}$.", f"If $x$ is the least, it is ${hi} - {r} = {a}$. If it is the greatest, it is ${lo} + {r} = {b}$."), ("$x$ хамгийн бага эсвэл хамгийн их утга байж болно.", "$x$ can be the least or the greatest value."), [f"Eq(Max({', '.join(map(str, xs))}, {t}) - Min({', '.join(map(str, xs))}, {t}), {r})" for t in (a, b)])


@FF.kind("figure", 3, [({2: 3, 3: 5, 4: 2, 11: 1}, 0), ({1: 1, 8: 3, 9: 4, 10: 2}, 1), ({4: 2, 5: 4, 7: 3, 13: 1}, 2)])
def _(c, i):
    vs = sorted(c)
    o = max(vs, key=lambda t: min(abs(t - u) for u in vs if u != t))
    r = [t for t in vs if t != o]
    R, S = vs[-1] - vs[0], r[-1] - r[0]
    v = R - S
    xl = pick(i, ("Ном", "Books"), ("Оноо", "Score"), ("Минут", "Minutes"))
    st = pick(i, ("сурагчдын уншсан номын тоог", "how many books some pupils read"), ("сурагчдын оноог", "the scores of some pupils"), ("сурагчид хэдэн минут хүлээснийг", "how many minutes some pupils waited"))
    return P(f"Цэгэн диаграммд {st[0]} үзүүлэв. Онцгой утгыг хасвал далайц хэдээр багасах вэ?", f"The dot plot shows {st[1]}. By how much does the range get smaller if the outlier is left out?", m(v),
             ws((R, "one-step-short", ("Энэ нь анхны далайц.", "That is the first range.")), (S, "one-step-short", ("Энэ нь шинэ далайц.", "That is the new range.")), (o, "wrong-choice", ("Энэ нь онцгой утга өөрөө.", "That is the outlier itself.")), (v + 1, "arith")),
             (f"Онцгой утга ${o}$. Анх ${vs[-1]} - {vs[0]} = {R}$, дараа нь ${r[-1]} - {r[0]} = {S}$. ${R} - {S} = {v}$.", f"The outlier is ${o}$. At first ${vs[-1]} - {vs[0]} = {R}$, then ${r[-1]} - {r[0]} = {S}$. ${R} - {S} = {v}$."), ("Бусдаасаа хол байгаа цэгийг олоорой.", "Find the dot that lies far from the others."), [eq(f"(Max({', '.join(map(str, vs))}) - Min({', '.join(map(str, vs))})) - (Max({', '.join(map(str, r))}) - Min({', '.join(map(str, r))}))", v)], fig=dots(c, (0, 14), xl))


@FF.kind("find-the-mistake", 2, [((9, 2, 6, 4, 7), "$2$-$9$", 0), ((15, 8, 11, 20, 10), None, 1), ((34, 28, 41, 30), "$28$-$41$", 2)])
def _(xs, bad, i):
    v = max(xs) - min(xs)
    f = abs(xs[0] - xs[-1])
    say = (f"{bad}", f"{bad}") if bad else (f"${xs[0]} - {xs[-1]} = {f}$",) * 2
    why = (f"Далайц нь нэг тоо: ${max(xs)} - {min(xs)} = {v}$.", f"A range is a single number: ${max(xs)} - {min(xs)} = {v}$.") if bad else (f"Эхний, сүүлийн утгыг авчээ. Хамгийн их, хамгийн багыг авна: ${max(xs)} - {min(xs)} = {v}$.", f"The first and the last value were used. Take the greatest and the least: ${max(xs)} - {min(xs)} = {v}$.")
    return P(f"Цэцэг {lst(xs)} тоонуудын далайцыг {say[0]} гэж бичжээ. Алдааг засаж, далайцыг зөв бичээрэй.", f"Tsetseg wrote the range of {lst(xs)} as {say[1]}. Correct the mistake and write the right range.", m(v),
             ws((max(xs), "biggest"), (max(xs) + min(xs), "added-not-subtracted"), (f if f != v and bad else v + 2, "arith"), (med(xs), "median-for-mean"), (v + 1, "arith")),
             why, ("Далайц хэдэн тоогоор бичигддэг вэ? Аль хоёр утгаас гардаг вэ?", "How many numbers is a range? Which two values does it come from?"), [eq(f"Max({', '.join(map(str, xs))}) - Min({', '.join(map(str, xs))})", v)])


@FF.kind("compare", 2, [((8, 9, 10, 11, 12), (2, 6, 10, 14, 18), 0), ((5, 20, 11, 24), (14, 16, 15, 15), 1), ((30, 32, 31, 35), (20, 44, 28, 36), 2)])
def _(p, q, i):
    a, b = max(p) - min(p), max(q) - min(q)
    assert mean(p) == mean(q)
    g = "K" if a < b else "L"
    o = "L" if g == "K" else "K"
    k = len(p)
    st = pick(i, ("$K$ ба $L$ тоглогчийн тоглолт бүрд авсан оноог хүснэгтэд үзүүлэв. Дундаж нь тэнцүү. Аль тоглогчийн оноо илүү тогтвортой вэ? Үсгийг нь бичээрэй.", "The table shows the points players $K$ and $L$ got in each game. Their means are equal. Whose points are steadier? Write the letter.", ("Тоглолт", "Game")), ("$K$ ба $L$ автобусыг хэдэн минут хүлээснийг хүснэгтэд үзүүлэв. Дундаж нь тэнцүү. Аль автобус илүү тогтвортой ирдэг вэ? Үсгийг нь бичээрэй.", "The table shows how many minutes people waited for buses $K$ and $L$. The means are equal. Which bus comes more regularly? Write the letter.", ("Өдөр", "Day")), ("$K$ ба $L$ машины өдөрт явсан километрийг хүснэгтэд үзүүлэв. Дундаж нь тэнцүү. Аль машины явсан зай илүү тогтвортой вэ? Үсгийг нь бичээрэй.", "The table shows how many kilometres cars $K$ and $L$ went each day. The means are equal. Which car's distance is steadier? Write the letter.", ("Өдөр", "Day")))
    t = [table([st[2][j], *[f"${x+1}$" for x in range(k)]], [["$K$", *[m(x) for x in p]], ["$L$", *[m(x) for x in q]]]) for j in (0, 1)]
    return P(st[0] + t[0], st[1] + t[1], f"${g}$", [(f"${o}$", "wrong-choice", ("Далайц нь их тул илүү тархсан.", "Its range is larger, so it is more spread out.")), (("адилхан", "they are the same"), "wrong-choice", ("Дундаж нь тэнцүү ч далайц нь өөр.", "The means are equal but the ranges are not.")), (("тогтоох боломжгүй", "it cannot be decided"), "wrong-choice", ("Далайцыг нь жишээрэй.", "Compare the ranges."))],
             (f"$K$: ${max(p)} - {min(p)} = {a}$. $L$: ${max(q)} - {min(q)} = {b}$. Далайц бага нь илүү тогтвортой.", f"$K$: ${max(p)} - {min(p)} = {a}$. $L$: ${max(q)} - {min(q)} = {b}$. The smaller range is the steadier one."), ("Хоёр далайцыг олоорой.", "Find the two ranges."), [eq(f"{add(p)}/{k}", mean(q)), f"{min(a, b)} < {max(a, b)}", eq(f"{max(p)} - {min(p)}", a), eq(f"{max(q)} - {min(q)}", b)])


@FF.kind("explain", 3, [((4, 6, 7, 9, 14), 14, 24), ((10, 12, 15, 18, 20), 20, 45), ((3, 5, 8, 8, 11), 11, 41)])
def _(xs, a, b):
    ys = [b if x == a else x for x in xs]
    f = lambda z: max(z) - min(z)
    assert med(xs) == med(ys) and mean(xs) != mean(ys) and f(xs) != f(ys)
    return P(f"{lst(xs)} өгөгдлийн хамгийн их утга болох ${a}$ тоог ${b}$ болгож өөрчлөв. Дундаж, медиан, далайц гурвын аль нь өөрчлөгдөхгүй вэ?", f"In the data {lst(xs)} the greatest value ${a}$ is changed to ${b}$. Which of the mean, the median and the range stays the same?", ("медиан", "the median"),
             [(("дундаж", "the mean"), "wrong-choice", ("Нийлбэр ихэссэн тул дундаж ихэснэ.", "The total grows, so the mean grows.")), (("далайц", "the range"), "wrong-choice", ("Хамгийн их утга ихэссэн тул далайц ихэснэ.", "The greatest value grows, so the range grows.")), (("бүгд өөрчлөгдөнө", "they all change"), "wrong-choice", ("Голын утга хэвээр байна.", "The middle value is still the same."))],
             (f"Дундаж ${n_(mean(xs))}$ байснаа ${n_(mean(ys))}$, далайц ${f(xs)}$ байснаа ${f(ys)}$ болов. Голын утга ${n_(med(xs))}$ хэвээр.", f"The mean goes from ${n_(mean(xs))}$ to ${n_(mean(ys))}$ and the range from ${f(xs)}$ to ${f(ys)}$. The middle value is still ${n_(med(xs))}$."), ("Гурвууланг нь өөрчлөлтийн өмнө, дараа нь бодож үзээрэй.", "Work out all three before and after the change."), [f"Ne({add(xs)}, {add(ys)})", f"Ne({f(xs)}, {f(ys)})", eq(sorted(ys)[2], sorted(xs)[2])])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Гистограмм", "Histograms"),
         ("Багана бүр нэг интервал. Баганын өндөр тэр интервалд хэдэн утга орсныг заана. " + EDGE[0], "Every bar is one interval. Its height tells how many values fall in it. " + EDGE[1]),
         ("Гистограммыг унших, дутуу баганыг олох, юу мэдэж болох, болохгүйг хэлэх.", "Read a histogram, find a missing bar and say what can and cannot be known from it."),
         ("Хэвтээ тэнхлэгээс интервалыг, босоо тэнхлэгээс тоог нь уншина.", "Read the interval on the horizontal axis and the number on the vertical axis."))

HX = [("Минут", "Minutes"), ("Оноо", "Score"), ("Нас", "Age"), ("Өндөр, м", "Height, m"), ("Минут", "Minutes")]


def hst(i):
    return pick(i, ("Гистограммд сурагчид сургуульдаа хэдэн минутад ирдгийг үзүүлэв.", "The histogram shows how many minutes some pupils take to get to school."), ("Гистограммд сурагчдын шалгалтын оноог үзүүлэв.", "The histogram shows the test scores of some pupils."), ("Гистограммд тэмцээнд оролцогчдын насыг үзүүлэв.", "The histogram shows the ages of the people in a competition."), ("Гистограммд цэцэрлэгт хүрээлэнгийн моддын өндрийг үзүүлэв.", "The histogram shows the heights of the trees in a park."), ("Гистограммд хүмүүс эмчийн үзлэгт хэдэн минут хүлээснийг үзүүлэв.", "The histogram shows how many minutes some people waited to see a doctor."))


HY = [PU, PU, ("Хүний тоо", "People"), ("Модны тоо", "Trees"), ("Хүний тоо", "People")]
WHO = [("сурагч", "pupils"), ("сурагч", "pupils"), ("хүн", "people"), ("мод", "trees"), ("хүн", "people")]


@G.kind("figure", 1, [((0, 10), (4, 8, 6, 2), 1, 0), ((50, 10), (3, 5, 9, 7, 4), 3, 1), ((10, 5), (6, 10, 4, 3), 2, 2)])
def _(g, c, k, i):
    a = g[0] + k * g[1]
    return P(f"{hst(i)[0]} ${a}$-${a+g[1]}$ интервалд хэдэн {WHO[i][0]} байна вэ?", f"{hst(i)[1]} How many {WHO[i][1]} are in the interval ${a}$-${a+g[1]}$?", m(c[k]),
             ws((c[k - 1], "wrong-bar"), (c[k + 1], "wrong-bar"), (sum(c), "wrong-choice", ("Энэ нь бүх баганын нийлбэр.", "That is the sum of all the bars.")), (sum(c[:k + 1]), "wrong-choice", ("Өмнөх баганыг оруулж нэмжээ.", "The earlier bars were added too."))),
             (f"${a}$ ба ${a+g[1]}$ хоёрын хоорондох баганын өндөр ${c[k]}$.", f"The bar between ${a}$ and ${a+g[1]}$ has height ${c[k]}$."), ("Хэвтээ тэнхлэг дээр интервалыг олоорой.", "Find the interval on the horizontal axis."), [eq(f"{sum(c)} - {add([x for j, x in enumerate(c) if j != k])}", c[k])], fig=hist(*g, c, HX[i], HY[i]))


@G.kind("figure", 2, [((40, 10), (2, 4, 6, 8, 5, 3), 4, 1), ((10, 5), (7, 8, 5, 4, 2), 1, 2), ((0, 10), (5, 9, 7, 3, 1), 2, 0)])
def _(g, c, k, i):
    a = g[0] + k * g[1]
    v = sum(c[k:])
    q = pick(i, (f"Хэдэн сурагч ${a}$ ба түүнээс олон минутад ирдэг вэ?", f"How many pupils take ${a}$ minutes or more?"), (f"Хэдэн сурагч ${a}$ ба түүнээс дээш оноо авсан бэ?", f"How many pupils scored ${a}$ or more?"), (f"${a}$ ба түүнээс дээш настай хэдэн хүн оролцсон бэ?", f"How many people aged ${a}$ or over took part?"))
    return P(f"{hst(i)[0]} {q[0]}", f"{hst(i)[1]} {q[1]}", m(v),
             ws((v - c[k], "part-missed", (f"${a}$ тооноос эхэлсэн багана ч орно.", f"The bar that starts at ${a}$ is included.")), (c[k], "part-missed", ("Зөвхөн нэг баганыг авчээ.", "Only one bar was taken.")), (sum(c) - v, "wrong-choice", ("Энэ нь бусад хүний тоо.", "That is the number of the others.")), (sum(c), "wrong-choice", ("Бүх баганыг нэмжээ.", "All the bars were added.")), (v + 1, "arith")),
             (f"${' + '.join(map(str, c[k:]))} = {v}$.",) * 2, (f"${a}$ тооноос баруун тийш байгаа бүх баганыг нэмээрэй.", f"Add all the bars to the right of ${a}$."), [eq(f"{sum(c)} - {add(c[:k])}", v)], fig=hist(*g, c, HX[i], HY[i]))


@G.kind("reverse", 2, [((10, 10), (9, 5, 3, 4), 1, 2), ((0, 10), (3, 8, 6, 5, 2), 2, 4), ((0, 5), (4, 6, 9, 7, 4), 3, 3)])
def _(g, c, k, i):
    a, n = g[0] + k * g[1], sum(c)
    return P(f"{hst(i)[0]} Нийт ${n}$ {WHO[i][0]} байсан. ${a}$-${a+g[1]}$ интервалын баганыг зурахаа мартжээ. Баганын өндөр хэд байх ёстой вэ?", f"{hst(i)[1]} There are ${n}$ {WHO[i][1]} in all. The bar for the interval ${a}$-${a+g[1]}$ was forgotten. How high should it be?", m(c[k]),
             ws((n - c[k], "one-step-short", ("Энэ нь зурсан багануудын нийлбэр.", "That is the sum of the bars that are drawn.")), (0, "wrong-choice", ("Багана дутуу зурагдсан, утга байгаагүй гэсэн үг биш.", "The bar was forgotten. That does not mean there were no values.")), (c[k] + 1, "arith"), (c[k - 1], "wrong-bar"), (c[k] + c[0], "part-missed")),
             (f"Зурсан багануудын нийлбэр ${' + '.join(str(x) for j, x in enumerate(c) if j != k)} = {n-c[k]}$. ${n} - {n-c[k]} = {c[k]}$.", f"The bars that are drawn add up to ${' + '.join(str(x) for j, x in enumerate(c) if j != k)} = {n-c[k]}$. ${n} - {n-c[k]} = {c[k]}$."), ("Бүх баганын өндрийн нийлбэр хэд байх ёстой вэ?", "What should all the heights add up to?"), [eq(f"{n} - {add([x for j, x in enumerate(c) if j != k])}", c[k])], fig=hist(*g, c, HX[i], HY[i], skip=k))


@G.kind("figure", 3, [((0, 10), (4, 7, 6, 3), 1, 15, 0), ((50, 10), (2, 5, 8, 6), 2, 74, 1), ((10, 5), (3, 6, 9, 4), 3, 28, 2)])
def _(g, c, k, x, i):
    a = g[0] + k * g[1]
    u = pick(i, (f"яг ${x}$ минутад ирдэг", f"take exactly ${x}$ minutes"), (f"яг ${x}$ оноо авсан", f"scored exactly ${x}$"), (f"яг ${x}$ настай", f"are exactly ${x}$ years old"))
    return P(f"{hst(i)[0]} Хамгийн ихдээ хэдэн {WHO[i][0]} {u[0]} байж болох вэ?", f"{hst(i)[1]} What is the greatest possible number of {WHO[i][1]} who {u[1]}?", m(c[k]),
             ws((0, "wrong-choice", (f"${x}$ утга ${a}$-${a+g[1]}$ интервалд орно. Тэнд ${c[k]}$ {WHO[i][0]} байна.", f"${x}$ lies in the interval ${a}$-${a+g[1]}$, where there are ${c[k]}$ {WHO[i][1]}.")), (1, "wrong-choice", ("Хэд хэдэн хүн ижил утгатай байж болно.", "Several people can have the same value.")), (c[k - 1], "wrong-bar"), (sum(c), "wrong-choice", ("Бусад интервалд байгаа хүмүүс ийм утгатай байж чадахгүй.", "People in the other intervals cannot have this value."))),
             (f"${x}$ нь ${a}$-${a+g[1]}$ интервалд орно, тэнд ${c[k]}$ {WHO[i][0]}. Яг хэд нь ${x}$ гэдгийг гистограмм хэлэхгүй ч үүнээс олон байж чадахгүй.", f"${x}$ is in the interval ${a}$-${a+g[1]}$, which holds ${c[k]}$ {WHO[i][1]}. The histogram does not tell how many of them are exactly ${x}$, but it cannot be more than that."), (f"${x}$ аль интервалд орох вэ?", f"Which interval does ${x}$ belong to?"), [f"{a} <= {x}", f"{x} < {a+g[1]}", eq(f"{sum(c)} - {add([y for j, y in enumerate(c) if j != k])}", c[k])], fig=hist(*g, c, HX[i], HY[i]))


@G.kind("multi-step", 2, [((0, 5), (3, 4, 6, 5, 2, 1), 1, 3), ((40, 10), (1, 3, 5, 7, 6, 2), 2, 1), ((0, 10), (4, 8, 7, 3), 0, 4)])
def _(g, c, k, i):
    w = 2 * g[1]
    a = g[0] + k * w
    v = c[2 * k] + c[2 * k + 1]
    return P(f"{hst(i)[0]} Гистограммыг ${w}$ өргөнтэй интервалаар дахин зурав. ${a}$-${a+w}$ интервалын баганын өндөр хэд байх вэ?", f"{hst(i)[1]} It is drawn again with intervals of width ${w}$. How high is the bar for ${a}$-${a+w}$?", m(v),
             ws((c[2 * k], "part-missed", ("Хоёр багана нийлнэ.", "Two bars are joined.")), (c[2 * k + 1], "part-missed", ("Хоёр багана нийлнэ.", "Two bars are joined.")), (Q(v, 2), "wrong-choice", ("Тоонуудыг дундажлахгүй, нэмнэ.", "Add the numbers, do not take their mean.")), (v + 1, "arith"), (max(c[2 * k], c[2 * k + 1]) + 2, "arith")),
             (f"Хуучин хоёр багана нийлнэ: ${c[2*k]} + {c[2*k+1]} = {v}$.", f"Two old bars are joined: ${c[2*k]} + {c[2*k+1]} = {v}$."), (f"${a}$-${a+w}$ дотор хуучин хэдэн багана байна вэ?", f"How many of the old bars lie in ${a}$-${a+w}$?"), [eq(f"{sum(c)} - {add([x for j, x in enumerate(c) if j not in (2 * k, 2 * k + 1)])}", v)], fig=hist(*g, c, HX[i], HY[i]))


@G.kind("figure", 3, [((0, 10), (3, 5, 9, 4), 4), ((0, 5), (6, 8, 4, 2, 1), 3), ((10, 5), (2, 3, 4, 10, 6), 2)])
def _(g, c, i):
    n = sum(c)
    h = n // 2 + 1
    assert n % 2
    t, k = 0, 0
    while t + c[k] < h:
        t += c[k]
        k += 1
    o = lambda j: f"${g[0] + j*g[1]}$-${g[0] + (j+1)*g[1]}$"
    near = [j for j in range(len(c)) if j != k]
    near.sort(key=lambda j: abs(j - k))
    mid = (len(c) - 1) // 2
    return P(f"{hst(i)[0]} Нийт ${n}$ {WHO[i][0]}. Медиан аль интервалд байх вэ?", f"{hst(i)[1]} There are ${n}$ {WHO[i][1]}. In which interval is the median?", o(k),
             [(o(j), "wrong-bar", ("Багануудыг биш, утгуудыг тоолж голыг олно.", "Count the values, not the bars, to find the middle.") if j == mid else ("Баганын өндрүүдийг зүүнээс нь нэмээд дахин шалгаарай.", "Add the heights from the left and check again.")) for j in near],
             (f"Голынх нь {nth(h)} утга. " + (f"Өмнөх {'багануудад' if k > 1 else 'баганад'} ${t}$ утга, " if t else "") + f"{o(k)} интервалыг оролцуулаад ${t + c[k]}$ утга багтана.", f"The middle one is value number ${h}$. " + (f"The bars before hold ${t}$ values, and " if t else "") + f"up to and including {o(k)} there are ${t + c[k]}$."), (f"${n}$ утгын голынх нь хэд дэх вэ?", f"Which position is the middle of ${n}$ values?"), [f"{t} < {h}", f"{add(c[:k + 1])} >= {h}", eq(f"2*{h} - 1", n)], fig=hist(*g, c, HX[i], HY[i]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Хүснэгт, диаграммаас хэрэгтэй тоогоо уншаад, тохирох хэмжүүрийг ашиглаарай.", "Read the numbers you need from the table or chart and use the measure that fits."),
         ("Дундаж, медиан, моод, далайцыг хослуулан хэрэглэх.", "Use mean, median, mode and range together."),
         ("Эхлээд юуг асуусныг тодруулна. Дараа нь утгын тоо ба нийлбэрийг бичнэ.", "Make clear what is asked. Then write down the number of values and their total."))


@H.kind("compare", 2, [((1, 2, 3, 4), (4, 3, 2, 1), (1, 2, 3, 4), 0), ((0, 1, 2, 3), (2, 4, 2, 2), (1, 1, 5, 3), 1), ((5, 6, 7, 8), (3, 3, 2, 2), (1, 2, 3, 4), 2)])
def _(xs, f, g, i):
    a, b = (Q(sum(x * y for x, y in zip(xs, t)), sum(t)) for t in (f, g))
    v = b - a
    st = pick(i, ("Хүснэгтэд хоёр ангийн сурагчид хэдэн ном уншсаныг үзүүлэв. $L$ ангийн дундаж $K$ ангийнхаас хэдээр их вэ?", "The table shows how many books the pupils of two classes read. By how much is the mean of class $L$ greater than the mean of class $K$?", ("Ном", "Books")), ("Хүснэгтэд хоёр багийн тоглолт бүрд оруулсан гоолыг үзүүлэв. $L$ багийн дундаж $K$ багийнхаас хэдээр их вэ?", "The table shows how many goals two teams scored in their games. By how much is the mean of team $L$ greater than the mean of team $K$?", ("Гоол", "Goals")), ("Хүснэгтэд хоёр ангийн сурагчдын унтсан цагийг үзүүлэв. $L$ ангийн дундаж $K$ ангийнхаас хэдэн цагаар их вэ?", "The table shows how many hours the pupils of two classes slept. By how many hours is the mean of class $L$ greater than the mean of class $K$?", ("Цаг", "Hours")))
    r = pick(i, ("$K$ сурагч", "$K$ pupils", "$L$ сурагч", "$L$ pupils"), ("$K$ тоглолт", "$K$ games", "$L$ тоглолт", "$L$ games"), ("$K$ сурагч", "$K$ pupils", "$L$ сурагч", "$L$ pupils"))
    who = pick(i, "ангийн", "багийн", "ангийн")
    t = [table([st[2][j], *[f"${x}$" for x in xs]], [[r[j], *[f"${y}$" for y in f]], [r[2 + j], *[f"${y}$" for y in g]]]) for j in (0, 1)]
    e = lambda q: " + ".join(f"{x} \\cdot {y}" for x, y in zip(xs, q))
    S, T = sum(x * y for x, y in zip(xs, f)), sum(x * y for x, y in zip(xs, g))
    return P(st[0] + t[0], st[1] + t[1], m(v), ws((0, "no-counts"), (T - S, "not-divided"), (b, "one-step-short", (f"Энэ нь зөвхөн $L$ {who} дундаж.", "That is the mean of $L$ only.")), (a, "one-step-short", (f"Энэ нь зөвхөн $K$ {who} дундаж.", "That is the mean of $K$ only.")), (v + 1, "arith")),
             (f"$K$: $({e(f)}) \\div {sum(f)} = {n_(a)}$. $L$: $({e(g)}) \\div {sum(g)} = {n_(b)}$. Зөрүү ${n_(v)}$.", f"$K$: $({e(f)}) \\div {sum(f)} = {n_(a)}$. $L$: $({e(g)}) \\div {sum(g)} = {n_(b)}$. The difference is ${n_(v)}$."), ("Мөр бүрийн нийт утгыг тоолоорой.", "Count how many values each row has."), [eq("(" + "+".join(f"{x}*{y}" for x, y in zip(xs, g)) + f")/{sum(g)} - (" + "+".join(f"{x}*{y}" for x, y in zip(xs, f)) + f")/{sum(f)}", v)])


@H.kind("find-the-mistake", 2, [((1, 2, 3, 6), (5, 2, 2, 1), 0), ((2, 4, 5, 9), (4, 3, 2, 1), 1), ((0, 1, 3, 8), (2, 4, 2, 2), 2)])
def _(xs, fs, i):
    w, S, n = mean(xs), sum(a * b for a, b in zip(xs, fs)), sum(fs)
    v = Q(S, n)
    st = pick(i, ("Хүснэгтэд сурагчид номын санд хэдэн удаа очсоныг үзүүлэв.", "The table shows how many times some pupils went to the library.", ("Удаа", "Times")), ("Хүснэгтэд сурагчид хэдэн шүлэг цээжилснийг үзүүлэв.", "The table shows how many poems some pupils know by heart.", ("Шүлэг", "Poems")), ("Хүснэгтэд сурагчид хэдэн захидал бичсэнийг үзүүлэв.", "The table shows how many letters some pupils wrote.", ("Захидал", "Letters")))
    t = freq([st[2], PU], xs, fs)
    say = f"$({plus(xs)}) \\div 4 = {n_(w)}$"
    ex = " + ".join(f"{a} \\cdot {b}" for a, b in zip(xs, fs))
    return P(f"{st[0]} Гансүх дунджийг {say} гэж олов. Алдааг засаж, зөв дунджийг бичээрэй." + t[0], f"{st[1]} Gansukh found the mean as {say}. Correct the mistake and write the right mean." + t[1], m(v),
             ws((Q(S, 4), "divided-wrong", ("Баганын тоонд биш, сурагчдын тоонд хуваана.", "Divide by the number of pupils, not of columns.")), (S, "not-divided"), (Q(n, 4), "height-for-value", ("Энэ нь давтамжуудын дундаж.", "That is the mean of the frequencies.")), (v + 1, "arith")),
             (f"Давтамжийг орхижээ. ${ex} = {S}$, нийт ${n}$ сурагч: ${S} \\div {n} = {n_(v)}$.", f"The frequencies were left out. ${ex} = {S}$ and there are ${n}$ pupils: ${S} \\div {n} = {n_(v)}$."), ("Хэдэн сурагч байна вэ?", "How many pupils are there?"), [eq("(" + "+".join(f"{a}*{b}" for a, b in zip(xs, fs)) + f")/{add(fs)}", v), eq(f"{add(xs)}/4", w)])


@H.kind("figure", 2, [((12, 15, 11, 18, 14), 0), ((6, 9, 4, 8, 8), 1), ((20, 26, 24, 19, 21), 2)])
def _(v, i):
    a = mean(v)
    k = sum(bool(x > a) for x in v)
    D_ = [("Да", "Mon"), ("Мя", "Tue"), ("Лх", "Wed"), ("Пү", "Thu"), ("Ба", "Fri")]
    st = pick(i, ("Графикт таван өдрийн үдийн температурыг үзүүлэв. Хэдэн өдөр дунджаас дулаан байсан бэ?", "The graph shows the temperature at noon on five days. How many days were warmer than the mean?", ("°C", "°C")), ("Графикт Номин өдөр бүр хэдэн хуудас ном уншсаныг үзүүлэв. Хэдэн өдөр дунджаас олон хуудас уншсан бэ?", "The graph shows how many pages Nomin read each day. On how many days did she read more than the mean?", ("хуудас", "pages")), ("Графикт дэлгүүр өдөр бүр хэдэн талх зарсныг үзүүлэв. Хэдэн өдөр дунджаас олон талх зарсан бэ?", "The graph shows how many loaves a shop sold each day. On how many days did it sell more than the mean?", ("талх", "loaves")))
    fig = tuple({"mode": "lineGraph", "lineGraph": {"points": [{"label": d[j], "value": x} for d, x in zip(D_, v)], "step": 5 if max(v) > 10 else 2, "unit": st[2][j]}} for j in (0, 1))
    return P(st[0], st[1], m(k), ws((5 - k, "wrong-choice", ("Дунджаас их өдрүүдийг тоолно.", "Count the days above the mean.")), (a, "one-step-short", ("Энэ нь дундаж. Одоо түүнээс их өдрүүдийг тоолно.", "That is the mean. Now count the days above it.")), (5, "wrong-choice", ("Бүх утга дунджаас их байж болохгүй.", "Not every value can be above the mean.")), (k + 1, "arith"), (1, "wrong-choice")),
             (f"Дундаж $({plus(v)}) \\div 5 = {n_(a)}$. Үүнээс их нь {lst([x for x in v if x > a])}, нийт ${k}$ өдөр.", f"The mean is $({plus(v)}) \\div 5 = {n_(a)}$. Above it are {lst([x for x in v if x > a])}, so ${k}$ days."), ("Эхлээд дунджийг олоорой.", "Find the mean first."), [eq(f"{add(v)}/5", a), eq("+".join(f"Piecewise((1, {x} > {n_(a)}), (0, True))" for x in v), k)], fig=fig)


@H.kind("explain", 3, [((2, 3, 7), 0), ((4, 4, 10), 1), ((5, 6, 7), 2)])
def _(xs, i):
    a = mean(xs)
    st = pick(i, (f"Марал «Дундаж нь өгөгдлийн аль нэг тоо байх ёстой» гэв. {lst(xs)} тоонуудаар шалгаарай. Тэр зөв үү? Шалтгааныг бичээрэй.", f"Maral says, “The mean has to be one of the numbers in the data.” Test it with {lst(xs)}. Is she right? Give the reason."), (f"Марал «Өгөгдлийн яг хагас нь дунджаас их байдаг» гэв. {lst(xs)} тоонуудаар шалгаарай. Тэр зөв үү? Шалтгааныг бичээрэй.", f"Maral says, “Exactly half of the data is always above the mean.” Test it with {lst(xs)}. Is she right? Give the reason."), (f"Марал «Дундаж ба медиан тэнцүү байж болно» гэв. {lst(xs)} тоонуудаар шалгаарай. Тэр зөв үү? Шалтгааныг бичээрэй.", f"Maral says, “The mean and the median can be equal.” Test it with {lst(xs)}. Is she right? Give the reason."))
    s = n_(a)
    if i == 0:
        ans, w = (f"Үгүй, дундаж нь ${s}$", f"No, the mean is ${s}$"), [((f"Тийм, дундаж нь ${xs[1]}$", f"Yes, the mean is ${xs[1]}$"), "median-for-mean"), ((f"Тийм, дундаж нь ${xs[2]}$", f"Yes, the mean is ${xs[2]}$"), "biggest"), (("Тийм, үргэлж тийм байдаг", "Yes, it is always so"), "wrong-reason")]
        why = (f"$({plus(xs)}) \\div 3 = {s}$. ${s}$ өгөгдөлд байхгүй.", f"$({plus(xs)}) \\div 3 = {s}$, and ${s}$ is not in the data.")
        chk = [eq(f"{add(xs)}/3", a)] + [f"Ne({x}, {s})" for x in xs]
    elif i == 1:
        ans, w = (f"Үгүй, зөвхөн ${xs[2]}$ нь их", f"No, only ${xs[2]}$ is above it"), [((f"Тийм, дундаж нь ${xs[1]}$", f"Yes, the mean is ${xs[1]}$"), "median-for-mean"), (("Тийм, дундаж голд нь байдаг", "Yes, the mean is in the middle"), "wrong-reason", ("Голд нь байдаг нь медиан.", "The one in the middle is the median.")), (("Тийм, үргэлж тийм байдаг", "Yes, it is always so"), "wrong-reason")]
        why = (f"Дундаж $({plus(xs)}) \\div 3 = {s}$. Гурван тооны зөвхөн нэг нь үүнээс их.", f"The mean is $({plus(xs)}) \\div 3 = {s}$. Only one of the three numbers is above it.")
        chk = [eq(f"{add(xs)}/3", a), f"{xs[1]} < {s}", f"{xs[2]} > {s}"]
    else:
        ans, w = (f"Тийм, хоёулаа ${s}$", f"Yes, both are ${s}$"), [((f"Үгүй, дундаж нь ${xs[0]}$", f"No, the mean is ${xs[0]}$"), "arith"), ((f"Үгүй, медиан нь ${xs[2]}$", f"No, the median is ${xs[2]}$"), "biggest"), (("Үгүй, үргэлж өөр байдаг", "No, they always differ"), "wrong-reason")]
        why = (f"Дундаж $({plus(xs)}) \\div 3 = {s}$, медиан ч ${s}$.", f"The mean is $({plus(xs)}) \\div 3 = {s}$ and the median is ${s}$ too.")
        chk = [eq(f"{add(xs)}/3", xs[1])]
    return P(*st, ans, w, why, ("Дундаж, медиан хоёрыг тус тусад нь олоод харьцуулаарай.", "Find the mean and the median separately and compare them.") if i == 2 else ("Дунджийг бодоод, өгөгдөлтэй нь харьцуулаарай.", "Work out the mean and compare it with the data."), chk)


@H.kind("reverse", 3, [(4, 3, 4, 0), (5, 80, 82, 1), (3, 15, 17, 2)])
def _(n, a, b, i):
    v = b * (n + 1) - a * n
    st = pick(i, (f"Баг эхний ${n}$ тоглолтод дунджаар ${a}$ гоол оруулжээ. Дараагийн тоглолтод хэдэн гоол оруулбал дундаж нь ${b}$ болох вэ?", f"In its first ${n}$ games a team scored a mean of ${a}$ goals. How many goals in the next game make the mean ${b}$?"), (f"Оюукагийн эхний ${n}$ сорилын дундаж оноо ${a}$. Дараагийн сорилд хэдэн оноо авбал дундаж нь ${b}$ болох вэ?", f"The mean of Oyuka's first ${n}$ tests is ${a}$. What score on the next test makes her mean ${b}$?"), (f"Ганаа ${n}$ өдөр дунджаар ${a}$ хуудас уншжээ. Маргааш хэдэн хуудас уншвал дундаж нь ${b}$ болох вэ?", f"Ganaa read a mean of ${a}$ pages on ${n}$ days. How many pages tomorrow make his mean ${b}$?"))
    return P(*st, m(v), ws((b, "wrong-choice", ("Энэ нь хүрэлцэхгүй. Өмнөх утгууд дунджийг доош татна.", "That is not enough. The earlier values keep the mean lower.")), (2 * b - a, "means-averaged", (f"Өмнөх ${n}$ утгыг нэг мэт тоолжээ.", f"The ${n}$ earlier values were counted as one.")), (b * (n + 1), "one-step-short", ("Энэ нь хэрэгтэй бүх нийлбэр.", "That is the whole total that is needed.")), (v + 1, "arith")),
             (f"Нийлбэр ${b} \\cdot {n+1} = {b*(n+1)}$ байх ёстой, одоо ${a} \\cdot {n} = {a*n}$. ${b*(n+1)} - {a*n} = {v}$.", f"The total has to be ${b} \\cdot {n+1} = {b*(n+1)}$ and it is ${a} \\cdot {n} = {a*n}$ now. ${b*(n+1)} - {a*n} = {v}$."), ("Дунджийн оронд нийлбэрээр бодоорой.", "Work with totals instead of means."), [eq(f"({a}*{n} + {v})/({n}+1)", b)])


@H.kind("figure", 2, [((8, 12, 4, 16), 4, 0), ((15, 5, 20, 20), 5, 1), ((6, 12, 10, 4), 2, 2)])
def _(v, key, i):
    L = pick(i, (("Да", "Mon"), ("Мя", "Tue"), ("Лх", "Wed"), ("Пү", "Thu")), (("6а", "6A"), ("6б", "6B"), ("6в", "6C"), ("6г", "6D")), (("Бат", "Bat"), ("Ану", "Anu"), ("Сараа", "Saraa"), ("Тулга", "Tulga")))
    a = mean(v)
    st = pick(i, (f"Нэг тойрог ${key}$ номыг заана. Номын сангаас өдөрт дунджаар хэдэн ном зээлсэн бэ?", f"One circle stands for ${key}$ borrowed books. What is the mean number of books borrowed a day?"), (f"Нэг тойрог тарьсан ${key}$ модыг заана. Нэг анги дунджаар хэдэн мод тарьсан бэ?", f"One circle stands for ${key}$ planted trees. What is the mean number of trees planted by a class?"), (f"Нэг тойрог ${key}$ дууг заана. Нэг хүүхэд дунджаар хэдэн дуу мэддэг вэ?", f"One circle stands for ${key}$ songs. What is the mean number of songs a child knows?"))
    fig = tuple({"mode": "pictograph", "pictograph": {"rows": [{"label": l[j], "value": x} for l, x in zip(L, v)], "key": key}} for j in (0, 1))
    return P(*st, m(a), ws((Q(sum(v), key * 4), "one-step-short", (f"Энэ нь тойргийн дундаж тоо. Нэг тойрог нь ${key}$ гэсэн үг.", f"That is the mean number of circles. One circle stands for ${key}$.")), (sum(v), "not-divided"), (max(v) - min(v), "range-instead"), (a + 1, "arith"), (a + key, "arith")),
             (f"${plus(v)} = {sum(v)}$, ${sum(v)} \\div 4 = {n_(a)}$.",) * 2, ("Мөр бүр хэдийг зааж байгааг эхлээд олоорой.", "Find what each row stands for first."), [eq(f"{add(v)}/4", a)], fig=fig)


@H.kind("explain", 3, [(0, (8, 9, 9, 10, 64)), (1, (11, 12, 12, 13, 72)), (2, (30, 32, 34, 34, 170))])
def _(i, xs):
    st = pick(i, (f"Таван айл {lst(xs)} хоньтой. Ердийн айл хэдэн хоньтойг дундаж, медиан хоёрын аль нь илүү сайн харуулах вэ? Шалтгааныг бичээрэй.", f"Five families have {lst(xs)} sheep. Which shows better how many sheep a typical family has, the mean or the median? Give the reason."), (f"Гэрт байгаа таван хүний нас {lst(xs)}. Тэнд байгаа ердийн хүний насыг дундаж, медиан хоёрын аль нь илүү сайн харуулах вэ? Шалтгааныг бичээрэй.", f"Five people in a ger are {lst(xs)} years old. Which shows better the age of a typical person there, the mean or the median? Give the reason."), (f"Таван тоглоом {lst(xs)} мянган төгрөгийн үнэтэй. Ердийн үнийг дундаж, медиан хоёрын аль нь илүү сайн харуулах вэ? Шалтгааныг бичээрэй.", f"Five toys cost {lst(xs)} thousand tugriks. Which shows better a typical price, the mean or the median? Give the reason."))
    a, d = mean(xs), med(xs)
    return P(*st, (f"медиан, ${xs[-1]}$ дунджийг өсгөсөн", f"the median, because ${xs[-1]}$ pulls the mean up"), [(("дундаж, бүх утгыг ашигладаг", "the mean, because it uses every value"), "wrong-choice", ("Бүх утгыг ашигладаг учраас онцгой утгад татагддаг.", "It uses every value, so the outlier pulls it up.")), (("дундаж, үргэлж хамгийн зөв", "the mean, because it is always best"), "wrong-choice", ("Онцгой утгатай үед тийм биш.", "Not when there is an outlier.")), (("аль нь ч болно, хоёулаа тэнцүү", "either one, because they are equal"), "arith", (f"Дундаж ${n_(a)}$, медиан ${n_(d)}$.", f"The mean is ${n_(a)}$ and the median is ${n_(d)}$."))],
             (f"Дундаж ${n_(a)}$, медиан ${n_(d)}$. Таван утгын дөрөв нь ${n_(d)}$ орчим, дунджид ойр утга нэг ч алга.", f"The mean is ${n_(a)}$ and the median is ${n_(d)}$. Four of the five are near ${n_(d)}$ and none is near the mean."), ("Хоёуланг нь бодоод өгөгдөлтэй харьцуулаарай.", "Work out both and compare them with the data."), [eq(f"{add(xs)}/5", a), f"{xs[3]} < {n_(a)}", f"{n_(a)} < {xs[4]}"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Яарах хэрэггүй. Тоонуудыг нэг нэгээр нь тавьж үзээрэй.", "Take your time. Put the numbers in place one by one."),
         ("Хэд хэдэн хэмжүүрээс өгөгдлийг өөрийг нь сэргээх.", "Rebuild the data itself from several measures."),
         ("Мэдэгдэж буй байрнаас эхэлж, үлдсэнийг нийлбэрээр нь олно.", "Start with the places you know and find the rest from the total."))


@X.kind("open", 5, [((3, 3, 4, 7, 8),), ((5, 5, 9, 10, 11),), ((6, 6, 10, 11, 12),)])
def _(xs):
    a, R, mo = mean(xs), xs[-1] - xs[0], xs[0]
    # the four measures must leave exactly one possible list
    good = [t for t in combinations_with_replacement(range(0, 40), 5) if t[2] == med(xs) and sum(t) == sum(xs) and t[-1] - t[0] == R and t.count(mo) == 2 and all(t.count(u) < 2 for u in t if u != mo)]
    assert good == [xs], good
    o = lambda t: "$" + ",\\ ".join(map(str, t)) + "$"
    return P(f"Таван бүхэл тооны ганц моод ${mo}$ бөгөөд хоёр удаа гарсан. Медиан ${n_(med(xs))}$, дундаж ${n_(a)}$, далайц ${R}$. Таван тоог өсөх дарааллаар бичээрэй.", f"Five whole numbers have only one mode, ${mo}$, and it occurs twice. The median is ${n_(med(xs))}$, the mean is ${n_(a)}$ and the range is ${R}$. Write the five numbers in increasing order.", o(xs),
             [(o((*xs[:3], xs[3] - 1, xs[4] + 1)), "wrong-choice", ("Далайцыг шалгаарай.", "Check the range.")), (o((*xs[:3], xs[3] + 1, xs[4])), "wrong-choice", ("Дунджийг шалгаарай.", "Check the mean.")), (o((xs[0], xs[2], xs[2], xs[3], xs[4])), "mode-instead", ("Моодыг шалгаарай.", "Check the mode."))],
             (f"Нийлбэр ${n_(a)} \\cdot 5 = {sum(xs)}$. Эхний гурав нь {lst(xs[:3])}, хамгийн их нь ${mo} + {R} = {xs[4]}$. Дөрөв дэх нь ${sum(xs)} - {sum(xs) - xs[3]} = {xs[3]}$.", f"The total is ${n_(a)} \\cdot 5 = {sum(xs)}$. The first three are {lst(xs[:3])} and the greatest is ${mo} + {R} = {xs[4]}$. The fourth is ${sum(xs)} - {sum(xs) - xs[3]} = {xs[3]}$."), (f"Моод медианаас бага тул ${mo}$ хоёулаа эхэнд байрлана.", f"The mode is below the median, so ${mo}$ comes first, twice."), [eq(f"{add(xs)}/5", a), eq(f"{xs[4]} - {xs[0]}", R)])


@X.kind("reverse", 4, [(5, 8, 7), (6, 10, 11), (4, 15, 12)])
def _(n, a, b):
    v = n * a - (n - 1) * b
    return P(f"${n}$ тооны дундаж ${a}$. Нэг тоог хасахад үлдсэн тоонуудын дундаж ${b}$ болов. Аль тоог хассан бэ?", f"The mean of ${n}$ numbers is ${a}$. One number is removed and the mean of the others is ${b}$. Which number was removed?", m(v),
             ws((abs(a - b), "wrong-choice", ("Дунджуудын зөрүү биш, нийлбэрүүдийн зөрүү хэрэгтэй.", "The difference of the totals is needed, not of the means.")), (n * a, "one-step-short", ("Энэ нь бүх тооны нийлбэр.", "That is the total of all the numbers.")), (abs(n * a - n * b), "divided-wrong", (f"Үлдсэн тоо ${n-1}$ ширхэг.", f"There are ${n-1}$ numbers left.")), (a, "wrong-choice", ("Дундажтай тэнцүү тоог хасвал дундаж өөрчлөгдөхгүй.", "Removing a number equal to the mean would not change it."))),
             (f"Анхны нийлбэр ${n} \\cdot {a} = {n*a}$, үлдсэн нь ${n-1} \\cdot {b} = {(n-1)*b}$. ${n*a} - {(n-1)*b} = {v}$.", f"The first total is ${n} \\cdot {a} = {n*a}$ and what is left is ${n-1} \\cdot {b} = {(n-1)*b}$. ${n*a} - {(n-1)*b} = {v}$."), ("Хоёр нийлбэрийг олоорой.", "Find the two totals."), [eq(f"({n}*{a} - {v})/({n}-1)", b)])


@X.kind("open", 5, [(9, 10), (6, 8), (12, 11)])
def _(md, a):
    v = 5 * a - (1 + 2 + md + md + 1)
    return P(f"Таван өөр эерэг бүхэл тооны медиан ${md}$, дундаж ${a}$. Хамгийн их тоо нь хамгийн ихдээ хэд байж болох вэ?", f"Five different positive whole numbers have median ${md}$ and mean ${a}$. What is the greatest that the largest number can be?", m(v),
             ws((5 * a - (1 + 1 + md + md), "wrong-choice", ("Тоонууд бүгд өөр байх ёстой.", "All the numbers have to be different.")), (5 * a - (1 + 2 + md), "part-missed", ("Дөрөв дэх тоог орхижээ.", "The fourth number was left out.")), (5 * a, "one-step-short", ("Энэ нь таван тооны нийлбэр.", "That is the total of the five numbers.")), (v - 1, "arith"), (v + 2, "arith")),
             (f"Нийлбэр ${5*a}$. Бусад нь аль болох бага байх ёстой: $1$, $2$, ${md}$, ${md+1}$. ${5*a} - {3 + 2*md + 1} = {v}$.", f"The total is ${5*a}$. The others have to be as small as possible: $1$, $2$, ${md}$, ${md+1}$. ${5*a} - {3 + 2*md + 1} = {v}$."), ("Бусад дөрвөн тоог аль болох бага болгоорой.", "Make the other four numbers as small as you can."), [eq(f"(1 + 2 + {md} + {md+1} + {v})/5", a), f"{v} > {md+1}"])


@X.kind("reverse", 4, [((2, 3, 6), (6, 4), 3), ((1, 4, 6), (4, 5), 4), ((5, 8, 9), (4, 7), 8)])
def _(xs, f, a):
    lo, mid, hi = xs
    assert mid == a
    v = Q(f[0] * (a - lo), hi - a)
    assert v.q == 1
    t = freq([("Утга", "Value"), ("Давтамж", "Frequency")], xs, [f[0], f[1], "$x$"])
    return P(f"Хүснэгтийн өгөгдлийн дундаж ${a}$. $x$ давтамжийг олоорой." + t[0], f"The mean of the data in the table is ${a}$. Find the frequency $x$." + t[1], m(v),
             ws((f[0], "wrong-choice", ("Хоёр талын утга дунджаас өөр өөр зайтай.", "The values on the two sides are not equally far from the mean.")), (f[0] * (a - lo), "one-step-short", (f"Энэ нь зүүн талын зайн нийлбэр. ${hi}$ нь дунджаас хэдэн нэгж зайтай вэ?", f"That is the total distance on the left. How far is ${hi}$ from the mean?")), (v + 1, "arith"), (a, "wrong-choice", ("Энэ нь дундаж.", "That is the mean.")), (f[1], "wrong-choice", ("Дундажтай тэнцүү утгууд тэнцвэрт нөлөөлөхгүй.", "Values equal to the mean do not affect the balance."))),
             (f"${lo}$ утгууд дунджаас нийт ${f[0]} \\cdot {a-lo} = {f[0]*(a-lo)}$ дутуу. ${hi}$ утга бүр ${hi-a}$ илүү. ${f[0]*(a-lo)} \\div {hi-a} = {v}$.", f"Together the values ${lo}$ are ${f[0]} \\cdot {a-lo} = {f[0]*(a-lo)}$ below the mean. Each ${hi}$ is ${hi-a}$ above it. ${f[0]*(a-lo)} \\div {hi-a} = {v}$."), ("Дунджаас дутуу ба илүү хэсэг тэнцэх ёстой.", "What is missing below the mean has to equal what is extra above it."), [eq(f"({lo}*{f[0]} + {mid}*{f[1]} + {hi}*{v})/({f[0]} + {f[1]} + {v})", a)])


PARTS = [A, B, C, D, E, FF, G, H, X]
