# -*- coding: utf-8 -*-
"""Grade 6 · Coordinate plane.

Skill: read and place points in all four quadrants, reflect them across an
axis, find distances along a grid line and measure shapes given by vertices.
What goes wrong: the two coordinates are swapped, a minus sign is lost,
reflecting in the x-axis changes the sign of x, distances on two sides of an
axis are subtracted instead of added, dots are counted instead of steps.
Can do it: moves freely between a point, its coordinates, its mirror image and
a story or map, and finds lengths, perimeters and areas from coordinates alone.
"""
from bank_kit import big, P, Part, plane, pt, table, W, WHY

UNIT, PREFIX = "coordinate-plane", "g6-cp"
TITLE = ("Координатын хавтгай", "Coordinate Plane")
BLURB = ("Дөрвөн мөч дэх цэгийн координатыг унших, цэгийг тэнхлэгийн хувьд тэгш хэмтэй хувиргах, хоёр цэгийн хоорондох зай, координатаар өгсөн дүрсийн периметр ба талбай.",
         "Reading points in all four quadrants, reflections across the axes, distances between points, and the perimeter and area of shapes given by coordinates.")
MASTERY = {
    "skill": ("Цэгийн координатыг уншиж, цэгийг шилжүүлж, хувиргаж, координатаас урт, периметр, талбай олно.",
              "Read coordinates, move and reflect points, and find lengths, perimeters and areas from coordinates."),
    "mistakes": [
        ("$x$ ба $y$ координатын байрыг солих.", "Swapping the $x$ and $y$ coordinates."),
        ("Зүүн эсвэл доод талын цэгийн хасах тэмдгийг орхих.", "Losing the minus sign of a point to the left or below."),
        ("$x$ тэнхлэгийн хувьд хувиргахдаа $x$-ийн тэмдгийг солих.", "Changing the sign of $x$ when reflecting across the $x$-axis."),
        ("Тэнхлэгийн хоёр талд байгаа цэгүүдийн зайг хасаж олох.", "Subtracting when the points are on opposite sides of an axis."),
        ("Урт хэмжихдээ алхмыг биш, цэгийг тоолох.", "Counting dots instead of steps when measuring a length."),
    ],
    "canDo": ("Газрын зураг, хүснэгт, өгүүлбэрээс цэгийн координатыг олж, түүгээр зай, периметр, талбайг бодно.",
              "Find coordinates from a map, table or story and use them to work out distances, perimeters and areas."),
}
WHY.update({
    "coordinates-swapped": ("$x$ ба $y$ координатын байр солигдсон. Эхлээд хэвтээ чиглэл бичигдэнэ.", "The coordinates are swapped. The horizontal one comes first."),
    "sign-lost": ("Тэмдэг буруу байна. Цэг тэнхлэгийн аль талд байгааг хараарай.", "The sign is wrong. See on which side of the axis the point lies."),
    "wrong-axis-reflected": ("Өөр тэнхлэгийн хувьд хувиргажээ.", "This is the reflection across the other axis."),
    "both-reflected": ("Хоёр координатын тэмдгийг хоёуланг нь сольжээ.", "Both signs were changed."),
    "subtracted-across-axis": ("Цэгүүд тэнхлэгийн хоёр талд байгаа тул зайг нэмнэ.", "The points are on opposite sides of the axis, so the distances are added."),
    "added-same-side": ("Цэгүүд тэнхлэгийн нэг талд байгаа тул зайг хасна.", "The points are on the same side of the axis, so the distances are subtracted."),
    "dots-counted": ("Цэгийг биш, цэг хоорондын алхмыг тоолно.", "Count the steps between the dots, not the dots."),
    "wrong-quadrant": ("Мөчийг баруун дээд хэсгээс эхэлж, цагийн зүүний эсрэг дугаарлана.", "Quadrants are numbered anticlockwise, starting at the top right."),
    "on-axis": ("Нэг координат нь $0$ бол цэг тэнхлэг дээр байна.", "If one coordinate is $0$, the point is on an axis."),
    "wrong-direction": ("Буруу чиглэлд шилжжээ.", "Moved in the wrong direction."),
    "one-off": ("Нэг нэгжээр зөрсөн байна.", "One unit out."),
    "scale-ignored": ("Торны нэг нүд хэдэн нэгж болохыг анхаараарай.", "Notice how many units one grid square stands for."),
    "half-perimeter": ("Зөвхөн хоёр талыг нэмжээ.", "Only two of the sides were added."),
    "area-for-perimeter": ("Энэ нь талбай. Периметр нь талуудын уртын нийлбэр.", "That is the area. The perimeter is the sum of the side lengths."),
    "perimeter-for-area": ("Энэ нь периметр. Талбай нь дотор талын нүдний тоо.", "That is the perimeter. The area is the number of squares inside."),
    "half-forgotten": ("Гурвалжны талбай тэгш өнцөгтийн талбайн хагас.", "A triangle is half of a rectangle."),
    "part-missed": ("Нэг хэсгийг орхижээ.", "One part is left out."),
    "wrong-point": ("Энэ бол өөр цэг.", "That is a different point."),
    "one-only": ("Хоёр хариу бий.", "There are two answers."),
    "arith": ("Тооцоогоо дахин шалгаарай.", "Check the calculation again."),
    "wrong-shape": ("Талуудын урт, чиглэлийг дахин хараарай.", "Look again at the lengths and directions of the sides."),
})


# --------------------------------------------------------------- tools
def p(x, y):
    return f"${pt(x, y)}$"


def pts2(*qs):
    return "$" + ",\\ ".join(pt(*q) for q in qs) + "$"


def m(v):
    return f"${v}$"


def grid(points=(), paths=(), n=5, **kw):
    return plane(x=kw.pop("x", (-n, n)), y=kw.pop("y", (-n, n)), points=[tuple(q) for q in points], paths=list(paths), **kw)


def near(x, y):
    """The usual wrong readings of a point."""
    return [(p(y, x), "coordinates-swapped"), (p(-x, y), "sign-lost"), (p(x, -y), "sign-lost"), (p(-x, -y), "sign-lost"), (p(-y, x), "coordinates-swapped"), (p(x + 1, y), "one-off")]


def clean(w, good):
    return [q for q in w if q[0] != good]


QN = {(1, 1): "I", (-1, 1): "II", (-1, -1): "III", (1, -1): "IV"}
sgn = lambda v: 1 if v > 0 else -1


def quad(x, y):
    return QN[sgn(x), sgn(y)]


def qm(s):
    return f"$\\mathrm{{{s}}}$"


def others(s, tag="wrong-quadrant"):
    return [(qm(q), tag) for q in ("I", "II", "III", "IV") if q != s]


def ab(v):
    return f"Abs({v})"


AX = {"x": ("$x$ тэнхлэг", "$x$-axis"), "y": ("$y$ тэнхлэг", "$y$-axis")}


def move(dx, dy):
    a = (f"баруун тийш ${dx}$" if dx > 0 else f"зүүн тийш ${-dx}$", f"${abs(dx)}$ {'right' if dx > 0 else 'left'}")
    b = (f"дээш ${dy}$" if dy > 0 else f"доош ${-dy}$", f"${abs(dy)}$ {'up' if dy > 0 else 'down'}")
    return (f"{a[0]}, {b[0]}", f"{a[1]} and {b[1]}")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Цэгийн координат", "The coordinates of a point"),
         ("Эхлээд баруун эсвэл зүүн тийш, дараа нь дээш эсвэл доош тоолно.", "Count right or left first, then up or down."),
         ("Цэгийн координатыг унших, координатаар цэгийг олох.", "Read the coordinates of a point and find a point from its coordinates."),
         ("$(x, y)$ хосын эхний тоо хэвтээ, хоёр дахь нь босоо чиглэлийг заана.", "In $(x, y)$ the first number is the horizontal one and the second is the vertical one."))


@A.kind("figure", 1, [(-3, 2), (4, -2), (-2, -5)])
def _(x, y):
    return P("$A$ цэгийн координатыг бичээрэй.", "Write the coordinates of point $A$.", p(x, y), near(x, y),
             (f"Координатын эхээс {'баруун' if x > 0 else 'зүүн'} тийш ${abs(x)}$, {'дээш' if y > 0 else 'доош'} ${abs(y)}$ нэгж: ${pt(x, y)}$.", f"From the origin go ${abs(x)}$ units {'right' if x > 0 else 'left'} and ${abs(y)}$ {'up' if y > 0 else 'down'}: ${pt(x, y)}$."),
             ("Координатын эхээс эхэлж тоолоорой.", "Start counting at the origin."), [f"Eq({ab(x)}, {abs(x)})", f"Eq({ab(y)}, {abs(y)})", f"{x} {'>' if x > 0 else '<'} 0", f"{y} {'>' if y > 0 else '<'} 0"], fig=grid([(x, y, "A")]))


@A.kind("figure", 1, [(0, -4), (-3, 0), (0, 2)])
def _(x, y):
    v = x or y
    return P("$B$ цэг тэнхлэг дээр байна. Координатыг нь бичээрэй.", "Point $B$ is on an axis. Write its coordinates.", p(x, y), [(p(y, x), "coordinates-swapped"), (p(-x, -y), "sign-lost"), (p(v, v), "on-axis"), (p(-y, -x), "coordinates-swapped")],
             (f"$B$ нь ${'y' if x == 0 else 'x'}$ тэнхлэг дээр тул ${'x' if x == 0 else 'y'} = 0$. Координат нь ${pt(x, y)}$.", f"$B$ is on the ${'y' if x == 0 else 'x'}$-axis, so ${'x' if x == 0 else 'y'} = 0$. Its coordinates are ${pt(x, y)}$."),
             ("Аль чиглэлд огт шилжихгүй вэ?", "In which direction do you not move at all?"), [f"Eq({x}*{y}, 0)", f"Ne({v}, 0)"], fig=grid([(x, y, "B")]))


@A.kind("figure", 1, [((-2, 3), 0), ((4, -2), 1), ((-3, -4), 2)])
def _(q, i):
    x, y = q
    rest = [(y, x), (-x, -y), (x, -y), (-x, y)]
    ls = list("ABCD")
    placed = rest[:3]
    placed.insert(i, q)
    good = ls[i]
    return P(f"${pt(x, y)}$ координаттай цэгийг ямар үсгээр тэмдэглэсэн бэ?", f"Which letter marks the point ${pt(x, y)}$?", m(good),
             [(m(ls[j]), "coordinates-swapped" if placed[j] == (y, x) else "sign-lost") for j in range(4) if j != i],
             (f"{'Баруун' if x > 0 else 'Зүүн'} тийш ${abs(x)}$, {'дээш' if y > 0 else 'доош'} ${abs(y)}$ нэгж явбал ${good}$ цэг дээр очно.", f"Going ${abs(x)}$ {'right' if x > 0 else 'left'} and ${abs(y)}$ {'up' if y > 0 else 'down'} leads to ${good}$."),
             ("Эхний тоо хэвтээ чиглэлийг заана.", "The first number is the horizontal direction."), [f"Ne({x}, {y})", f"Eq({placed[i][0]}, {x})", f"Eq({placed[i][1]}, {y})"], fig=grid([(*a, l) for a, l in zip(placed, ls)]))


@A.kind("direct", 2, [(-4, 6), (7, -2), (-5, -8)])
def _(x, y):
    d = (f"{'баруун' if x > 0 else 'зүүн'} тийш ${abs(x)}$ нэгж, {'дээш' if y > 0 else 'доош'} ${abs(y)}$ нэгж", f"${abs(x)}$ units {'right' if x > 0 else 'left'} and ${abs(y)}$ units {'up' if y > 0 else 'down'}")
    return P(f"Координатын эхээс {d[0]} явав. Очсон цэгийн координатыг бичээрэй.", f"You start at the origin and go {d[1]}. Write the coordinates of the point you reach.", p(x, y), near(x, y),
             (f"{'Баруун' if x > 0 else 'Зүүн'} тийш тул $x = {x}$, {'дээш' if y > 0 else 'доош'} тул $y = {y}$.", f"{'Right' if x > 0 else 'Left'} gives $x = {x}$ and {'up' if y > 0 else 'down'} gives $y = {y}$."),
             ("Зүүн тийш ба доош явбал сөрөг тоо гарна.", "Left and down give negative numbers."), [f"Eq(0 {'+' if x > 0 else '-'} {abs(x)}, {x})", f"Eq(0 {'+' if y > 0 else '-'} {abs(y)}, {y})"])


@A.kind("figure", 2, [((-4, 3), (2, -2)), ((3, -4), (-2, 2)), ((-2, -3), (4, 4))])
def _(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    return P("$A$ цэгээс $B$ цэгт очихын тулд хэвтээ чиглэлд, дараа нь босоо чиглэлд хаашаа, хэдэн нэгж явах вэ?", "To get from $A$ to $B$, how many units do you go right or left, and then up or down?", move(dx, dy),
             [(move(-dx, -dy), "wrong-direction", ("Энэ нь $B$ цэгээс $A$ цэгт очих зам.", "That is the way from $B$ to $A$.")), (move(dx, -dy), "wrong-direction"), (move(dx + sgn(dx), dy + sgn(dy)), "dots-counted")],
             (f"$A$ нь ${pt(*a)}$, $B$ нь ${pt(*b)}$: {move(dx, dy)[0]} нэгж.", f"$A$ is ${pt(*a)}$ and $B$ is ${pt(*b)}$: {move(dx, dy)[1]}."), ("$A$ цэгээс эхэлж алхмаа тоолоорой.", "Count the steps starting from $A$."), [f"Eq({a[0]} + ({dx}), {b[0]})", f"Eq({a[1]} + ({dy}), {b[1]})"], fig=grid([(*a, "A"), (*b, "B")]))


@A.kind("find-the-mistake", 2, [([(-4, 1), (2, 3), (3, -2)], 2), ([(-2, -3), (4, 2), (-3, 5)], 0), ([(1, 4), (-5, -2), (5, -3)], 1)])
def _(qs, i):
    bad = [(q[1], q[0]) if j == i else q for j, q in enumerate(qs)]
    t = [table([("Цэг", "Point")[k], "$A$", "$B$", "$C$"], [[("Координат", "Coordinates")[k], *[p(*q) for q in bad]]]) for k in (0, 1)]
    o = lambda j, q: m(f"{'ABC'[j]}\\ {pt(*q)}".replace("\\ (", "("))
    x, y = qs[i]
    return P(f"Зургийн гурван цэгийн координатыг хүснэгтэд бичихдээ нэгийг нь андуурчээ.{t[0]}Андуурсан цэгийг зөв координаттай нь бичээрэй. Жишээ нь $D(1,\\ 1)$.", f"The coordinates of three points were copied from the picture. One of them is wrong.{t[1]}Write that point with its correct coordinates, for example $D(1,\\ 1)$.", o(i, (x, y)),
             [(o(i, (y, x)), "coordinates-swapped"), (o(i, (-x, y)), "sign-lost"), (o((i + 1) % 3, qs[(i + 1) % 3]), "wrong-point", ("Энэ цэгийн координат хүснэгтэд зөв байгаа.", "The table is right about this point."))],
             (f"${'ABC'[i]}$ цэгийн $x$ нь ${x}$, $y$ нь ${y}$. Хүснэгтэд байрыг нь сольжээ.", f"Point ${'ABC'[i]}$ has $x$ equal to ${x}$ and $y$ equal to ${y}$. The table has them swapped."), ("Эхлээд цэг бүрийн хэвтээ байрлалыг шалгаарай.", "Check the horizontal position of each point first."), [f"Ne({x}, {y})", f"Eq({bad[i][0]}, {y})", f"Eq({bad[i][1]}, {x})"], fig=grid([(*q, l) for q, l in zip(qs, "ABC")]))


@A.kind("figure", 3, [(20, 5, (-15, 10)), (10, 2, (6, -8)), (50, 10, (-20, -40))])
def _(n, s, q):
    x, y = q
    return P("Тэнхлэг дээрх тоонуудыг анхааралтай хараад $P$ цэгийн координатыг бичээрэй.", "Look carefully at the numbers on the axes and write the coordinates of point $P$.", p(x, y),
             [(p(x // s, y // s), "scale-ignored"), (p(y, x), "coordinates-swapped"), (p(-x, y), "sign-lost"), (p(x, y - s if y - s != -y else y + s), "one-off")],
             (f"Нэг нүд ${s}$ нэгж. Хэвтээ чиглэлд ${abs(x)//s}$, босоо чиглэлд ${abs(y)//s}$ нүд: ${pt(x, y)}$.", f"One square is ${s}$ units. That is ${abs(x)//s}$ squares across and ${abs(y)//s}$ squares up or down: ${pt(x, y)}$."),
             ("Нэг нүд хэдэн нэгж вэ?", "How many units is one square?"), [f"Eq({ab(x)}, {abs(x)//s}*{s})", f"Eq({ab(y)}, {abs(y)//s}*{s})"], fig=grid([(x, y, "P")], n=n, xStep=s, yStep=s))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Мөч ба тэмдэг", "Quadrants and signs"),
         ("Мөчийг баруун дээд хэсгээс эхэлж, цагийн зүүний эсрэг I, II, III, IV гэж дугаарлана.", "Quadrants are numbered I, II, III, IV anticlockwise from the top right."),
         ("Координатын тэмдгээр цэгийн мөчийг тогтоох.", "Use the signs of the coordinates to find the quadrant."),
         ("Тэмдгүүд: I мөч $(+, +)$, II мөч $(-, +)$, III мөч $(-, -)$, IV мөч $(+, -)$.", "The signs are $(+, +)$ in I, $(-, +)$ in II, $(-, -)$ in III and $(+, -)$ in IV."))
SG = {1: "+", -1: "-"}


@B.kind("direct", 1, [(-6, 4), (3, -9), (-7, -2)])
def _(x, y):
    q = quad(x, y)
    return P(f"${pt(x, y)}$ цэг аль мөчид орших вэ?", f"In which quadrant is the point ${pt(x, y)}$?", qm(q), others(q),
             (f"{'Баруун' if x > 0 else 'Зүүн'} талд, {'дээр' if y > 0 else 'доор'} байна: {qm(q)} мөч.", f"It is to the {'right' if x > 0 else 'left'} and {'above' if y > 0 else 'below'}: quadrant {qm(q)}."), ("Хоёр координатын тэмдгийг хараарай.", "Look at the signs of the two coordinates."), [f"{x} {'>' if x > 0 else '<'} 0", f"{y} {'>' if y > 0 else '<'} 0"])


@B.kind("recall", 1, [(0, -5), (8, 0), (0, 3)])
def _(x, y):
    a, o = ("y", "x") if x == 0 else ("x", "y")
    on = lambda c: (f"{AX[c][0]} дээр", f"on the {AX[c][1]}")
    return P(f"${pt(x, y)}$ цэг аль ч мөчид ордоггүй. Тэгвэл хаана байрлах вэ?", f"The point ${pt(x, y)}$ is not in any quadrant. Where is it?", on(a),
             [(on(o), "on-axis", (f"${o}$ тэнхлэг дээрх цэгийн ${a}$ координат $0$ байдаг.", f"Points on the ${o}$-axis have ${a}$-coordinate $0$.")), (("координатын эх дээр", "at the origin"), "on-axis", ("Координатын эхийн хоёр координат хоёул $0$.", "At the origin both coordinates are $0$.")), (("хоёр тэнхлэгийн хооронд", "between the axes"), "on-axis")],
             (f"${o} = 0$ тул хэвтээ {'чиглэлд' if o == 'x' else 'тэнхлэгээс дээш, доош'} шилжихгүй, цэг ${a}$ тэнхлэг дээр байна.", f"Since ${o} = 0$ there is no move {'left or right' if o == 'x' else 'up or down'}, so the point is on the ${a}$-axis."),
             ("Аль координат нь $0$ вэ?", "Which coordinate is $0$?"), [f"Eq({x if o == 'x' else y}, 0)", f"Ne({y if o == 'x' else x}, 0)"])


@B.kind("reverse", 2, [(-2, 4), (5, -3), (-6, -1)])
def _(x, y):
    q = quad(x, y)
    return P(f"$P$ цэг {qm(q)} мөчид, $x$ тэнхлэгээс ${abs(y)}$ нэгж, $y$ тэнхлэгээс ${abs(x)}$ нэгж зайд оршино. Координатыг нь бичээрэй.", f"Point $P$ is in quadrant {qm(q)}, ${abs(y)}$ unit{'' if abs(y) == 1 else 's'} from the $x$-axis and ${abs(x)}$ units from the $y$-axis. Write its coordinates.", p(x, y),
             [(p(sgn(x) * abs(y), sgn(y) * abs(x)), "coordinates-swapped", ("$x$ тэнхлэг хүртэлх зай нь $y$ координатыг өгнө.", "The distance to the $x$-axis gives the $y$-coordinate.")), (p(-x, y), "sign-lost"), (p(x, -y), "sign-lost")],
             (f"$y$ тэнхлэг хүртэл ${abs(x)}$ тул $x = {x}$. $x$ тэнхлэг хүртэл ${abs(y)}$ тул $y = {y}$.", f"It is ${abs(x)}$ from the $y$-axis, so $x = {x}$, and ${abs(y)}$ from the $x$-axis, so $y = {y}$."), ("Бүдүүвч зураг зураад мөчийг нь олоорой.", "Make a rough sketch and find the quadrant."), [f"Eq({ab(y)}, {abs(y)})", f"Eq({ab(x)}, {abs(x)})", f"{x} {'>' if x > 0 else '<'} 0", f"{y} {'>' if y > 0 else '<'} 0"])


@B.kind("explain", 3, [(-1, 1), (1, -1), (-1, -1)])
def _(a, b):
    q, r = quad(a, b), quad(b, a)
    g = lambda v: ">" if v > 0 else "<"
    return P(f"$a {g(a)} 0$, $b {g(b)} 0$ бол $(b,\\ a)$ цэг аль мөчид орших вэ?", f"If $a {g(a)} 0$ and $b {g(b)} 0$, in which quadrant is the point $(b,\\ a)$?", qm(r), [(*w, ("Энд $x$ координат нь $b$, $y$ координат нь $a$. Тэмдгийг нь дахин хараарай.", "Here the $x$-coordinate is $b$ and the $y$-coordinate is $a$. Look at their signs again.")) for w in sorted(others(r), key=lambda w: w[0] != qm(q))],
             (f"Энд $x = b {g(b)} 0$, $y = a {g(a)} 0$ тул {qm(r)} мөч. Жишээ нь ${pt(3*b, 2*a)}$.", f"Here $x = b {g(b)} 0$ and $y = a {g(a)} 0$, so it is quadrant {qm(r)}. For example ${pt(3*b, 2*a)}$."), ("Нөхцөлд тохирох хоёр тоо аваад туршаарай.", "Try two numbers that fit the conditions."), [f"{3*b} {g(b)} 0", f"{2*a} {g(a)} 0"])


@B.kind("figure", 2, [((-3, 2), (4, 3), (-1, -4), (-5, -2)), ((2, -3), (-4, -1), (5, -5), (-2, 4)), ((1, 4), (3, -2), (-4, 5), (4, 2))])
def _(*qs):
    have = {quad(*q) for q in qs}
    miss = [q for q in ("I", "II", "III", "IV") if q not in have]
    assert len(miss) == 1
    q = miss[0]
    return P("Зурсан цэгүүдийн нэг нь ч ороогүй мөчийг нэрлээрэй.", "Name the quadrant that has none of the points.", qm(q), others(q, "wrong-quadrant"),
             (f"Цэгүүд {', '.join(qm(s) for s in ('I', 'II', 'III', 'IV') if s != q)} мөчид байна. {qm(q)} мөч хоосон.", f"The points are in quadrants {', '.join(qm(s) for s in ('I', 'II', 'III', 'IV') if s != q)}. Quadrant {qm(q)} is empty."), ("Мөч бүрийг дугаарлаж тэмдэглээрэй.", "Number each quadrant first."), [f"Ne({sgn(a)*3 + sgn(b)}, {[3*k[0] + k[1] for k, v in QN.items() if v == q][0]})" for a, b in qs], fig=grid(qs))


@B.kind("multi-step", 3, [((-2, 3), 5, -7), ((4, 1), -6, -4), ((-3, -5), -1, 8)])
def _(a, dx, dy):
    x, y = a[0] + dx, a[1] + dy
    q = quad(x, y)
    return P(f"${pt(*a)}$ цэгийг {move(dx, dy)[0]} нэгж шилжүүлэв. Шинэ цэг аль мөчид орох вэ?", f"The point ${pt(*a)}$ is moved {move(dx, dy)[1]}. In which quadrant is the new point?", qm(q), sorted(others(q), key=lambda w: w[0] != qm(quad(*a))),
             (f"Шинэ цэг ${pt(x, y)}$, энэ нь {qm(q)} мөч.", f"The new point is ${pt(x, y)}$, in quadrant {qm(q)}."), ("Эхлээд шинэ цэгийн координатыг олоорой.", "Find the new coordinates first."), [f"Eq({a[0]} + ({dx}), {x})", f"Eq({a[1]} + ({dy}), {y})", f"{x} {'>' if x > 0 else '<'} 0", f"{y} {'>' if y > 0 else '<'} 0"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: зай ба чиглэл", "Drill: distance and direction"),
         ("Зөвхөн асуусан зүйлийг бичнэ. Зураг зурж болно.", "Write only what is asked. A sketch is allowed."),
         ("Тэнхлэг хүртэлх зай, хэвтээ ба босоо чиглэл, солигдох тэмдгийг таних.", "Spot the distance to an axis, the direction of a segment and the sign that changes."),
         ("$x$ тэнхлэг хүртэлх зайг $y$ координат, $y$ тэнхлэг хүртэлх зайг $x$ координат өгнө.", "The $y$-coordinate gives the distance to the $x$-axis, and the $x$-coordinate the distance to the $y$-axis."))


@C.kind("stripped-drill", 1, [(-3, 5, "y"), (7, -4, "x"), (-8, -2, "y")])
def _(x, y, c):
    v, o = (abs(x), abs(y)) if c == "y" else (abs(y), abs(x))
    return P(f"${pt(x, y)}$ цэгээс ${c}$ тэнхлэг хүртэл хэдэн нэгж вэ?", f"How many units is the point ${pt(x, y)}$ from the ${c}$-axis?", m(v), [(m(o), "coordinates-swapped", ("Энэ нь нөгөө тэнхлэг хүртэлх зай.", "That is the distance to the other axis.")), (m(-v), "sign-lost", ("Зай сөрөг байж болохгүй.", "A distance cannot be negative.")), (m(v + o), "arith")],
             (f"${c}$ тэнхлэг хүртэлх зайг ${'x' if c == 'y' else 'y'}$ координат өгнө: ${v}$.", f"The ${'x' if c == 'y' else 'y'}$-coordinate gives the distance to the ${c}$-axis: ${v}$."), (f"${c}$ тэнхлэг рүү {'хэвтээ' if c == 'y' else 'босоо'} чиглэлд явна.", f"You walk {'across' if c == 'y' else 'up or down'} to reach the ${c}$-axis."), [f"Eq({ab(x if c == 'y' else y)}, {v})"])


@C.kind("stripped-drill", 1, [((-4, 2), (5, 2)), ((3, -1), (3, 6)), ((-2, -7), (-2, 0))])
def _(a, b):
    h = a[1] == b[1]
    o = ("хэвтээ", "horizontal"), ("босоо", "vertical")
    good, bad = (o[0], o[1]) if h else (o[1], o[0])
    k = "y" if h else "x"
    return P(f"${pt(*a)}$ ба ${pt(*b)}$ цэгийг холбосон хэрчим хэвтээ юу, босоо юу, налуу юу?", f"Is the segment joining ${pt(*a)}$ and ${pt(*b)}$ horizontal, vertical or slanted?", good,
             [(bad, "coordinates-swapped", (f"Ижил байгаа координат нь ${k}$.", f"The coordinate that stays the same is ${k}$.")), (("налуу", "slanted"), "wrong-shape", ("Нэг координат нь ижил тул налуу биш.", "One coordinate is the same, so it is not slanted.")), (("тодорхойлох боломжгүй", "it cannot be decided"), "arith")],
             (f"Хоёр цэгийн ${k}$ координат ижил, ${a[1] if h else a[0]}$. Иймд хэрчим {good[0]}.", f"Both points have ${k} = {a[1] if h else a[0]}$, so the segment is {good[1]}.".replace(f"${k} = {a[1] if h else a[0]}$", f"the same ${k}$-coordinate, ${a[1] if h else a[0]}$")), ("Аль координат нь ижил байна вэ?", "Which coordinate is the same?"), [f"Eq({a[1] if h else a[0]}, {b[1] if h else b[0]})", f"Ne({a[0] if h else a[1]}, {b[0] if h else b[1]})"])


@C.kind("stripped-drill", 2, [((-4, 1), (3, 1)), ((2, 7), (2, 3)), ((-5, -6), (-5, 2))])
def _(a, b):
    h = a[1] == b[1]
    u, v = (a[0], b[0]) if h else (a[1], b[1])
    opp = u * v < 0
    U, V = abs(u), abs(v)
    good = f"{U} + {V}" if opp else f"{max(U, V)} - {min(U, V)}"
    bad = f"{max(U, V)} - {min(U, V)}" if opp else f"{U} + {V}"
    ax = "y" if h else "x"
    return P(f"$A{pt(*a)}$ ба $B{pt(*b)}$ цэгийн хоорондох зайг олохдоо ${ax}$ тэнхлэг хүртэлх хоёр зайг нэмэх үү, хасах уу? Үйлдлийг тоотой нь бичээрэй. Бодох хэрэггүй.", f"To find the distance between $A{pt(*a)}$ and $B{pt(*b)}$, do you add or subtract their distances from the ${ax}$-axis? Write the operation with its numbers. Do not work it out.", m(good),
             [(m(bad), "subtracted-across-axis" if opp else "added-same-side"), (m(f"{U} \\cdot {V}"), "arith", ("Зайг үржүүлж олохгүй.", "A distance is not found by multiplying.")), (m(f"{max(U, V)} + {abs(a[1] if h else a[0])}"), "coordinates-swapped", ("Ижил координатыг зайнд оруулахгүй.", "The coordinate that is the same is not part of the distance."))],
             (f"Цэгүүд ${ax}$ тэнхлэгийн {'хоёр' if opp else 'нэг'} талд, тэнхлэг хүртэл ${U}$ ба ${V}$ нэгж: ${good}$.", f"The points are on {'opposite sides' if opp else 'the same side'} of the ${ax}$-axis, ${U}$ and ${V}$ units from it: ${good}$."), (f"Цэгүүд ${ax}$ тэнхлэгийн нэг талд уу, хоёр талд уу?", f"Are the points on the same side of the ${ax}$-axis?"), [f"Eq({ab(f'{u} - ({v})')}, {good})"])


@C.kind("stripped-drill", 2, [("II", "x"), ("IV", "y"), ("III", "x")])
def _(q, c):
    x, y = [k for k, v in QN.items() if v == q][0]
    r = quad(x, -y) if c == "x" else quad(-x, y)
    o = quad(-x, y) if c == "x" else quad(x, -y)
    return P(f"{qm(q)} мөчид байгаа цэгийг ${c}$ тэнхлэгийн хувьд тэгш хэмтэй хувиргавал аль мөчид очих вэ?", f"A point in quadrant {qm(q)} is reflected across the ${c}$-axis. In which quadrant is its image?", qm(r), [(*w, ("Хувиргахад аль координатын тэмдэг солигдохыг дахин бодоорой.", "Think again about which coordinate changes its sign.")) for w in sorted(others(r), key=lambda w: w[0] != qm(o))],
             (f"${c}$ тэнхлэгийн хувьд хувиргахад ${'y' if c == 'x' else 'x'}$-ийн тэмдэг солигдоно. {qm(q)} мөчөөс {qm(r)} мөчид очно.", f"Reflecting across the ${c}$-axis changes the sign of ${'y' if c == 'x' else 'x'}$: from {qm(q)} to {qm(r)}."), ("Цаасаа тэр тэнхлэгээр нугалж байна гэж төсөөлөөрэй.", "Imagine folding the paper along that axis."), [f"Eq({(-y if c == 'x' else y)}, {[k for k, v in QN.items() if v == r][0][1]})", f"Eq({(x if c == 'x' else -x)}, {[k for k, v in QN.items() if v == r][0][0]})"])


@C.kind("stripped-drill", 2, [((-3, 2), "дээш", "up", 4), ((5, 1), "зүүн тийш", "left", 7), ((-1, -4), "доош", "down", 3)])
def _(a, mn, en, d):
    v = en in ("up", "down")
    s = 1 if en == "up" else -1
    old = a[1] if v else a[0]
    new = old + s * d
    c, o = ("y", "x") if v else ("x", "y")
    e = lambda k, z: m(f"{k} = {z}")
    return P(f"${pt(*a)}$ цэгийг {mn} ${d}$ нэгж шилжүүлэв. Өөрчлөгдсөн координатын шинэ утгыг $x =$ эсвэл $y =$ гэж бичээрэй.", f"The point ${pt(*a)}$ is moved {en} by ${d}$ units. Write the new value of the coordinate that changed, starting with $x =$ or $y =$.", e(c, new),
             [(e(o, (a[0] if v else a[1]) + s * d), "coordinates-swapped", ("Энэ шилжилтэд нөгөө координат өөрчлөгдөнө.", "This move changes the other coordinate.")), (e(c, old - s * d), "wrong-direction"), (e(c, d), "arith", ("Анхны утгаас эхэлж тоолно.", "Count from the old value."))],
             (f"{'Босоо' if v else 'Хэвтээ'} шилжилт зөвхөн ${c}$-ийг өөрчилнө: ${old} {'+' if s > 0 else '-'} {d} = {new}$.", f"A {'vertical' if v else 'horizontal'} move changes only ${c}$: ${old} {'+' if s > 0 else '-'} {d} = {new}$."), ("Дээш, доош явахад аль координат өөрчлөгдөх вэ?", "Which coordinate changes when you move up or down?") if v else ("Зүүн, баруун тийш явахад аль координат өөрчлөгдөх вэ?", "Which coordinate changes when you move left or right?"), [f"Eq({old} {'+' if s > 0 else '-'} {d}, {new})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тэгш хэмтэй хувиргах", "Reflections"),
         ("$x$ тэнхлэгийн хувьд хувиргахад $y$-ийн тэмдэг, $y$ тэнхлэгийн хувьд хувиргахад $x$-ийн тэмдэг солигдоно.", "Across the $x$-axis the sign of $y$ changes; across the $y$-axis the sign of $x$ changes."),
         ("Цэг ба дүрсийг тэнхлэгийн хувьд хувиргаж, координатыг нь олох.", "Reflect points and shapes across an axis and find the new coordinates."),
         ("Цэг, түүний дүр хоёр тэнхлэгээс ижил зайд, эсрэг талд байна.", "A point and its image are the same distance from the axis, on opposite sides."))


@D.kind("direct", 1, [(-6, 2, "x"), (4, -3, "y"), (-5, -7, "x")])
def _(x, y, c):
    r = (x, -y) if c == "x" else (-x, y)
    return P(f"${pt(x, y)}$ цэгийг ${c}$ тэнхлэгийн хувьд тэгш хэмтэй хувиргаад, шинэ цэгийн координатыг бичээрэй.", f"Reflect the point ${pt(x, y)}$ across the ${c}$-axis and write the new coordinates.", p(*r),
             [(p(-r[0], -r[1]), "wrong-axis-reflected"), (p(-x, -y), "both-reflected"), (p(y, x), "coordinates-swapped")],
             (f"${'y' if c == 'x' else 'x'}$-ийн тэмдэг солигдоно: ${pt(*r)}$.", f"The sign of ${'y' if c == 'x' else 'x'}$ changes: ${pt(*r)}$."), (f"Хувиргахад цэг ${c}$ тэнхлэгийн эсрэг талд гарна.", f"The image is on the other side of the ${c}$-axis."), [f"Eq({r[0]}, {'-' if c == 'y' else ''}({x}))", f"Eq({r[1]}, {'-' if c == 'x' else ''}({y}))"])


@D.kind("figure", 1, [((3, 2), "y"), ((-2, 4), "x"), ((-4, -3), "y")])
def _(a, c):
    b = (a[0], -a[1]) if c == "x" else (-a[0], a[1])
    o = "y" if c == "x" else "x"
    return P("$A$ ба $B$ цэг нэг тэнхлэгийн хувьд тэгш хэмтэй. Аль тэнхлэг вэ?", "Points $A$ and $B$ are mirror images of each other across an axis. Which axis is it?", AX[c],
             [(AX[o], "wrong-axis-reflected", ("Энэ тэнхлэгээр нугалбал цэгүүд давхцахгүй.", "Folding along this axis does not bring the points together.")), (("хоёр тэнхлэг хоёулаа", "both axes"), "both-reflected", ("Зөвхөн нэг тэнхлэгээр нугалахад цэгүүд давхцана.", "The points meet when you fold along one of the axes only.")),
              (("аль нь ч биш", "neither of them"), "arith", ("Цэг бүрээс тэнхлэгүүд хүртэлх зайг жишээрэй.", "Compare the distances from each point to the axes."))],
             (f"${c}$ тэнхлэгээс хоёр цэг ижил зайд, хоёр талд нь байна.", f"The points are the same distance from the ${c}$-axis, on opposite sides."), ("Цаасыг аль тэнхлэгээр нугалбал цэгүүд давхцах вэ?", "Along which axis would you fold so that the points meet?"), [f"Eq({a[0] if c == 'x' else a[1]}, {b[0] if c == 'x' else b[1]})", f"Eq({a[1] if c == 'x' else a[0]} + ({b[1] if c == 'x' else b[0]}), 0)"], fig=grid([(*a, "A"), (*b, "B")]))


@D.kind("reverse", 2, [("y", (4, 5)), ("x", (-3, 8)), ("y", (-7, -2))])
def _(c, q):
    x, y = q
    b = (x, -y) if c == "x" else (-x, y)
    # A(a, y), B(bx, b)
    g = m(f"a = {x},\\ b = {b[1]}")
    f = lambda u, v: m(f"a = {u},\\ b = {v}")
    return P(f"$A(a,\\ {y})$ ба $B({b[0]},\\ b)$ цэг ${c}$ тэнхлэгийн хувьд тэгш хэмтэй. $a$, $b$-г олоорой.", f"$A(a,\\ {y})$ and $B({b[0]},\\ b)$ are mirror images across the ${c}$-axis. Find $a$ and $b$.", g,
             [(f(-x, b[1]), "sign-lost"), (f(x, -b[1]), "sign-lost"), (f(-x, -b[1]), "wrong-axis-reflected"), (f(b[1], x), "coordinates-swapped")],
             (f"${c}$ тэнхлэгийн хувьд хувиргахад зөвхөн ${'y' if c == 'x' else 'x'}$-ийн тэмдэг солигдоно. Иймд $a = {x}$, $b = {b[1]}$.", f"Across the ${c}$-axis only the sign of ${'y' if c == 'x' else 'x'}$ changes, so $a = {x}$ and $b = {b[1]}$."), ("Аль координат хэвээр үлдэх вэ?", "Which coordinate stays the same?"), [f"Eq({x} {'-' if c == 'x' else '+'} ({b[0]}), 0)", f"Eq({y} {'+' if c == 'x' else '-'} ({b[1]}), 0)"])


@D.kind("multi-step", 2, [((3, -5), "x", "y"), ((-4, -2), "y", "x"), ((-6, 1), "x", "y")])
def _(a, c, d):
    x, y = a
    f = (x, -y) if c == "x" else (-x, y)
    g = (-x, -y)
    return P(f"${pt(x, y)}$ цэгийг эхлээд ${c}$ тэнхлэгийн хувьд, дараа нь ${d}$ тэнхлэгийн хувьд тэгш хэмтэй хувиргав. Эцсийн цэгийн координатыг бичээрэй.", f"The point ${pt(x, y)}$ is reflected across the ${c}$-axis, and then the image is reflected across the ${d}$-axis. Write the coordinates of the final point.", p(*g),
             [(p(*f), "part-missed", ("Энэ нь эхний хувиргалтын дараах цэг.", "That is the point after the first reflection.")), (p(-f[0], -f[1]), "part-missed", ("Зөвхөн хоёр дахь хувиргалтыг хийжээ.", "Only the second reflection was done.")), (p(x, y), "arith", ("Хоёр өөр тэнхлэг тул цэг буцаж ирэхгүй.", "The axes are different, so the point does not come back."))],
             (f"${pt(x, y)}$, дараа нь ${pt(*f)}$, эцэст нь ${pt(*g)}$.", f"${pt(x, y)}$, then ${pt(*f)}$, and finally ${pt(*g)}$."), ("Нэг удаад нэг хувиргалт хийгээрэй.", "Do one reflection at a time."), [f"Eq({g[0]} + ({x}), 0)", f"Eq({g[1]} + ({y}), 0)"])


@D.kind("multi-step", 2, [((4, -3), "x"), ((-5, 2), "y"), ((-1, 6), "x")])
def _(a, c):
    x, y = a
    k = abs(y) if c == "x" else abs(x)
    o = abs(x) if c == "x" else abs(y)
    return P(f"${pt(x, y)}$ цэгийг ${c}$ тэнхлэгийн хувьд тэгш хэмтэй хувиргав. Анхны цэгээс шинэ цэг хүртэл хэдэн нэгж вэ?", f"The point ${pt(x, y)}$ is reflected across the ${c}$-axis. How many units is it from the point to its image?", m(2 * k),
             [(m(k), "part-missed", ("Энэ нь тэнхлэг хүртэлх зай.", "That is the distance to the axis.")), (m(2 * o), "wrong-axis-reflected"), (m(0), "arith", ("Цэгийн байр өөрчлөгдсөн.", "The point has moved.")), (m(2 * k + 1), "dots-counted")],
             (f"Тэнхлэг хүртэл ${k}$, цаашаа бас ${k}$: ${k} + {k} = {2*k}$.", f"It is ${k}$ to the axis and ${k}$ beyond it: ${k} + {k} = {2*k}$."), (f"Цэгээс ${c}$ тэнхлэг хүртэл хэдэн нэгж вэ?", f"How far is the point from the ${c}$-axis?"), [f"Eq({ab(f'{y if c == chr(120) else x} - (-({y if c == chr(120) else x}))')}, {2*k})"])


@D.kind("figure", 2, [(((1, 1), (4, 1), (2, 4)), "y", 2), (((-4, 1), (-2, 3), (-3, 5)), "x", 1), (((1, -2), (5, -3), (2, -5)), "y", 1)])
def _(t, c, i):
    x, y = t[i]
    r = (x, -y) if c == "x" else (-x, y)
    L = "ABC"[i]
    return P(f"$ABC$ гурвалжныг ${c}$ тэнхлэгийн хувьд тэгш хэмтэй хувиргав. ${L}$ орой ямар координаттай цэгт очих вэ?", f"Triangle $ABC$ is reflected across the ${c}$-axis. What are the coordinates of the image of vertex ${L}$?", p(*r),
             [(p(-r[0], -r[1]), "wrong-axis-reflected"), (p(-x, -y), "both-reflected"), (p(r[1], r[0]), "coordinates-swapped"), (p(x, y), "wrong-point", ("Энэ нь анхны орой.", "That is the original vertex."))],
             (f"${L}$ нь ${pt(x, y)}$. ${'y' if c == 'x' else 'x'}$-ийн тэмдгийг солино: ${pt(*r)}$.", f"${L}$ is ${pt(x, y)}$. Change the sign of ${'y' if c == 'x' else 'x'}$: ${pt(*r)}$."), (f"Эхлээд ${L}$ оройн координатыг уншаарай.", f"Read the coordinates of ${L}$ first."), [f"Eq({r[0]}, {'-' if c == 'y' else ''}({x}))", f"Eq({r[1]}, {'-' if c == 'x' else ''}({y}))"], fig=grid([(*q, l) for q, l in zip(t, "ABC")], [[*t, t[0]]]))


@D.kind("explain", 3, [("x", ((2, 5), (-4, 0), (3, -1))), ("y", ((0, -6), (6, 1), (-6, -6))), ("x", ((0, 4), (-1, -2), (7, 0)))])
def _(c, qs):
    fix = [q for q in qs if q[1 if c == "x" else 0] == 0]
    assert len(fix) == 1
    g = fix[0]
    return P(f"{', '.join(p(*q) for q in qs)} цэгүүдийг ${c}$ тэнхлэгийн хувьд тэгш хэмтэй хувиргахад нэг нь байрандаа үлджээ. Тэр цэгийг бичээрэй.", f"The points {', '.join(p(*q) for q in qs)} are reflected across the ${c}$-axis. One of them stays where it is. Write that point.", p(*g),
             [(p(*q), "on-axis", (f"Энэ цэг ${c}$ тэнхлэг дээр байхгүй тул шилжинэ.", f"This point is not on the ${c}$-axis, so it moves.")) for q in qs if q != g] + [(p(0, 0), "wrong-point", ("Энэ цэг өгөгдөөгүй.", "This point was not given."))],
             (f"${c}$ тэнхлэг дээр байгаа цэг хөдөлдөггүй. Энэ нь ${pt(*g)}$.", f"A point on the ${c}$-axis does not move. That is ${pt(*g)}$."), ("Нугалаас дээр байгаа цэг хаашаа явах вэ?", "Where does a point on the fold line go?"), [f"Eq(-({g[1] if c == 'x' else g[0]}), {g[1] if c == 'x' else g[0]})"] + [f"Ne(-({q[1] if c == 'x' else q[0]}), {q[1] if c == 'x' else q[0]})" for q in qs if q != g])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хоёр цэгийн хоорондох зай", "Distance between two points"),
         ("Тэнхлэгийн хоёр талд байвал зайг нэмнэ, нэг талд байвал хасна.", "Add the distances if the points are on opposite sides of the axis, subtract if they are on the same side."),
         ("Хэвтээ эсвэл босоо шулуун дээрх хоёр цэгийн зайг олж, өгүүлбэрт хэрэглэх.", "Find distances along horizontal and vertical lines and use them in stories."),
         ("Ижил координатыг орхиод, нөгөө координатаар зайг олно.", "Leave the equal coordinate and use the other one."))


@E.kind("direct", 1, [((-8, 3), (2, 3)), ((4, -6), (4, 5)), ((-7, -1), (6, -1))])
def _(a, b):
    h = a[1] == b[1]
    u, v = (a[0], b[0]) if h else (a[1], b[1])
    d = abs(u - v)
    return P(f"${pt(*a)}$ ба ${pt(*b)}$ цэгийн хоорондох зайг олоорой.", f"Find the distance between ${pt(*a)}$ and ${pt(*b)}$.", m(d), [(m(abs(abs(u) - abs(v))), "subtracted-across-axis"), (m(d + 1), "dots-counted"), (m(-d), "sign-lost", ("Зай сөрөг байж болохгүй.", "A distance cannot be negative.")), (m(d - 1), "one-off")],
             (f"Тэнхлэг хүртэл ${abs(u)}$ ба ${abs(v)}$ нэгж, хоёр талд нь: ${abs(u)} + {abs(v)} = {d}$.", f"They are ${abs(u)}$ and ${abs(v)}$ units from the axis, on opposite sides: ${abs(u)} + {abs(v)} = {d}$."), ("Цэг бүрээс тэнхлэг хүртэл хэдэн нэгж вэ?", "How far is each point from the axis?"), [f"Eq({ab(f'{u} - ({v})')}, {d})"])


@E.kind("figure", 1, [((-5, -3), (-2, -3)), ((3, 5), (3, 1)), ((-5, 2), (4, 2))])
def _(a, b):
    h = a[1] == b[1]
    u, v = (a[0], b[0]) if h else (a[1], b[1])
    d = abs(u - v)
    opp = u * v < 0
    return P("$A$ ба $B$ цэгийн хоорондох зайг олоорой.", "How far apart are $A$ and $B$?", m(d), [(m(abs(u) + abs(v) if not opp else abs(abs(u) - abs(v))), "added-same-side" if not opp else "subtracted-across-axis"), (m(d + 1), "dots-counted"), (m(d - 1), "one-off")],
             (f"$A{pt(*a)}$, $B{pt(*b)}$. ${max(abs(u), abs(v))} {'+' if opp else '-'} {min(abs(u), abs(v))} = {d}$.",) * 2, ("Нэг цэгээс нөгөө рүү алхмаа тоолоорой.", "Count the steps from one point to the other."), [f"Eq({ab(f'{u} - ({v})')}, {d})"], fig=grid([(*a, "A"), (*b, "B")]))


@E.kind("reverse", 2, [((2, -1), 5, "v"), ((-3, 4), 6, "h"), ((1, -2), 4, "v")])
def _(a, d, k):
    x, y = a
    g = [(x, y - d), (x, y + d)] if k == "v" else [(x - d, y), (x + d, y)]
    w = [(x - d, y), (x + d, y)] if k == "v" else [(x, y - d), (x, y + d)]
    s, t = ("босоо", "vertical") if k == "v" else ("хэвтээ", "horizontal")
    z = [(x, -d), (x, d)] if k == "v" else [(-d, y), (d, y)]
    return P(f"$A{pt(x, y)}$ цэгийг дайрсан {s} шулуун дээр $A$ цэгээс ${d}$ нэгж зайтай хоёр цэг бий. Хоёуланг нь бичээрэй.", f"On the {t} line through $A{pt(x, y)}$ there are two points ${d}$ units from $A$. Write both.", pts2(*g),
             [(pts2(*w), "coordinates-swapped", (f"Эдгээр цэг {'хэвтээ' if k == 'v' else 'босоо'} шулуун дээр байна.", f"These points are on the {'horizontal' if k == 'v' else 'vertical'} line.")), (pts2(*z), "arith", ("Зайг тэнхлэгээс биш, $A$ цэгээс хэмжинэ.", "Measure from $A$, not from the axis.")), (p(*g[1]), "one-only")],
             (f"${y if k == 'v' else x} - {d} = {(y if k == 'v' else x) - d}$, ${y if k == 'v' else x} + {d} = {(y if k == 'v' else x) + d}$. Цэгүүд нь ${pt(*g[0])}$ ба ${pt(*g[1])}$.", f"${y if k == 'v' else x} - {d} = {(y if k == 'v' else x) - d}$ and ${y if k == 'v' else x} + {d} = {(y if k == 'v' else x) + d}$. The points are ${pt(*g[0])}$ and ${pt(*g[1])}$."),
             ("Хоёр чиглэлд явж болно.", "You can go in two directions."), [f"Eq({ab(f'{q[1] if k == chr(118) else q[0]} - ({y if k == chr(118) else x})')}, {d})" for q in g])


@E.kind("figure", 2, [([(-4, 3), (-4, -2), (2, -2), (2, 1)], 100), ([(-3, -4), (4, -4), (4, 2)], 200), ([(5, 4), (-1, 4), (-1, -3), (-5, -3)], 50)])
def _(path, u):
    ds = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(path, path[1:])]
    n = sum(ds)
    v = n * u
    T = lambda z: (f"${z}$ м", f"${z}$ m")
    return P(f"Зурагт Чимгээгийн гэрээсээ ($A$) сургууль ($B$) хүртэл явсан замыг тэмдэглэжээ. Нэг нэгж нь ${u}$ м. Тэр хэдэн метр явсан бэ?", f"The picture shows how Chimgee walked from home ($A$) to school ($B$). One unit is ${u}$ m. How many metres did she walk?", T(v),
             [(T(n), "scale-ignored", ("Нэг нэгж хэдэн метр болохыг анхаараарай.", "Notice how many metres one unit stands for.")), (T((n - ds[0]) * u), "part-missed"), (T((n + 1) * u), "dots-counted"), (T((n - 1) * u), "one-off")],
             (f"${' + '.join(map(str, ds))} = {n}$ нэгж, ${n} \\cdot {u} = {v}$ м.", f"${' + '.join(map(str, ds))} = {n}$ units and ${n} \\cdot {u} = {v}$ m."), ("Замын шулуун хэсэг бүрийн уртыг олоорой.", "Find the length of each straight part."), [f"Eq(({' + '.join(ab(f'{a[0]} - ({b[0]})') + ' + ' + ab(f'{a[1]} - ({b[1]})') for a, b in zip(path, path[1:]))})*{u}, {v})"], fig=grid([(*path[0], "A"), (*path[-1], "B")], [path]))


@E.kind("compare", 2, [((-5, 2), (3, 2), (1, -4), (1, 5)), ((-2, -6), (-2, -1), (-4, 3), (-1, 3)), ((4, -3), (4, 8), (-6, 0), (3, 0))])
def _(a, b, c, d):
    u, v = abs(a[0] - b[0]) + abs(a[1] - b[1]), abs(c[0] - d[0]) + abs(c[1] - d[1])
    big_, o = ("AB", "CD") if u > v else ("CD", "AB")
    f = lambda s, k: (f"${s}$, ${k}$ нэгжээр", f"${s}$, by ${k}$ unit{'' if k == 1 else 's'}")
    k = abs(u - v)
    t = [table([("Цэг", "Point")[i], *[f"${l}$" for l in "ABCD"]], [[("Координат", "Coordinates")[i], *[p(*q) for q in (a, b, c, d)]]]) for i in (0, 1)]
    return P(f"$AB$, $CD$ хэрчмийн аль нь хэдэн нэгжээр урт вэ?{t[0]}", f"Which segment is longer, $AB$ or $CD$, and by how many units?{t[1]}", f(big_, k),
             [(f(o, k), "arith", ("Хоёр уртаа дахин жишээрэй.", "Compare the two lengths again.")), (f(big_, k + 2), "arith"), (f(o, k + 1), "arith", ("Хоёр хэрчмийн уртыг дахин олж жишээрэй.", "Find both lengths again and compare them.")), (f(big_, u + v), "arith", ("Уртуудыг нэмэх биш, хасна.", "Subtract the lengths, do not add them."))],
             (f"$AB = {u}$, $CD = {v}$, ялгавар ${max(u, v)} - {min(u, v)} = {k}$.", f"$AB = {u}$ and $CD = {v}$. The difference is ${max(u, v)} - {min(u, v)} = {k}$."), ("Хэрчим бүрийн уртыг тусад нь олоорой.", "Find each length separately."), [f"Eq({ab(f'{a[0]} - ({b[0]})')} + {ab(f'{a[1]} - ({b[1]})')}, {u})", f"Eq({ab(f'{c[0]} - ({d[0]})')} + {ab(f'{c[1]} - ({d[1]})')}, {v})", f"Eq({max(u, v)} - {min(u, v)}, {k})"])


@E.kind("multi-step", 3, [((-4, 3), (2, 3)), ((5, -7), (5, 1)), ((-6, -2), (4, -2))])
def _(a, b):
    h = a[1] == b[1]
    x, y = (a[0] + b[0]) // 2, (a[1] + b[1]) // 2
    d = abs(a[0] - b[0]) + abs(a[1] - b[1])
    q = (d // 2, y) if h else (x, d // 2)
    r = (x + 1, y) if h else (x, y + 1)
    return P(f"${pt(*a)}$ ба ${pt(*b)}$ цэгийг холбосон хэрчмийн яг дунд байх цэгийн координатыг олоорой.", f"Find the point exactly halfway between ${pt(*a)}$ and ${pt(*b)}$.", p(x, y),
             [(p(*q), "arith", ("Хагас уртыг эхний цэгээс эхэлж тоолно.", "Count half the length from the first point, not from the axis.")), (p(y, x), "coordinates-swapped"), (p(*r), "one-off"), (p(-x, y) if h else p(x, -y), "sign-lost")],
             (f"Хэрчмийн урт ${d}$, хагас нь ${d//2}$. ${pt(*a)}$ цэгээс ${d//2}$ нэгж явбал ${pt(x, y)}$.", f"The segment is ${d}$ long and half of it is ${d//2}$. Going ${d//2}$ units from ${pt(*a)}$ gives ${pt(x, y)}$."), ("Хэрчмийн уртыг олоод хоёр хуваагаарай.", "Find the length and halve it."), [f"Eq({x} - ({a[0]}), {b[0]} - ({x}))", f"Eq({y} - ({a[1]}), {b[1]} - ({y}))"])


@E.kind("modelling", 2, [(12, -5), (9, -14), (20, -8)])
def _(u, v):
    d = u - v
    T = lambda z: (f"${z}$ м", f"${z}$ m")
    return P(f"$x$ тэнхлэг нь нуурын гадаргуу, нэг нэгж нь $1$ м. Шувуу $(3,\\ {u})$, загас $(3,\\ {v})$ цэгт байна. Тэдний хооронд хэдэн метр вэ?", f"The $x$-axis is the surface of a lake and one unit is $1$ m. A bird is at $(3,\\ {u})$ and a fish is at $(3,\\ {v})$. How many metres apart are they?", T(d),
             [(T(abs(u + v)), "subtracted-across-axis"), (T(u), "part-missed", ("Энэ нь зөвхөн усны гадаргуу хүртэлх зай.", "That is only the distance to the surface.")), (T(d + 3), "coordinates-swapped", ("Ижил координат зайнд нөлөөлөхгүй.", "The equal coordinate does not matter for the distance.")), (T(d + 1), "dots-counted")],
             (f"Шувуу гадаргуугаас дээш ${u}$ м, загас доош ${-v}$ м: ${u} + {-v} = {d}$ м.", f"The bird is ${u}$ m above the surface and the fish ${-v}$ m below: ${u} + {-v} = {d}$ m."), ("Усны гадаргуу хоёрын хооронд байна.", "The surface is between them."), [f"Eq({ab(f'{u} - ({v})')}, {d})"])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, ("Координатаар өгсөн дүрс", "Shapes given by coordinates"),
          ("Талын уртыг оройнуудын координатаас олоод томьёонд орлуулна.", "Find the sides from the coordinates of the vertices, then use the formula."),
          ("Дутуу оройг олох, периметр ба талбай бодох.", "Find a missing vertex, a perimeter and an area."),
          ("Хэвтээ талын уртыг $x$ координатаар, босоо талынхыг $y$ координатаар олно.", "Use the $x$-coordinates for a horizontal side and the $y$-coordinates for a vertical one."))


@Fp.kind("figure", 1, [((-3, 4), (2, 4), (2, -2)), ((-4, 1), (-4, -3), (3, -3)), ((1, 3), (-5, 3), (-5, -2))])
def _(a, b, c):
    d = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
    return P("$A$, $B$, $C$ нь тэгш өнцөгтийн гурван орой. Дөрөв дэх оройн координатыг бичээрэй.", "$A$, $B$ and $C$ are three vertices of a rectangle. Write the coordinates of the fourth vertex.", p(*d),
             [(p(d[1], d[0]), "coordinates-swapped"), (p(-d[0], d[1]), "sign-lost"), (p(d[0], -d[1]), "sign-lost"), (p(d[0] + 1, d[1]), "one-off")],
             (f"$A{pt(*a)}$, $C{pt(*c)}$. Дөрөв дэх орой нэг оройтой ижил $x$, нөгөөтэй нь ижил $y$ координаттай: ${pt(*d)}$.", f"$A{pt(*a)}$ and $C{pt(*c)}$. The fourth vertex shares its $x$ with one of them and its $y$ with the other: ${pt(*d)}$."), ("Тэгш өнцөгтийг гүйцээж зураарай.", "Complete the rectangle."), [f"Eq({d[0]} - ({a[0]}), {c[0]} - ({b[0]}))", f"Eq({d[1]} - ({a[1]}), {c[1]} - ({b[1]}))"], fig=grid([(*a, "A"), (*b, "B"), (*c, "C")], [[a, b, c]]))


@Fp.kind("multi-step", 2, [(-3, 4, -2, 3), (-6, -1, 1, 5), (2, 9, -7, -3)])
def _(x0, x1, y0, y1):
    w, h = x1 - x0, y1 - y0
    vs = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    return P(f"Тэгш өнцөгтийн оройнууд {', '.join(p(*q) for q in vs)}. Периметрийг олоорой.", f"A rectangle has vertices {', '.join(p(*q) for q in vs)}. Find its perimeter.", m(2 * (w + h)),
             [(m(w + h), "half-perimeter"), (m(w * h), "area-for-perimeter"), (m(2 * (abs(abs(x1) - abs(x0)) + abs(abs(y1) - abs(y0)))), "subtracted-across-axis") if x0 * x1 < 0 else (m(2 * (abs(x0) + abs(x1) + abs(y0) + abs(y1))), "added-same-side"), (m(2 * (w + h) + 4), "dots-counted")],
             (f"Талууд ${w}$ ба ${h}$. $2 \\cdot ({w} + {h}) = {2*(w+h)}$.", f"The sides are ${w}$ and ${h}$. $2 \\cdot ({w} + {h}) = {2*(w+h)}$."), ("Нэг хэвтээ, нэг босоо талын уртыг олоорой.", "Find one horizontal and one vertical side."), [f"Eq(2*({ab(f'{x1} - ({x0})')} + {ab(f'{y1} - ({y0})')}), {2*(w+h)})"])


@Fp.kind("figure", 2, [([(-4, -3), (3, -3), (3, 0), (-1, 0), (-1, 4), (-4, 4)], (3, 7), (4, 3)), ([(-5, 4), (4, 4), (4, 1), (1, 1), (1, -2), (-5, -2)], (6, 6), (3, 3)), ([(-2, -4), (3, -4), (3, 5), (0, 5), (0, -1), (-2, -1)], (3, 9), (2, 3))])
def _(vs, r1, r2):
    s = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(vs, vs[1:] + vs[:1]))) // 2
    per = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(vs, vs[1:] + vs[:1]))
    a, b = r1[0] * r1[1], r2[0] * r2[1]
    W_, H_ = max(v[0] for v in vs) - min(v[0] for v in vs), max(v[1] for v in vs) - min(v[1] for v in vs)
    assert a + b == s
    sh = "+".join(f"({q[0]}*({r[1]}) - ({r[0]})*({q[1]}))" for q, r in zip(vs, vs[1:] + vs[:1]))
    return P("Зургийн дүрсийн талбайг олоорой. Нэг нүдний талбай $1$ кв нэгж.", "Find the area of the figure. One grid square has area $1$ square unit.", m(s),
             [(m(W_ * H_), "arith", ("Дутуу хэсгийн талбайг хасаагүй байна.", "The missing corner was not taken away.")), (m(per), "perimeter-for-area"), (m(a), "part-missed"), (m(b), "part-missed")],
             (f"Хоёр тэгш өнцөгтөд хуваана: ${r1[0]} \\cdot {r1[1]} + {r2[0]} \\cdot {r2[1]} = {a} + {b} = {s}$.", f"Split it into two rectangles: ${r1[0]} \\cdot {r1[1]} + {r2[0]} \\cdot {r2[1]} = {a} + {b} = {s}$."), ("Дүрсийг хоёр тэгш өнцөгтөд хуваагаарай.", "Split the figure into two rectangles."), [f"Eq(Abs({sh})/2, {s})"], fig=grid([], [[*vs, vs[0]]]))


@Fp.kind("figure", 2, [((-3, -2), (3, -2), (-3, 3)), ((4, 4), (4, -4), (-2, -4)), ((-5, 3), (3, 3), (-5, -2))])
def _(a, b, c):
    ds = [abs(q[0] - r[0]) + abs(q[1] - r[1]) for q, r in ((a, b), (a, c), (b, c)) if q[0] == r[0] or q[1] == r[1]]
    u, v = ds
    s = u * v // 2
    return P("$ABC$ тэгш өнцөгт гурвалжны талбайг олоорой. Нэг нүдний талбай $1$ кв нэгж.", "Find the area of right triangle $ABC$. One grid square has area $1$ square unit.", m(s), [(m(u * v), "half-forgotten"), (m(u + v), "arith", ("Талуудыг нэмэх биш, үржүүлнэ.", "Multiply the sides, do not add them.")), (m(s + u // 2), "dots-counted"), (m(s - 1), "arith")],
             (f"Тэгш өнцөг үүсгэсэн талууд ${u}$ ба ${v}$: $\\frac{{{u} \\cdot {v}}}{{2}} = {s}$.", f"The sides at the right angle are ${u}$ and ${v}$: $\\frac{{{u} \\cdot {v}}}{{2}} = {s}$."), ("Гурвалжныг тэгш өнцөгт болгож гүйцээгээрэй.", "Complete the triangle to a rectangle."), [f"Eq(Rational({u}*{v}, 2), {s})", f"Eq(Abs(({b[0]}-({a[0]}))*({c[1]}-({a[1]})) - ({c[0]}-({a[0]}))*({b[1]}-({a[1]})))/2, {s})"], fig=grid([(*a, "A"), (*b, "B"), (*c, "C")], [[a, b, c, a]]))


@Fp.kind("reverse", 3, [((-3, -2), 7, 35), ((-1, 1), 6, 24), ((2, -5), 4, 32)])
def _(a, w, s):
    h = s // w
    b = (a[0] + w, a[1])
    c = (b[0], b[1] + h)
    return P(f"$A{pt(*a)}$, $B{pt(*b)}$ нь $ABCD$ тэгш өнцөгтийн орой. Талбай нь ${s}$, $C$ нь $B$ цэгийн дээр байрлана. $C$ цэгийн координатыг олоорой.", f"$A{pt(*a)}$ and $B{pt(*b)}$ are vertices of rectangle $ABCD$. Its area is ${s}$ and $C$ is above $B$. Find the coordinates of $C$.", p(*c),
             [(p(b[0], h), "arith", ("Өндрийг $x$ тэнхлэгээс биш, $B$ цэгээс тоолно.", "Count the height from $B$, not from the $x$-axis.")), (p(b[0], b[1] - h), "wrong-direction"), (p(a[0], a[1] + h), "wrong-point", ("Энэ нь $D$ орой.", "That is vertex $D$.")), (p(c[1], c[0]), "coordinates-swapped")],
             (f"$AB = {w}$, $BC = {s} \\div {w} = {h}$. $B$ цэгээс дээш ${h}$ нэгж: ${pt(*c)}$.", f"$AB = {w}$ and $BC = {s} \\div {w} = {h}$. Going up ${h}$ from $B$ gives ${pt(*c)}$."), ("Эхлээд $AB$ талын уртыг олоорой.", "Find the length of $AB$ first."), [f"Eq(({b[0]} - ({a[0]}))*({c[1]} - ({b[1]})), {s})"])


@Fp.kind("reverse", 3, [((-1, 2), (3, 2), -1), ((-4, -3), (1, -3), 1), ((-2, 5), (4, 5), -1)])
def _(a, b, s):
    w = b[0] - a[0]
    g = [(a[0], a[1] + s * w), (b[0], b[1] + s * w)]
    o = [(a[0], a[1] - s * w), (b[0], b[1] - s * w)]
    z = [(a[0], s * w), (b[0], s * w)]
    k = [(a[0], a[1] + s * (w - 1)), (b[0], b[1] + s * (w - 1))]
    return P(f"Квадратын хоёр орой ${pt(*a)}$ ба ${pt(*b)}$. Нөгөө хоёр нь эдгээрээс {'доор' if s < 0 else 'дээр'} байрлана. Тэр хоёр оройг бичээрэй.", f"Two vertices of a square are ${pt(*a)}$ and ${pt(*b)}$. The other two are {'below' if s < 0 else 'above'} them. Write the other two vertices.", pts2(*g),
             [(pts2(*o), "wrong-direction"), (pts2(*z), "arith", ("Талын уртыг $x$ тэнхлэгээс биш, өгсөн оройгоос тоолно.", "Count the side from the given vertices, not from the $x$-axis.")), (pts2(*k), "one-off")],
             (f"Талын урт ${w}$. $y$ координат ${a[1]} {'-' if s < 0 else '+'} {w} = {a[1] + s*w}$: ${pt(*g[0])}$ ба ${pt(*g[1])}$.", f"The side is ${w}$ long. The $y$-coordinate is ${a[1]} {'-' if s < 0 else '+'} {w} = {a[1] + s*w}$: ${pt(*g[0])}$ and ${pt(*g[1])}$."), ("Квадратын бүх тал тэнцүү.", "All the sides of a square are equal."), [f"Eq({b[0]} - ({a[0]}), Abs({a[1]} - ({g[0][1]})))"])


@Fp.kind("open", 3, [([(-3, 0), (0, 3), (3, 0), (0, -3)], 0), ([(-4, -1), (-2, 2), (3, 2), (4, -1)], 1), ([(-3, -2), (-1, 1), (4, 1), (2, -2)], 2)])
def _(vs, i):
    N = [("квадрат", "square"), ("трапец", "trapezoid"), ("параллелограмм", "parallelogram"), ("тэгш өнцөгт", "rectangle")]
    good = N[i]
    dv = [(b[0] - a[0], b[1] - a[1]) for a, b in zip(vs, vs[1:] + vs[:1])]
    cr = lambda u, v: f"({u[0]})*({v[1]}) - ({u[1]})*({v[0]})"
    ck = [[f"Eq(({dv[0][0]})*({dv[1][0]}) + ({dv[0][1]})*({dv[1][1]}), 0)", f"Eq(({dv[0][0]})**2 + ({dv[0][1]})**2, ({dv[1][0]})**2 + ({dv[1][1]})**2)"], [f"Eq({cr(dv[1], dv[3])}, 0)", f"Ne({cr(dv[0], dv[2])}, 0)"], [f"Eq({cr(dv[1], dv[3])}, 0)", f"Eq({cr(dv[0], dv[2])}, 0)", f"Ne(({dv[0][0]})*({dv[1][0]}) + ({dv[0][1]})*({dv[1][1]}), 0)"]][i]
    why = [("Дөрвөн тал тэнцүү, булан бүр тэгш өнцөг. Энэ бол хазайлгасан квадрат.", "The four sides are equal and every corner is a right angle. It is a tilted square."), ("Зөвхөн хэвтээ хоёр тал параллель, урт нь өөр.", "Only the two horizontal sides are parallel, and they have different lengths."), ("Эсрэг талууд хос хосоороо параллель, тэгш өнцөг байхгүй.", "Both pairs of opposite sides are parallel and there are no right angles.")][i]
    return P(f"Дөрвөлжин тортой цаасан дээр {', '.join(p(*q) for q in vs)} цэгийг дарааллаар нь холбоод, битүү дүрс үүсгэв. Энэ ямар дөрвөн өнцөгт вэ? Хамгийн тохирох нэрийг бичээрэй.", f"On squared paper the points {', '.join(p(*q) for q in vs)} are joined in order to make a closed figure. What kind of quadrilateral is it? Give the most exact name.", good,
             [(n, "wrong-shape") for n in N if n != good], why, ("Өөрөө зураад, параллель талуудыг хайгаарай.", "Draw it and look for parallel sides."), ck)


@Fp.kind("modelling", 3, [([(-4, -2), (3, -2), (3, 3), (-4, 3)], 10, 6000), ([(-5, -4), (1, -4), (1, 4), (-5, 4)], 5, 8000), ([(-2, -1), (4, -1), (4, 3), (-2, 3)], 20, 5000)])
def _(vs, u, c):
    w, h = vs[1][0] - vs[0][0], vs[2][1] - vs[1][1]
    per = 2 * (w + h)
    v = per * u * c
    T = lambda z: (f"${big(z)}$ төгрөг", f"${big(z)}$ tugriks")
    return P(f"Зурагт хашааны хилийг үзүүлэв. Нэг нэгж нь ${u}$ м. Хашаа барих ажил $1$ метрт ${c}$ төгрөг бол бүгд хэдэн төгрөг болох вэ?", f"The picture shows the edge of a yard. One unit is ${u}$ m. Building the fence costs ${c}$ tugriks for $1$ m. How much does the whole fence cost?", T(v),
             [(T(per * c), "scale-ignored", ("Нэг нэгж хэдэн метр болохыг анхаараарай.", "Notice how many metres one unit stands for.")), (T((w + h) * u * c), "half-perimeter"), (T(w * h * u * c), "area-for-perimeter"), (T(per * u), "part-missed", ("Энэ нь хашааны урт метрээр.", "That is the length of the fence in metres."))],
             (f"Периметр $2 \\cdot ({w} + {h}) = {per}$ нэгж буюу ${per} \\cdot {u} = {per*u}$ м. ${per*u} \\cdot {c} = {big(v)}$ төгрөг.", f"The perimeter is $2 \\cdot ({w} + {h}) = {per}$ units, which is ${per} \\cdot {u} = {per*u}$ m. ${per*u} \\cdot {c} = {big(v)}$ tugriks."), ("Эхлээд хашааны бодит уртыг метрээр олоорой.", "First find the real length of the fence in metres."), [f"Eq(2*({ab(f'{vs[1][0]} - ({vs[0][0]})')} + {ab(f'{vs[2][1]} - ({vs[1][1]})')})*{u}*{c}, {v})"], fig=grid([], [[*vs, vs[0]]]))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Хөдөлгөөн, график, зүй тогтол", "Movement, graphs and patterns"),
         ("Нөхцөлийг цэг, координат болгож бичээд алхам алхмаар бодно.", "Turn the story into points and coordinates, then go step by step."),
         ("Координатыг хөдөлгөөн, график, оньсогод хэрэглэх.", "Use coordinates for movements, graphs and puzzles."),
         ("Бүдүүвч зураг зурвал алдаа багасна.", "A rough sketch helps to avoid mistakes."))
WAY = {"R": ("баруун", "right", 1, 0), "L": ("зүүн", "left", -1, 0), "U": ("дээш", "up", 0, 1), "D": ("доош", "down", 0, -1)}


@G.kind("figure", 2, [((0, 0), "R3 U2 L5 D6"), ((-2, 1), "D4 R6 U1 L1"), ((4, -3), "L7 U5 R2 D3")])
def _(a, c):
    st = [(s[0], int(s[1:])) for s in c.split()]
    x, y = a
    trail = [a]
    for d, n in st:
        x, y = x + WAY[d][2] * n, y + WAY[d][3] * n
        trail.append((x, y))
    t = [table([("Чиглэл", "Direction")[k], *[WAY[d][k] for d, n in st]], [[("Нэгж", "Units")[k], *[m(n) for d, n in st]]]) for k in (0, 1)]
    good = p(x, y)
    w = clean([(p(*trail[-2]), "part-missed", ("Сүүлчийн тушаалыг биелүүлээгүй байна.", "The last command was not carried out.")), (p(y, x), "coordinates-swapped"), (p(-x, y), "sign-lost"), (p(x, -y), "sign-lost"), (p(x + 1, y), "one-off")], good)
    dx, dy = " ".join(f"{'+' if WAY[d][2] > 0 else '-'} {n}" for d, n in st if WAY[d][2]), " ".join(f"{'+' if WAY[d][3] > 0 else '-'} {n}" for d, n in st if WAY[d][3])
    return P(f"Робот ${pt(*a)}$ цэгээс хөдөлж, тушаалуудыг зүүнээс баруун тийш дарааллаар нь биелүүлэв.{t[0]}Робот ямар цэгт зогсох вэ?", f"A robot starts at ${pt(*a)}$ and follows the commands from left to right.{t[1]}At which point does it stop?", good, w,
             (f"$x$: ${a[0]} {dx} = {x}$. $y$: ${a[1]} {dy} = {y}$.", f"$x$: ${a[0]} {dx} = {x}$. $y$: ${a[1]} {dy} = {y}$."), ("Хэвтээ ба босоо хөдөлгөөнийг тусад нь тооцоорой.", "Keep track of the horizontal and vertical moves separately."), [f"Eq({a[0]} {dx}, {x})", f"Eq({a[1]} {dy}, {y})"])


@G.kind("reverse", 2, [((-1, 2), -4, 3), ((2, -3), 6, -5), ((-5, -1), -2, -4)])
def _(e, dx, dy):
    a = (e[0] - dx, e[1] - dy)
    return P(f"Цэгийг {move(dx, dy)[0]} нэгж шилжүүлэхэд ${pt(*e)}$ цэгт очив. Анхны цэгийн координатыг олоорой.", f"A point was moved {move(dx, dy)[1]} and landed at ${pt(*e)}$. Find where it started.", p(*a),
             [(p(e[0] + dx, e[1] + dy), "wrong-direction", ("Буцахдаа эсрэг чиглэлд явна.", "To go back, move in the opposite directions.")), (p(e[0] - dx, e[1] + dy), "wrong-direction"), (p(e[0] + dx, e[1] - dy), "wrong-direction"), (p(a[1], a[0]), "coordinates-swapped")],
             (f"Буцаж явна: {move(-dx, -dy)[0]} нэгж. ${pt(*a)}$ цэгт очно.", f"Go back: {move(-dx, -dy)[1]}. That gives ${pt(*a)}$."), ("Шилжилтийг эсрэгээр нь хийгээрэй.", "Undo the moves."), [f"Eq({a[0]} + ({dx}), {e[0]})", f"Eq({a[1]} + ({dy}), {e[1]})"])


@G.kind("figure", 2, [((10, 30, 40, 40, 70, 80), 1, 4), ((60, 50, 30, 30, 20, 0), 0, 2), ((0, 20, 50, 60, 60, 90), 2, 5)])
def _(ys, i, j):
    d = abs(ys[j] - ys[i])
    f = tuple(plane(x=(0, 6), y=(0, 100), data=True, xStep=1, yStep=10, xLabel=("Хугацаа (минут)", "Time (minutes)")[k], yLabel=("Ус (литр)", "Water (litres)")[k], points=list(enumerate(ys)), paths=[list(enumerate(ys))]) for k in (0, 1))
    T = lambda z: (f"${z}$ литр", f"${z}$ litres")
    up = ys[j] > ys[i]
    at = lambda t: (f"Энэ нь ${t}$ {'дахь' if t in (2, 5) else 'дэх'} минутын усны хэмжээ.", f"That is the amount at minute ${t}$.") if t else ("Энэ нь эхэнд байсан усны хэмжээ.", "That is the amount at the start.")
    return P(f"График савны усыг минут тутам харуулна. ${i}$ минутаас ${j}$ минут хүртэл ус хэдэн литрээр {'нэмэгдсэн' if up else 'багассан'} бэ?", f"The graph shows the water in a tank minute by minute. By how many litres did it {'go up' if up else 'go down'} from minute ${i}$ to minute ${j}$?", T(d),
             [(T(ys[j]), "part-missed", at(j)), (T(ys[i]), "part-missed", at(i)), (T(d + 10), "one-off", ("Босоо тэнхлэгийн нэг хуваариар зөрсөн байна.", "It is one mark on the vertical axis out.")), (T(j - i), "coordinates-swapped", ("Энэ нь минутын тоо.", "That is the number of minutes."))],
             (f"График ${pt(i, ys[i])}$ ба ${pt(j, ys[j])}$ цэгийг дайрна. ${max(ys[i], ys[j])} - {min(ys[i], ys[j])} = {d}$ литр.", f"The graph passes through ${pt(i, ys[i])}$ and ${pt(j, ys[j])}$. ${max(ys[i], ys[j])} - {min(ys[i], ys[j])} = {d}$ litres."), ("Хоёр цэгийн босоо тэнхлэг дэх утгыг уншаарай.", "Read the vertical value of both points."), [f"Eq(Abs({ys[j]} - {ys[i]}), {d})"], fig=f)


@G.kind("figure", 3, [((-5, -4), 2, 1, 7), ((-4, 5), 1, -2, 8), ((5, 4), -2, -1, 6)])
def _(a, dx, dy, n):
    qs = [(a[0] + dx * k, a[1] + dy * k) for k in range(4)]
    v = (a[0] + dx * (n - 1), a[1] + dy * (n - 1))
    return P(f"Дөрвөн цэгийг нэг зүй тогтлоор тавьжээ. $A$ нь эхнийх. Зүй тогтлыг үргэлжлүүлбэл ${n}$ дахь цэг ямар координаттай вэ?".replace(f"${n}$ дахь", f"${n}$ {'дэх' if n == 1 else 'дахь'}"), f"Four points follow a pattern, and $A$ is the first. If the pattern continues, what are the coordinates of point number ${n}$?", p(*v),
             [(p(v[0] + dx, v[1] + dy), "one-off", (f"Эхний цэгээс ${n}$ биш, ${n-1}$ удаа шилжинэ.", f"There are ${n-1}$ moves from the first point, not ${n}$.")), (p(v[0] - dx, v[1] - dy), "one-off", ("Нэг удаа дутуу шилжжээ.", "One move is missing.")), (p(v[1], v[0]), "coordinates-swapped"), (p(v[0], v[1] + 1), "one-off")],
             (f"Цэг бүр {move(dx, dy)[0]} нэгж шилжинэ. Эхний цэгээс ${n-1}$ удаа шилжвэл ${pt(*v)}$.", f"Each point is {move(dx, dy)[1]} from the one before. After ${n-1}$ moves from the first point we reach ${pt(*v)}$."), ("Нэг цэгээс дараагийнх руу хэрхэн шилжиж байна вэ?", "How do you get from one point to the next?"), [f"Eq({a[0]} + ({dx})*{n-1}, {v[0]})", f"Eq({a[1]} + ({dy})*{n-1}, {v[1]})"], fig=grid([(*qs[0], "A"), *qs[1:]]))


@G.kind("multi-step", 3, [(-3, 6), (4, -8), (-5, -10)])
def _(x, y):
    q = quad(x, y)
    return P(f"Эрдэнэс {qm(q)} мөчид нуугдсан. $y$ тэнхлэг хүртэл ${abs(x)}$ нэгж, $x$ тэнхлэг хүртэл үүнээс хоёр дахин хол. Эрдэнэсийн координатыг олоорой.", f"A treasure is hidden in quadrant {qm(q)}. It is ${abs(x)}$ units from the $y$-axis and twice as far from the $x$-axis. Find its coordinates.", p(x, y),
             [(p(sgn(x) * abs(y), sgn(y) * abs(x)), "coordinates-swapped", ("$x$ тэнхлэг хүртэлх зай нь $y$ координатыг өгнө.", "The distance to the $x$-axis gives the $y$-coordinate.")), (p(-x, y), "sign-lost"), (p(x, -y), "sign-lost"), (p(x, sgn(y) * (abs(x) + 2)), "arith", ("Хоёроор илүү биш, хоёр дахин хол.", "Twice as far, not two more."))],
             (f"$y$ тэнхлэг хүртэл ${abs(x)}$ тул $x = {x}$. $2 \\cdot {abs(x)} = {abs(y)}$ тул $y = {y}$.", f"It is ${abs(x)}$ from the $y$-axis, so $x = {x}$. Since $2 \\cdot {abs(x)} = {abs(y)}$, $y = {y}$."), ("$x$ тэнхлэг хүртэлх зайг аль координат өгдөг вэ?", "Which coordinate gives the distance to the $x$-axis?"), [f"Eq(2*Abs({x}), Abs({y}))", f"{x} {'>' if x > 0 else '<'} 0", f"{y} {'>' if y > 0 else '<'} 0"])


@G.kind("figure", 3, [((-4, 2), (3, -3), (1, 4)), ((4, 3), (-3, 1), (-2, -4)), ((-2, -4), (5, 4), (2, 0))])
def _(a, b, c):
    f = lambda u, v: abs(u[0] - v[0]) + abs(u[1] - v[1])
    u, v = f(a, c), f(b, c)
    k = abs(u - v)
    assert k
    n, o = ("A", "B") if u < v else ("B", "A")
    F_ = lambda s, z: (f"${s}$, ${z}$ нэгжээр", f"${s}$, by ${z}$ unit{'' if z == 1 else 's'}")
    return P("Зам зөвхөн торны шугамаар явна. $A$, $B$ айлын аль нь $C$ дэлгүүрт хэдэн нэгжээр ойр вэ?", "Roads run only along the grid lines. Which home, $A$ or $B$, is nearer to shop $C$, and by how many units?", F_(n, k),
             [(F_(o, k), "arith", ("Зам нь богино айл ойр байна.", "The home with the shorter road is nearer.")), (F_(n, k + 1), "one-off"), (F_(n, k + 2), "arith"), (F_(o, k + 1), "arith")],
             (f"$A$-аас $C$ хүртэл ${abs(a[0]-c[0])} + {abs(a[1]-c[1])} = {u}$, $B$-ээс $C$ хүртэл ${abs(b[0]-c[0])} + {abs(b[1]-c[1])} = {v}$ нэгж.", f"From $A$ to $C$: ${abs(a[0]-c[0])} + {abs(a[1]-c[1])} = {u}$. From $B$ to $C$: ${abs(b[0]-c[0])} + {abs(b[1]-c[1])} = {v}$."), ("Хэвтээ ба босоо алхмыг нэмээрэй.", "Add the horizontal and vertical steps."), [f"Eq({ab(f'{a[0]} - ({c[0]})')} + {ab(f'{a[1]} - ({c[1]})')}, {u})", f"Eq({ab(f'{b[0]} - ({c[0]})')} + {ab(f'{b[1]} - ({c[1]})')}, {v})", f"Eq({max(u, v)} - {min(u, v)}, {k})"], fig=grid([(*a, "A"), (*b, "B"), (*c, "C")]))


# ---------------------------------------------------------------- H
H = Part("H", 2, ("Алдаа олж засах", "Find and correct the mistake"),
         ("Алдааг олж, асуусан зөв хариуг бичнэ.", "Find what went wrong and write the correct answer that is asked for."),
         ("Координат, хувиргалт, зай дээрх түгээмэл алдааг таньж засах.", "Recognise and correct common mistakes with coordinates, reflections and distances."),
         ("Зураг зураад хариуг нь шалгаарай.", "Check the answer with a sketch."))


@H.kind("find-the-mistake", 1, [("Батаа", "Bataa", (2, -4)), ("Солонго", "Solongo", (-5, 3)), ("Уянга", "Uyanga", (-2, -4))])
def _(nm, ne, q):
    x, y = q
    return P(f"{nm} $K$ цэгийн координатыг ${pt(y, x)}$ гэж уншжээ. Зөв координатыг бичээрэй.", f"{ne} read the coordinates of point $K$ as ${pt(y, x)}$. Write the correct coordinates.", p(x, y), [(p(y, x), "coordinates-swapped"), (p(-x, y), "sign-lost"), (p(x, -y), "sign-lost")],
             (f"{nm} босоо чиглэлийг түрүүлж бичжээ. Хэвтээ нь ${x}$, босоо нь ${y}$: ${pt(x, y)}$.", f"{ne} wrote the vertical number first. Across is ${x}$ and up or down is ${y}$: ${pt(x, y)}$."), ("Аль чиглэлийг түрүүлж бичдэг вэ?", "Which direction is written first?"), [f"Ne({x}, {y})", f"{x} {'>' if x > 0 else '<'} 0", f"{y} {'>' if y > 0 else '<'} 0"], fig=grid([(x, y, "K")]))


@H.kind("find-the-mistake", 2, [("Тэргэл", "Tergel", (-5, 4), (3, 4)), ("Энэрэл", "Enerel", (2, -3), (2, 9)), ("Сувд", "Suvd", (-1, 6), (7, 6))])
def _(nm, ne, a, b):
    h = a[1] == b[1]
    u, v = (a[0], b[0]) if h else (a[1], b[1])
    M, n = max(abs(u), abs(v)), min(abs(u), abs(v))
    return P(f"{nm} ${pt(*a)}$ ба ${pt(*b)}$ цэгийн хоорондох зайг ${M} - {n} = {M-n}$ гэж олжээ. Зөв зайг олоорой.", f"{ne} found the distance between ${pt(*a)}$ and ${pt(*b)}$ like this: ${M} - {n} = {M-n}$. Find the correct distance.", m(M + n), [(m(M - n), "subtracted-across-axis"), (m(M + n + 1), "dots-counted"), (m(M + n - 1), "one-off"), (m(-(M + n)), "sign-lost")],
             (f"Цэгүүд тэнхлэгийн хоёр талд байгаа тул нэмнэ: ${M} + {n} = {M+n}$.", f"The points are on opposite sides of the axis, so add: ${M} + {n} = {M+n}$."), ("Хоёр цэгийн хооронд тэнхлэг бий юу?", "Is there an axis between the two points?"), [f"Eq({ab(f'{u} - ({v})')}, {M+n})", f"Ne({M-n}, {M+n})"])


@H.kind("find-the-mistake", 2, [("Ариунаа", "Ariunaa", (3, 7), "x"), ("Ганзориг", "Ganzorig", (-2, 6), "y"), ("Номин", "Nomin", (-8, -5), "x")])
def _(nm, ne, a, c):
    x, y = a
    r, w = ((x, -y), (-x, y)) if c == "x" else ((-x, y), (x, -y))
    return P(f"{nm} ${pt(x, y)}$ цэгийг ${c}$ тэнхлэгийн хувьд тэгш хэмтэй хувиргаад ${pt(*w)}$ гэж бичив. Зөв хариуг бичээрэй.", f"{ne} reflected ${pt(x, y)}$ across the ${c}$-axis and wrote ${pt(*w)}$. Write the correct answer.", p(*r), [(p(*w), "wrong-axis-reflected"), (p(-x, -y), "both-reflected"), (p(y, x), "coordinates-swapped")],
             (f"{nm} нөгөө тэнхлэгийн хувьд хувиргажээ. ${c}$ тэнхлэгийн хувьд ${'y' if c == 'x' else 'x'}$-ийн тэмдэг солигдоно: ${pt(*r)}$.", f"{ne} used the other axis. Across the ${c}$-axis the sign of ${'y' if c == 'x' else 'x'}$ changes: ${pt(*r)}$."), (f"${c}$ тэнхлэгээр нугалбал цэг хаана буух вэ?", f"Where does the point land if you fold along the ${c}$-axis?"), [f"Eq({r[0]}, {'-' if c == 'y' else ''}({x}))", f"Eq({r[1]}, {'-' if c == 'x' else ''}({y}))"])


@H.kind("find-the-mistake", 2, [(((-3, 2), (2, 2)), 6), (((1, -4), (1, 3)), 8), (((-4, -1), (-1, -1)), 4)])
def _(s, w):
    a, b = s
    d = abs(a[0] - b[0]) + abs(a[1] - b[1])
    h = a[1] == b[1]
    dots = [(x, a[1]) for x in range(a[0], b[0] + 1)] if h else [(a[0], y) for y in range(a[1], b[1] + 1)]
    return P(f"Хулан хэрчим дээр ${w}$ цэг тоолоод, урт нь ${w}$ нэгж гэв. Зөв уртыг бичээрэй.", f"Khulan counted ${w}$ dots on the segment and said it is ${w}$ units long. Write the correct length.", m(d), [(m(w), "dots-counted"), (m(w + 1), "one-off"), (m(d - 1), "one-off")],
             (f"${w}$ цэгийн хооронд ${d}$ алхам байна.", f"Between ${w}$ dots there are ${d}$ steps."), ("Эхний цэгээс сүүлийнх хүртэл хэдэн алхам вэ?", "How many steps are there from the first dot to the last?"), [f"Eq({ab(f'{a[0]} - ({b[0]})')} + {ab(f'{a[1]} - ({b[1]})')}, {d})", f"Eq({len(dots)}, {w})"], fig=grid(dots, [[a, b]]))


@H.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    q, g, bad, why, ck = [
        (("«Хавтгайн цэг бүр дөрвөн мөчийн аль нэгэнд ордог» гэж Анхаа хэлэв. Энэ буруу болохыг $x$ координат нь $4$ байх цэгээр харуулаарай. Тэр цэгийг бичээрэй.", "Ankhaa said: “Every point of the plane is in one of the four quadrants.” Show that this is wrong with a point whose $x$-coordinate is $4$. Write that point."), (4, 0), [(0, 4), (4, 4), (-4, 0)], ("$(4,\\ 0)$ цэг тэнхлэг дээр байгаа тул аль ч мөчид орохгүй.", "$(4,\\ 0)$ is on an axis, so it is in no quadrant."), ["Eq(4*0, 0)"]),
        (("«$x$ ба $y$ координатын байрыг солиход цэг үргэлж өөр газар очно» гэж Анхаа хэлэв. Энэ буруу болохыг $x$ координат нь $-3$ байх цэгээр харуулаарай. Тэр цэгийг бичээрэй.", "Ankhaa said: “If you swap the $x$ and $y$ coordinates, the point always moves.” Show that this is wrong with a point whose $x$-coordinate is $-3$. Write that point."), (-3, -3), [(-3, 3), (-3, 0), (3, -3)], ("$(-3,\\ -3)$ цэгийн координатыг солиход өөрөө гарна.", "Swapping the coordinates of $(-3,\\ -3)$ gives the same point."), ["Eq(solve(y - (-3), y)[0], -3)"]),
        (("«Цэгийг $y$ тэнхлэгийн хувьд тэгш хэмтэй хувиргахад үргэлж хөдөлдөг» гэж Анхаа хэлэв. Энэ буруу болохыг $y$ координат нь $5$ байх цэгээр харуулаарай. Тэр цэгийг бичээрэй.", "Ankhaa said: “A point always moves when it is reflected across the $y$-axis.” Show that this is wrong with a point whose $y$-coordinate is $5$. Write that point."), (0, 5), [(5, 0), (5, 5), (-5, 5)], ("$(0,\\ 5)$ нь $y$ тэнхлэг дээр байгаа тул хөдлөхгүй.", "$(0,\\ 5)$ is on the $y$-axis, so it stays where it is."), ["Eq(solve(x - (-x), x)[0], 0)"])][i]
    return P(*q, p(*g), [(p(*b), "on-axis" if i != 1 else "coordinates-swapped", ("Энэ цэг нөхцөлд тохирохгүй.", "This point does not fit.")) for b in bad], why, ("Бүдүүвч зураг зурж үзээрэй.", "Make a sketch."), ck)


@H.kind("find-the-mistake", 3, [((-2, 5), 3, -4), ((1, -6), -5, 2), ((-4, -1), -3, 6)])
def _(a, dx, dy):
    g = (a[0] + dx, a[1] + dy)
    w = (a[0] + dy, a[1] + dx)
    return P(f"${pt(*a)}$ цэгийг {move(dx, dy)[0]} нэгж шилжүүлэхэд ${pt(*w)}$ гарна гэж Тэмүүжин бичив. Зөв хариуг бичээрэй.", f"Temuujin moved ${pt(*a)}$ by {move(dx, dy)[1]} and wrote ${pt(*w)}$. Write the correct answer.", p(*g), [(p(*w), "coordinates-swapped", ("Хэвтээ шилжилтийг $y$ дээр хийжээ.", "The horizontal move was made on $y$.")), (p(a[0] - dx, a[1] + dy), "wrong-direction"), (p(a[0] + dx, a[1] - dy), "wrong-direction")],
             (f"$x$: ${a[0]} {'+' if dx > 0 else '-'} {abs(dx)} = {g[0]}$. $y$: ${a[1]} {'+' if dy > 0 else '-'} {abs(dy)} = {g[1]}$. Тэмүүжин хоёр шилжилтийг сольжээ.", f"$x$: ${a[0]} {'+' if dx > 0 else '-'} {abs(dx)} = {g[0]}$. $y$: ${a[1]} {'+' if dy > 0 else '-'} {abs(dy)} = {g[1]}$. Temuujin swapped the two moves."), ("Баруун, зүүн тийш шилжихэд аль координат өөрчлөгдөх вэ?", "Which coordinate changes when you move right or left?"), [f"Eq({a[0]} + ({dx}), {g[0]})", f"Eq({a[1]} + ({dy}), {g[1]})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Зураг зурж, зүй тогтол хайгаарай.", "Draw a picture and look for a pattern."),
         ("Координат, хувиргалт, талбайг хослуулан хэрэглэх.", "Use coordinates, reflections and areas together."),
         ("Том бодлогыг жижиг алхмуудад хуваана.", "Break the problem into small steps."))


@Z.kind("multi-step", 4, [(3, 2), (4, 1), (5, 3)])
def _(a, b):
    s = 4 * a * b
    return P(f"$A{pt(a, b)}$ цэгийг $x$ тэнхлэгийн хувьд, мөн $y$ тэнхлэгийн хувьд тэгш хэмтэй хувиргаж хоёр цэг гаргав. $A$ цэгийг хоёр тэнхлэгийн хувьд дараалан тэгш хэмтэй хувиргаж бас нэг цэг гаргав. Эдгээр дөрвөн цэгт оройтой тэгш өнцөгтийн талбайг олоорой.", f"Point $A{pt(a, b)}$ is reflected across the $x$-axis and also across the $y$-axis, giving two new points. Reflecting $A$ across both axes, one after the other, gives one more. Find the area of the rectangle with these four points as vertices.", m(s),
             [(m(a * b), "part-missed", ("Энэ нь нэг мөч дэх хэсгийн талбай.", "That is only the part in one quadrant.")), (m(2 * a * b), "part-missed"), (m(4 * (a + b)), "perimeter-for-area")],
             (f"Оройнууд ${pt(a, b)}$, ${pt(a, -b)}$, ${pt(-a, -b)}$, ${pt(-a, b)}$. Талууд ${2*a}$ ба ${2*b}$, талбай ${2*a} \\cdot {2*b} = {s}$.", f"The vertices are ${pt(a, b)}$, ${pt(a, -b)}$, ${pt(-a, -b)}$ and ${pt(-a, b)}$. The sides are ${2*a}$ and ${2*b}$, so the area is ${2*a} \\cdot {2*b} = {s}$."), ("Дөрвөн цэгийг тэмдэглээд холбоорой.", "Mark the four points and join them."), [f"Eq(({a} - (-{a}))*({b} - (-{b})), {s})"])


@Z.kind("multi-step", 4, [(-3, 3, -2, 2), (-4, 1, -1, 3), (-2, 4, -5, 1)])
def _(x0, x1, y0, y1):
    w, h = x1 - x0, y1 - y0
    v = (w - 1) * (h - 1)
    vs = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    return P(f"Тэгш өнцөгтийн оройнууд {', '.join(p(*q) for q in vs)}. Дотор талд нь хоёр координат нь бүхэл тоо байх хэдэн цэг байгаа вэ? Тал дээрх цэгийг тоолохгүй.", f"A rectangle has vertices {', '.join(p(*q) for q in vs)}. How many points with two whole-number coordinates are inside it? Do not count points on the sides.", m(v),
             [(m((w + 1) * (h + 1)), "dots-counted", ("Тал дээрх цэгүүдийг бас тоолжээ.", "The points on the sides were counted too.")), (m(w * h), "arith", ("Энэ нь талбай, цэгийн тоо биш.", "That is the area, not the number of points.")), (m((w - 1) * h), "one-off")],
             (f"$x$ нь {W(x0 + 1, 'abl')} ${x1 - 1}$ хүртэл ${w-1}$ утга, $y$ нь {W(y0 + 1, 'abl')} ${y1 - 1}$ хүртэл ${h-1}$ утга авна: ${w-1} \\cdot {h-1} = {v}$.", f"$x$ goes from ${x0 + 1}$ to ${x1 - 1}$, which is ${w-1}$ values, and $y$ from ${y0 + 1}$ to ${y1 - 1}$, which is ${h-1}$ values: ${w-1} \\cdot {h-1} = {v}$."), ("Дотор талд $x$ ямар ямар бүхэл утга авах вэ?", "Which whole values can $x$ have inside?"), [f"Eq(({x1 - 1} - ({x0 + 1}) + 1)*({y1 - 1} - ({y0 + 1}) + 1), {v})"])


@Z.kind("multi-step", 4, [(8,), (6,), (10,)])
def _(n):
    x = y = 0
    tr = []
    for k in range(1, n + 1):
        d = "RULD"[(k - 1) % 4]
        x, y = x + WAY[d][2] * k, y + WAY[d][3] * k
        tr.append((x, y))
    sx = " ".join(f"{'+' if k % 4 == 1 else '-'} {k}" for k in range(1, n + 1) if k % 2)[2:]
    sy = " ".join(f"{'+' if k % 4 == 2 else '-'} {k}" for k in range(1, n + 1) if k % 2 == 0)[2:]
    good = p(x, y)
    return P(f"Робот координатын эхээс баруун тийш $1$, дээш $2$, зүүн тийш $3$, доош $4$, дахин баруун тийш $5$, дээш $6$ гэх мэтээр алхам бүрдээ нэгээр урт явна. ${n}$ алхмын дараа робот ямар цэгт байх вэ?", f"A robot starts at the origin and goes $1$ right, $2$ up, $3$ left, $4$ down, then $5$ right, $6$ up and so on. Each move is one unit longer than the one before. Where is it after ${n}$ moves?", good,
             clean([(p(*tr[-2]), "part-missed"), (p(y, x), "coordinates-swapped"), (p(-x, y), "sign-lost"), (p(x, -y), "sign-lost"), (p(x + 1, y), "one-off"), (p(x, y + 1), "one-off")], good),
             (f"$x$: ${sx} = {x}$. $y$: ${sy} = {y}$.",) * 2, ("Хэвтээ ба босоо алхмыг тусад нь бичээрэй.", "Write the horizontal and vertical moves separately."), [f"Eq({sx}, {x})", f"Eq({sy}, {y})"])


@Z.kind("figure", 4, [((-3, 0), (3, 0)), ((-3, 1), (5, 1)), ((-5, -2), (5, -2))])
def _(a, b):
    h = a[1] == b[1]
    d = abs(a[0] - b[0]) + abs(a[1] - b[1])
    s = d * d // 2
    return P("$AC$ хэрчим нь квадратын диагональ. Квадратын талбайг олоорой. Нэг нүдний талбай $1$ кв нэгж.", "Segment $AC$ is a diagonal of a square. Find the area of the square. One grid square has area $1$ square unit.", m(s),
             [(m(d * d), "half-forgotten", ("$AC$ нь тал биш, диагональ.", "$AC$ is a diagonal, not a side.")), (m(4 * d), "perimeter-for-area", ("$AC$ нь тал биш, диагональ. Мөн периметр биш, талбайг олно.", "$AC$ is a diagonal, not a side. Also, find the area, not the perimeter.")), (m(s + d), "arith"), (m(s // 2), "part-missed", ("Энэ нь квадратын хагасын талбай.", "That is only half of the square."))],
             (f"Диагональ квадратыг хоёр тэнцүү гурвалжинд хуваана. Гурвалжны суурь ${d}$, өндөр ${d//2}$, талбай $\\frac{{{d} \\cdot {d//2}}}{{2}} = {s//2}$. Квадрат $2 \\cdot {s//2} = {s}$.", f"The diagonal cuts the square into two equal triangles with base ${d}$ and height ${d//2}$. Each has area $\\frac{{{d} \\cdot {d//2}}}{{2}} = {s//2}$, so the square has $2 \\cdot {s//2} = {s}$."),
             ("Нөгөө хоёр орой хаана байхыг олж, квадратыг зураарай.", "Find where the other two vertices are and draw the square."), [f"Eq(2*Rational({d}*{d//2}, 2), {s})", f"Eq(({d//2})**2 + ({d//2})**2, {s})"], fig=grid([(*a, "A"), (*b, "C")], [[a, b]]))


PARTS = [A, B, C, D, E, Fp, G, H, Z]
