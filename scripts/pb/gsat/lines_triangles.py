# -*- coding: utf-8 -*-
"""SAT Math · Lines, angles and triangles.

Skill: chain two or three facts (parallel lines, angle sums, exterior angles,
isosceles and congruent triangles, similarity) to reach an angle, a length or
an area.
What goes wrong: supplementary angles set equal, the value of x given in place
of the angle, the equal angles of an isosceles triangle put at the wrong sides,
a part of a side used where the whole side is needed, areas scaled by k.
Can do it: read a figure, name the facts that link what is known to what is
asked, find every case when there is more than one, and scale areas by k^2.
"""
from math import atan2, cos, degrees, pi as PI, radians, sin, sqrt, tan

from bank_kit import WHY, E, Part, Q, S, dec, plane, rat

ENGLISH = True
UNIT, PREFIX = "lines-angles-and-triangles", "sat-lt"
TITLE = "Lines, Angles and Triangles"
BLURB = "Angles at parallel lines and in triangles, isosceles and congruent triangles, the triangle inequality, and similarity, where areas scale by the square."
MASTERY = {
    "skill": "Chain facts about parallel lines, triangles and similar figures to find angles, lengths and areas.",
    "mistakes": [
        "Setting two angles equal when they add up to $180^\\circ$, or the other way round.",
        "Giving the value of $x$ when the question asks for an angle.",
        "Pairing the equal angles of an isosceles triangle with the wrong sides.",
        "Using a part of a side in a ratio where the whole side is needed.",
        "Multiplying an area by $k$ when the lengths are multiplied by $k$.",
    ],
    "canDo": "Read a figure, choose the facts that link what is known to what is asked, and find every possible case.",
}
WHY.update({
    "x-not-angle": "That is the value of $x$, not the angle that the question asks for.",
    "equal-not-supplementary": "These two angles add up to $180^\\circ$. They are not equal here.",
    "supplement": "That is the angle next to the one in the question.",
    "wrong-equal-pair": "The equal angles are opposite the equal sides.",
    "part-for-whole": "That uses a part of the side. The sides of the large triangle are the whole sides.",
    "linear-scaling": "An area is multiplied by the square of the scale factor.",
    "upside-down": "The ratio is upside down.",
    "stopped-early": "That is a step on the way, not what the question asks for.",
    "arith": "There is a slip in the arithmetic. Check each step.",
    "not-corresponding": "Those sides do not correspond.",
    "case-missing": "There is another possible case.",
})


def num(v):
    v = Q(v)
    q = v.q
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return dec(v) if q == 1 and v.q <= 1000 else rat(v)


def n(v):
    return f"${num(v)}$"


def tx(a, b=0, x="x"):
    s = x if a == 1 else f"{a}{x}"
    return s if not b else f"{s} {'+' if b > 0 else '-'} {abs(b)}"


def dg(a, b=0):
    """The same expression as an angle label in a figure."""
    return f"({tx(a, b).replace(' ', '').replace('-', chr(0x2212))})°" if b else f"{tx(a)}°"


def par(a, b=0):
    return f"({tx(a, b)})^\\circ" if b else f"{tx(a)}^\\circ"


# ------------------------------------------------------------- figures
def geo(pts, objs, show=(), height=190, size=9.0):
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    P = {i: (float(x) * k, float(y) * k) for i, (x, y) in pts.items()}
    show = list(show)
    hidden = [i for i in pts if i not in show]
    # A long angle label does not fit beside its arc: set it farther out, where the opening is wide enough.
    px = min(320 / (size * (max(xs) - min(xs)) / max(max(xs) - min(xs), max(ys) - min(ys)) + 2.4), height / (size * (max(ys) - min(ys)) / max(max(xs) - min(xs), max(ys) - min(ys)) + 2.4))
    new, far = [], []
    for o in objs:
        if o["kind"] != "angle" or len(o.get("label", "")) < 6:
            new.append(o)
            continue
        v = P[o["at"]]
        a, b = (atan2(P[o[e]][1] - v[1], P[o[e]][0] - v[0]) for e in ("from", "to"))
        d = (b - a + PI) % (2 * PI) - PI
        hw, hh, m = len(o["label"]) * 3.0, 6, a + d / 2
        dist = max(28, *((abs(sin(t)) * hw + abs(cos(t)) * hh + 4) / sin(abs(d) / 2) for t in (a, b))) / px
        x, y = v[0] + dist * cos(m), v[1] + dist * sin(m)
        t = f"t{len(new)}"
        far.append((t, x, y))
        hidden += [t + "a", t + "b"]
        new += [{e: w for e, w in o.items() if e != "label"}, seg(t + "a", t + "b", o["label"], bare=True, color="accent")]
    objs = new
    if far:
        # The renderer pushes such a label 13 px up or down, away from the mean height of all points.
        # A few hidden points move that mean to a height where every label is pushed the right way.
        cx, tot, m = (sum(q[0] for q in P.values()) / len(P)), sum(q[1] for q in P.values()), len(P)
        top, low, off = max(q[1] for q in P.values()), min(q[1] for q in P.values()), 13 / px
        for c in range(80):
            q, y0 = (c + 1) // 2, top if c % 2 else low
            cy = (tot + q * y0 + sum(y for _, _, y in far) * 2) / (m + q + 2 * len(far))
            ups = [1 if y > cy else -1 for _, _, y in far]
            pos = [y - u * off for (_, _, y), u in zip(far, ups)]
            mean = (tot + q * y0 + 2 * sum(pos)) / (m + q + 2 * len(far))
            if all((y - mean) * u > 0.1 for y, u in zip(pos, ups)):
                break
        else:
            raise AssertionError("no place for the angle labels")
        for (t, x, _), y in zip(far, pos):
            P[t + "a"], P[t + "b"] = (x - 1 / px, y), (x + 1 / px, y)
        for i in range(q):
            P[f"z{i}"] = (cx, y0)
            hidden.append(f"z{i}")
    out = [{"id": i, "x": round(x, 4), "y": round(y, 4)} for i, (x, y) in P.items()]
    return {"mode": "geo", "geo": {"points": out, "hidePoints": hidden, "height": height, "objects": objs}}


def seg(a, b, label=None, **kw):
    return {"kind": "segment", "from": a, "to": b, **({"label": str(label)} if label is not None else {}), **kw}


def ang(at, a, b, label=None, **kw):
    return {"kind": "angle", "at": at, "from": a, "to": b, **({"label": label} if label else {}), **kw}


def right(at, a, b):
    return {"kind": "angle", "at": at, "from": a, "to": b, "right": True, "radius": 0.4}


def poly(ids, **kw):
    return {"kind": "polygon", "points": list(ids), **kw}


def at(p, r, d):
    return (p[0] + r * cos(radians(d)), p[1] + r * sin(radians(d)))


def tri(A, B, w):
    """Corners of a triangle with angles A and B at the ends of a base of length w: A left, B right, C on top."""
    x = w * tan(radians(B)) / (tan(radians(A)) + tan(radians(B))) if 90 not in (A, B) else (0 if A == 90 else w)
    y = x * tan(radians(A)) if A != 90 else w * tan(radians(B))
    return (0, 0), (w, 0), (x, y)


def transversal(theta, marks, names=("k", "m"), tilt=0, h=4.0):
    """Two lines and a transversal that crosses them at theta degrees. marks: [(which, quadrant, label)]."""
    c = h / tan(radians(theta)) if theta != 90 else 0
    P, Q_ = (c / 2, h), (-c / 2, 0)
    pts = {"P": P, "Q": Q_, "T": at(P, 2.6, theta), "U": at(Q_, 2.6, theta + 180)}
    for i, (o, t) in enumerate(((P, tilt), (Q_, 0))):
        for s, d in (("L", 180), ("R", 0)):
            r = 5 - o[0] if s == "R" else 5 + o[0]
            pts[s + str(i)] = at(o, r, d + t)
        e = pts["R" + str(i)]
        pts["n" + str(i)], pts["o" + str(i)] = (e[0], e[1] - 0.15), (e[0], e[1] + 0.15)
    up, dn = {"P": "T", "Q": "P"}, {"P": "Q", "Q": "U"}
    obj = [seg("L0", "R0"), seg("L1", "R1"), seg("U", "T"), seg("n0", "o0", names[0], bare=True), seg("n1", "o1", names[1], bare=True)]
    for v, q, lab in marks:
        i = "0" if v == "P" else "1"
        a, b = {"ur": ("R" + i, up[v]), "ul": (up[v], "L" + i), "ll": ("L" + i, dn[v]), "lr": (dn[v], "R" + i)}[q]
        obj.append(ang(v, a, b, lab))
    return geo(pts, obj, height=200 if h < 5 else 245, size=9.0 if h < 5 else 11.5)


# ---------------------------------------------------------------- A
A = Part("A", 1, "Parallel lines",
         "Decide whether two angles are equal or add up to a straight angle. Then write the equation.",
         "Use equal and supplementary angles at parallel lines, and test whether lines are parallel.",
         "At parallel lines there are only two sizes of angle, and together they make $180^\\circ$.")


@A.kind("figure", 1, [((3, 10), (5, -30), 70, ("P", "ur"), ("Q", "ur"), ("P", "ul")), ((4, 0), (2, 26), 52, ("P", "ll"), ("Q", "ur"), ("P", "ul")), ((2, 35), (3, 5), 95, ("P", "ur"), ("Q", "ll"), ("Q", "ul"))])
def _(p, q, th, m1, m2, m3):
    x = Q(q[1] - p[1], p[0] - q[0])
    v = p[0] * x + p[1]
    assert v == th
    return E("In the figure, lines $k$ and $m$ are parallel. What is the value of $y$?",
             n(180 - v), [(n(v), "supplement", "That is the angle next to $y$. The two make a straight angle."), (n(x), "x-not-angle", "That is the value of $x$, not of $y$."), (n(180 - x), "arith", "Take the angle away from $180$, not the value of $x$."), (n(90 + x), "arith", "Angles on a straight line add up to $180^\\circ$.")],
             f"The two angles with $x$ are equal, because $k$ and $m$ are parallel: ${tx(*p)} = {tx(*q)}$, so $x = {num(x)}$. Each angle is ${num(v)}^\\circ$. The angle $y^\\circ$ makes a straight angle with one of them, so $y = 180 - {num(v)} = {num(180-v)}$.",
             "Are the two angles with $x$ equal, or do they add up to $180^\\circ$?", [f"Eq(180 - (({p[0]}*x+({p[1]})).subs(x, solve({p[0]}*x+({p[1]})-({q[0]}*x+({q[1]})), x)[0])), {S(180-v)})"],
             fig=transversal(th, [(*m1, dg(*p)), (*m2, dg(*q)), (*m3, "y°")]))


@A.kind("figure", 1, [((5, 10), (3, 2), 65, "lr", "ur"), ((4, 8), (7, -4), 108, "lr", "ur"), ((2, 15), (1, 45), 95, "ll", "ul")])
def _(p, q, th, a, b):
    x = Q(180 - p[1] - q[1], p[0] + q[0])
    u, v = p[0] * x + p[1], q[0] * x + q[1]
    assert u + v == 180 and th in (u, v)
    lo, hi = min(u, v), max(u, v)
    sol = f"solve({p[0]}*x+({p[1]})+{q[0]}*x+({q[1]})-180, x)[0]"
    return E("In the figure, line $k$ is parallel to line $m$. What is the measure, in degrees, of the smaller of the two marked angles?",
             n(lo), [(n(hi), "stopped-early", "That is the larger of the two angles."), (n(x), "x-not-angle"), (n(hi - lo), "arith", "That is the difference between the two angles."), (n(90), "equal-not-supplementary")],
             f"The marked angles are on the same side of the transversal, between the parallel lines, so they add up to $180^\\circ$: $({tx(*p)}) + ({tx(*q)}) = 180$. This gives $x = {num(x)}$, and the angles are ${num(u)}^\\circ$ and ${num(v)}^\\circ$. The smaller one is ${num(lo)}^\\circ$.",
             "One marked angle is acute and one is obtuse. What is their sum?", [f"Eq(Min({p[0]}*({sol})+({p[1]}), {q[0]}*({sol})+({q[1]})), {S(lo)})"],
             fig=transversal(th, [("P", a, dg(*p)), ("Q", b, dg(*q))], h=6.4))


@A.kind("reverse", 2, [(248,), (300,), (172,)])
def _(s):
    a = Q(s, 4)
    return E(f"A line crosses two parallel lines and makes eight angles. The sum of the measures of the four acute angles is ${s}^\\circ$. What is the measure, in degrees, of one of the obtuse angles?",
             n(180 - a), [(n(a), "supplement", "That is one of the acute angles."), (n(Q(720 - s, 8)), "arith", "There are four obtuse angles, not eight."), (n(Q(s, 2)), "arith", "There are four acute angles, not two."), (n(360 - s) if s < 360 and 360 - s > 0 else n(s), "arith", "The four acute angles do not lie around one point.")],
             f"The four acute angles are equal, so each is $\\frac{{{s}}}{{4}} = {num(a)}$ degrees. An obtuse angle makes a straight angle with an acute one: $180 - {num(a)} = {num(180-a)}$.",
             "All four acute angles have the same size.", [f"Eq((8*180/2 - {s})/4, {S(180-a)})"])


@A.kind("figure", 2, [(35, 48, 0), (40, 55, 1), (35, 50, 2)])
def _(a, b, mode):
    h = 4.0
    d = 2.0
    A_ = (0, h)
    V = (d / tan(radians(a)), h - d)
    B_ = (V[0] - (h - d) / tan(radians(b)), 0)
    lo, hi = min(0, B_[0]) - 2.4, max(V[0] + 1.6, 4)
    pts = {"A": A_, "B": B_, "V": V, "l0": (lo, h), "r0": (hi, h), "l1": (lo, 0), "r1": (hi, 0), "n0": (hi, h - .15), "o0": (hi, h + .15), "n1": (hi, -.15), "o1": (hi, .15)}
    top = ang("A", "V", "r0", f"{a}°") if mode < 2 else ang("A", "l0", "V", f"{180-a}°")
    objs = [seg("l0", "r0"), seg("l1", "r1"), seg("A", "V"), seg("V", "B"), top, ang("B", "r1", "V", "x°" if mode == 1 else f"{b}°"), ang("V", "A", "B", f"{a+b}°" if mode == 1 else "x°"), seg("n0", "o0", "k", bare=True), seg("n1", "o1", "m", bare=True)]
    ans = b if mode == 1 else a + b
    wrong = [[(180 - a - b, "supplement", "That is what is left of a straight angle. The two smaller angles add up to $x^\\circ$."), (360 - a - b, "arith", "That is the angle on the other side of the bend."), (90, "arith", "Nothing in the figure says that the angle is a right angle."), (b - a, "arith", "The two parts are added, not subtracted.")],
             [(a, "arith", "The two parts of the angle at the bend do not have to be equal."), (180 - 2 * a - b, "arith", "The three marked angles are not the angles of a triangle."), (180 - b, "supplement")],
             [(180 - a + b, "supplement", f"The angle of ${180-a}^\\circ$ is not inside the bend. Take the angle next to it."), (180 - a - b, "supplement", "That is what is left of a straight angle."), (180 - b, "supplement", f"That only uses the angle of ${b}^\\circ$.")]][mode]
    why = [f"Draw a line through the bend, parallel to $k$ and $m$. It splits $x^\\circ$ into two angles that equal ${a}^\\circ$ and ${b}^\\circ$, so $x = {a} + {b} = {a+b}$.",
           f"Draw a line through the bend, parallel to $k$ and $m$. It splits ${a+b}^\\circ$ into two angles that equal ${a}^\\circ$ and $x^\\circ$, so $x = {a+b} - {a} = {b}$.",
           f"The angle next to ${180-a}^\\circ$ is $180^\\circ - {180-a}^\\circ = {a}^\\circ$. A line through the bend, parallel to $k$ and $m$, splits $x^\\circ$ into ${a}^\\circ$ and ${b}^\\circ$, so $x = {a} + {b} = {a+b}$."][mode]
    chk = [f"Eq({a} + {b}, {ans})", f"Eq({a+b} - {a}, {ans})", f"Eq(180 - {180-a} + {b}, {ans})"][mode]
    return E("In the figure, lines $k$ and $m$ are parallel. What is the value of $x$?", n(ans), [(n(w[0]), *w[1:]) for w in wrong], why, "Draw a third parallel line through the bend.", [chk], fig=geo(pts, objs, height=180))


@A.kind("reverse", 2, [((4, 12), (6, -20), 0), ((3, 20), (2, 35), 1), ((5, -9), (2, 48), 2)])
def _(p, q, mode):
    if mode == 1:
        x = Q(180 - p[1] - q[1], p[0] + q[0])
        other = Q(q[1] - p[1], p[0] - q[0])
    else:
        x = Q(q[1] - p[1], p[0] - q[0])
        other = Q(180 - p[1] - q[1], p[0] + q[0])
    m1, m2 = [(("P", "ur"), ("Q", "ur")), (("P", "lr"), ("Q", "ur")), (("P", "ll"), ("Q", "ur"))][mode]
    v = p[0] * x + p[1]
    if mode == 1:
        why = f"The marked angles are on the same side of the transversal, between $k$ and $m$. The lines are parallel exactly when these angles add up to $180^\\circ$: $({tx(*p)}) + ({tx(*q)}) = 180$, so $5x + 55 = 180$ and $x = {num(x)}$."
        w = "equal-not-supplementary"
        wt = "That makes the two marked angles equal. In this position they must add up to $180^\\circ$."
    else:
        why = f"The lines are parallel exactly when the marked angles are equal: ${tx(*p)} = {tx(*q)}$, so $x = {num(x)}$."
        w, wt = "equal-not-supplementary", "That makes the sum of the two angles $180^\\circ$. In this position they must be equal."
    return E("The figure is not drawn to scale. For what value of $x$ are lines $k$ and $m$ parallel?",
             n(x), [(n(other), w, wt), (n(v), "stopped-early", "That is the size of a marked angle, not the value of $x$."), (n(180 - v), "supplement", "That is the size of an angle next to a marked one, not the value of $x$.")],
             why, "What must be true about the marked angles when the lines are parallel?",
             [f"Eq(solve(({p[0]}*x+({p[1]})) {'+' if mode == 1 else '-'} ({q[0]}*x+({q[1]})) {'- 180' if mode == 1 else ''}, x)[0], {S(x)})"],
             fig=transversal(68, [(*m1, dg(*p)), (*m2, dg(*q))], tilt=-7, h=6.4))


@A.kind("figure", 2, [(52, 118), (43, 108), (61, 142)])
def _(a, e):
    c = e - a
    P_ = tri(a, 180 - e, 7)
    lo, hi = -2.2, 9.4
    y = P_[2][1]
    pts = {"A": P_[0], "B": P_[1], "C": P_[2], "l0": (lo, y), "r0": (hi, y), "l1": (lo, 0), "r1": (hi, 0), "n0": (hi, y - .15), "o0": (hi, y + .15), "n1": (hi, -.15), "o1": (hi, .15)}
    fig = geo(pts, [seg("l0", "r0"), seg("l1", "r1"), seg("A", "C"), seg("B", "C"), ang("C", "l0", "A", f"{a}°"), ang("B", "r1", "C", f"{e}°"), seg("n0", "o0", "k", bare=True), seg("n1", "o1", "m", bare=True)], show="ABC")
    return E("In the figure, line $k$ passes through $C$ and is parallel to line $m$, which passes through $A$ and $B$. What is the measure, in degrees, of angle $ACB$?",
             n(c), [(n(180 - e), "stopped-early", "That is angle $ABC$."), (n(180 - a), "supplement", "That is everything to the right of $AC$ below line $k$. It is more than angle $ACB$."), (n(e), "arith", "That is the angle outside the triangle at $B$."), (n(180 - c), "supplement", "That is the sum of the other two angles of the triangle.")],
             f"Angle $CAB$ equals ${a}^\\circ$, because $k$ and $m$ are parallel. The angle of ${e}^\\circ$ is an exterior angle of triangle $ABC$, so ${e} = {a} + \\angle ACB$ and the angle is ${e} - {a} = {c}$ degrees.",
             "First move the angle at $C$ to the triangle's corner $A$.", [f"Eq(180 - {a} - (180 - {e}), {c})"], fig=fig)


# ---------------------------------------------------------------- B
B = Part("B", 1, "Angles at a point and in a triangle",
         "Use straight angles, the angle sum of a triangle and exterior angles.",
         "Find angles from the angle sum, exterior angles and isosceles triangles.",
         "Three angles of a triangle make $180^\\circ$; an exterior angle equals the two far interior angles together.")


@B.kind("figure", 1, [((2, 0), (3, 0), 50), ((1, 20), (4, 0), 45), ((3, -5), (2, 15), 70)])
def _(p, q, c):
    x = Q(180 - c - p[1] - q[1], p[0] + q[0])
    u, v = p[0] * x + p[1], q[0] * x + q[1]
    ds = [0, float(u), float(u + v)]
    pts = {"O": (0, 0)}
    for i, d in enumerate(ds):
        pts[f"a{i}"], pts[f"b{i}"] = at((0, 0), 4.5, d), at((0, 0), 4.5, d + 180)
    objs = [seg(f"a{i}", f"b{i}") for i in range(3)] + [ang("O", "a0", "a1", dg(*p)), ang("O", "a1", "a2", dg(*q)), ang("O", "a0", "b2", f"{c}°")]
    return E("Three lines meet at one point, as shown. What is the value of $x$?",
             n(x), [(n(Q(360 - c - p[1] - q[1], p[0] + q[0])), "arith", "The three marked angles go halfway around the point, so their sum is $180^\\circ$."), (n(Q(180 - p[1] - q[1], p[0] + q[0])), "arith", f"The angle opposite ${c}^\\circ$ is also part of the straight angle."), (n(u), "stopped-early", "That is the size of one marked angle, not the value of $x$."), (n(v), "stopped-early", "That is the size of one marked angle, not the value of $x$.")],
             f"The angle opposite ${c}^\\circ$ is also ${c}^\\circ$. With the other two marked angles it makes a straight angle: $({tx(*p)}) + ({tx(*q)}) + {c} = 180$, so ${tx(p[0]+q[0], p[1]+q[1]+c)} = 180$ and $x = {num(x)}$.".replace("(2x)", "2x").replace("(3x)", "3x").replace("(4x)", "4x"),
             f"Where is the angle opposite ${c}^\\circ$?", [f"Eq(solve({p[0]}*x+({p[1]})+{q[0]}*x+({q[1]})+{c}-180, x)[0], {S(x)})"], fig=geo(pts, objs, height=210))


@B.kind("reverse", 1, [(2, 3, 7), (3, 4, 5), (1, 3, 5)])
def _(a, b, c):
    k = Q(180, a + b + c)
    return E(f"The measures of the three angles of a triangle are in the ratio ${a} : {b} : {c}$. What is the measure, in degrees, of the largest exterior angle of the triangle?",
             n(180 - a * k), [(n(c * k), "stopped-early", "That is the largest interior angle."), (n(180 - c * k), "supplement", "That exterior angle is next to the largest interior angle, so it is the smallest one."), (n(a * k), "stopped-early", "That is the smallest interior angle."), (n(180 - b * k), "arith", "That is the exterior angle at the middle angle.")],
             f"The parts add up to ${a} + {b} + {c} = {a+b+c}$, so one part is $\\frac{{180}}{{{a+b+c}}} = {num(k)}$ degrees. The largest exterior angle is next to the smallest interior angle, ${a} \\cdot {num(k)} = {num(a*k)}$. It is $180 - {num(a*k)} = {num(180-a*k)}$.",
             "The largest exterior angle is next to which interior angle?", [f"Eq(180 - Min({a}, {b}, {c})*Rational(180, {a}+{b}+{c}), {S(180-a*k)})"])


@B.kind("figure", 2, [((2, 5), (3, 0), (6, -20)), ((1, 30), (2, 0), (4, -5)), ((3, -10), (0, 50), (4, 15))])
def _(p, q, e):
    x = Q(p[1] + q[1] - e[1], e[0] - p[0] - q[0])
    a, b, ex = (float(t[0] * x + t[1]) for t in (p, q, e))
    assert abs(a + b - ex) < 1e-9
    c = 180 - (e[0] * x + e[1])
    lab = lambda t: dg(*t) if t[0] else f"{t[1]}°"
    Bp, Cp, Ap = tri(b, float(c), 7)
    pts = {"B": Bp, "C": Cp, "A": Ap, "D": (Cp[0] + 3, 0)}
    s = " + ".join(f"({tx(*t)})" if t[0] and t[1] else tx(*t) if t[0] else str(t[1]) for t in (p, q))
    return E("In the figure, $C$ lies on line $BD$. What is the measure, in degrees, of angle $ACB$?",
             n(c), [(n(180 - c), "supplement", "That is the exterior angle, $\\angle ACD$."), (n(x), "x-not-angle"), (n(p[0] * x + p[1]), "stopped-early", "That is angle $A$."), (n(q[0] * x + q[1]), "stopped-early", "That is angle $B$.")],
             f"The exterior angle equals the sum of the angles at $A$ and $B$: ${s} = {tx(*e)}$, so $x = {num(x)}$. The exterior angle is ${num(180-c)}^\\circ$, and $\\angle ACB = 180^\\circ - {num(180-c)}^\\circ = {num(c)}^\\circ$.",
             "The exterior angle at $C$ equals the sum of two angles of the triangle.", [f"Eq(180 - ({e[0]}*x+({e[1]})).subs(x, solve({p[0]}*x+({p[1]})+{q[0]}*x+({q[1]})-({e[0]}*x+({e[1]})), x)[0]), {S(c)})"],
             fig=geo(pts, [poly("ABC"), seg("C", "D"), ang("A", "B", "C", lab(p)), ang("B", "C", "A", lab(q)), ang("C", "D", "A", lab(e))], show="ABCD"))


@B.kind("recall", 1, [("ABC", "AB", "BC", "A", 38, "B", 0), ("ABC", "AC", "BC", "C", 52, "A", 1), ("PQR", "PQ", "PR", "Q", 71, "P", 0)])
def _(t, s1, s2, g, v, f, mode):
    base = 180 - 2 * v if mode == 0 else Q(180 - v, 2)
    apex = (set(s1) & set(s2)).pop()
    pair = sorted(set(t) - {apex})
    other = Q(180 - v, 2) if mode == 0 else 180 - 2 * v
    return E(f"In triangle ${t}$, ${s1} = {s2}$ and the measure of angle ${g}$ is ${v}^\\circ$. What is the measure, in degrees, of angle ${f}$?",
             n(base), [(n(other), "wrong-equal-pair", f"The equal sides meet at ${apex}$, so the equal angles are at ${pair[0]}$ and ${pair[1]}$."), (n(v), "wrong-equal-pair", f"The equal angles are at ${pair[0]}$ and ${pair[1]}$."), (n(180 - v), "stopped-early", "That is the sum of the other two angles.")],
             f"The equal sides meet at ${apex}$, so the angles at ${pair[0]}$ and ${pair[1]}$ are equal. " + (f"Both are ${v}^\\circ$, and angle ${f}$ is $180^\\circ - 2 \\cdot {v}^\\circ = {num(base)}^\\circ$." if mode == 0 else f"Together they are $180^\\circ - {v}^\\circ = {180-v}^\\circ$, so each is ${num(base)}^\\circ$."),
             "At which corner do the two equal sides meet?", [f"Eq(180 - 2*{v}, {S(base)})" if mode == 0 else f"Eq(Rational(180 - {v}, 2), {S(base)})"])


@B.kind("figure", 2, [(34,), (28,), (40,)])
def _(b):
    A_ = at((0, 0), 2 * cos(radians(b)), b)
    pts = {"B": (0, 0), "D": (1, 0), "A": A_, "C": (1 + 2 * cos(radians(2 * b)), 0)}
    fig = geo(pts, [seg("B", "D", ticks=1), seg("D", "C"), seg("A", "D", ticks=1), seg("A", "C", ticks=1), seg("A", "B"), ang("B", "D", "A", f"{b}°")], show="ABCD")
    return E("In the figure, $D$ is a point on side $BC$ and $BD = AD = AC$. What is the measure, in degrees, of angle $BAC$?",
             n(180 - 3 * b), [(n(180 - 4 * b), "stopped-early", "That is angle $DAC$. Angle $BAD$ is still missing."), (n(2 * b), "stopped-early", "That is angle $ACB$."), (n(180 - 2 * b), "stopped-early", "That is angle $ADB$."), (n(3 * b), "supplement", "That is the sum of the angles at $B$ and $C$.")],
             f"$BD = AD$, so $\\angle BAD = {b}^\\circ$. The exterior angle $\\angle ADC$ is ${b}^\\circ + {b}^\\circ = {2*b}^\\circ$. $AD = AC$, so $\\angle ACB = {2*b}^\\circ$. Then $\\angle BAC = 180^\\circ - {b}^\\circ - {2*b}^\\circ = {180-3*b}^\\circ$.",
             "There are two isosceles triangles. Start with triangle $ABD$.", [f"Eq({b} + (180 - 2*({b}+{b})), {180-3*b})"], fig=fig)


# ---------------------------------------------------------------- C
C = Part("C", 2, "Angles with letters and cases",
         "Write equations or expressions for angles. Find every case.",
         "Work with unknown angles, two unknowns and several possible triangles.",
         "Give names to the unknown angles, write one equation for each fact, and solve.")


@C.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    a = 44.0
    Bp, Cp, Ap = tri(90 - a / 2, 90 - a / 2, 5)
    pts = {"B": Bp, "C": Cp, "A": Ap}
    objs = [seg("A", "B", ticks=1), seg("A", "C", ticks=1), seg("B", "C")]
    if i < 2:
        pts["D"] = (Cp[0] + 3.4, 0)
        objs += [seg("C", "D"), ang("A", "B", "C", "x°"), ang("C", "D", "A", "y°")]
    else:
        pts["D"] = at(Ap, 3, 90 - a / 2)
        objs += [seg("A", "D"), ang("B", "C", "A", "x°"), ang("A", "D", "C", "y°")]
    st, ans, wr, why, chk = [
        ("In the figure, $AB = AC$ and $C$ lies on line $BD$. Write an equation that gives $y$ in terms of $x$.", "y = 90 + \\frac{x}{2}",
         [("y = 90 - \\frac{x}{2}", "supplement", "That is angle $ACB$. The angle $y^\\circ$ is next to it."), ("y = 180 - x", "wrong-equal-pair", "That treats angle $ACB$ as if it were $x^\\circ$."), ("y = 180 - \\frac{x}{2}", "arith", "Angle $ACB$ is half of $180^\\circ - x^\\circ$, not half of $x^\\circ$."), ("y = 2x", "wrong-equal-pair")],
         "The angles at $B$ and $C$ are equal, so each is $\\frac{180 - x}{2} = 90 - \\frac{x}{2}$. By the exterior angle rule $y = x + 90 - \\frac{x}{2} = 90 + \\frac{x}{2}$.", "Eq(simplify(180 - (180 - x)/2), 90 + x/2)"),
        ("In the figure, $AB = AC$ and $C$ lies on line $BD$. Write an equation that gives $x$ in terms of $y$.", "x = 2y - 180",
         [("x = 180 - y", "supplement", "That is angle $ACB$, not angle $A$."), ("x = 180 - 2y", "arith", "The sign is wrong: $y$ is greater than $90$, so this would be negative."), ("x = \\frac{y}{2}", "wrong-equal-pair", "The equal angles are at $B$ and $C$, not at $A$ and $B$.")],
         "Angle $ACB$ is $180 - y$, and angle $B$ is the same. So $x = 180 - 2(180 - y) = 2y - 180$.", "Eq(expand(180 - 2*(180 - y)), 2*y - 180)"),
        ("In the figure, $AB = AC$ and $A$ lies on line $BD$. Write an equation that gives $x$ in terms of $y$.", "x = \\frac{y}{2}",
         [("x = 180 - y", "supplement", "That is angle $BAC$, not angle $B$."), ("x = 180 - 2y", "arith", "The exterior angle equals the angles at $B$ and $C$ together."), ("x = 90 - \\frac{y}{2}", "arith", "That treats $y^\\circ$ as the angle inside the triangle at $A$."), ("x = y", "wrong-equal-pair", "The equal angles are at $B$ and $C$. The exterior angle at $A$ is their sum.")],
         "The angles at $B$ and $C$ are equal, so both are $x^\\circ$. The exterior angle at $A$ is their sum: $y = 2x$, so $x = \\frac{y}{2}$.", "Eq((180 - (180 - y))/2, y/2)")][i]
    return E(st, f"${ans}$", [(f"${w[0]}$", *w[1:]) for w in wr], why, "Which two angles of the triangle are equal?", [chk], fig=geo(pts, objs, show="ABCD", height=200))


@C.kind("reverse", 2, [(40,), (50,), (36,)])
def _(v):
    a, b = 180 - 2 * v, Q(180 - v, 2)
    lo, hi = sorted((Q(a), b))
    return E(f"One angle of an isosceles triangle measures ${v}^\\circ$. What are all the possible measures, in degrees, of the largest angle of the triangle?",
             f"${num(lo)}$ and ${num(hi)}$", [(f"only ${num(a)}$", "case-missing", f"The angle of ${v}^\\circ$ can also be the one between the equal sides."), (f"only ${num(b)}$", "case-missing", f"The angle of ${v}^\\circ$ can also be one of the two equal angles."), (f"${v}$ and ${num(a)}$", "arith", f"The largest angle cannot be ${v}^\\circ$, because three angles of at most ${v}^\\circ$ do not reach $180^\\circ$.")],
             f"If ${v}^\\circ$ is one of the two equal angles, the third angle is $180^\\circ - 2 \\cdot {v}^\\circ = {num(a)}^\\circ$. If ${v}^\\circ$ is between the equal sides, the other two are $\\frac{{180 - {v}}}{{2}} = {num(b)}$ degrees each. So the largest angle is ${num(lo)}^\\circ$ or ${num(hi)}^\\circ$.",
             f"Is the angle of ${v}^\\circ$ one of the two equal angles or not?", [f"Eq(Max({v}, 180-2*{v}), {a})", f"Eq(Max({v}, Rational(180-{v},2)), {S(b)})"])


@C.kind("figure", 2, [(50, "A"), (56, "I"), (76, "A")])
def _(a, given):
    b = (180 - a) * 0.57
    c = 180 - a - b
    Bp, Cp, Ap = tri(b, c, 7)
    _, _, Ip = tri(b / 2, c / 2, 7)
    pts = {"B": Bp, "C": Cp, "A": Ap, "I": Ip}
    s = Q(180 + a, 2)
    fig = geo(pts, [poly("ABC"), seg("B", "I"), seg("C", "I"), ang("A", "B", "C", f"{a}°" if given == "A" else "x°"), ang("I", "B", "C", "x°" if given == "A" else f"{num(s)}°")], show="ABCI", height=210)
    if given == "A":
        return E("In the figure, $BI$ bisects angle $ABC$ and $CI$ bisects angle $ACB$. What is the value of $x$?",
                 n(s), [(n(180 - a), "stopped-early", "That is the sum of the angles at $B$ and $C$ of the large triangle."), (n(Q(180 - a, 2)), "stopped-early", "That is the sum of the two half angles. Take it away from $180$."), (n(2 * a), "arith", "The angle at $I$ is not twice the angle at $A$. Use the angle sum in triangle $BIC$.")],
                 f"The angles at $B$ and $C$ add up to $180^\\circ - {a}^\\circ = {180-a}^\\circ$. Their halves add up to ${num(Q(180-a,2))}^\\circ$. In triangle $BIC$, $x = 180 - {num(Q(180-a,2))} = {num(s)}$.",
                 "You do not need the angles at $B$ and $C$ one by one, only their sum.", [f"Eq(180 - Rational(180-{a}, 2), {S(s)})"], fig=fig)
    return E("In the figure, $BI$ bisects angle $ABC$ and $CI$ bisects angle $ACB$. What is the value of $x$?",
             n(a), [(n(180 - s), "stopped-early", "That is the sum of the two half angles."), (n(2 * (180 - s)), "stopped-early", "That is the sum of the angles at $B$ and $C$ of the large triangle. Take it away from $180$."), (n(s / 2), "arith", "The angle at $A$ is not half of the angle at $I$.")],
             f"In triangle $BIC$ the two half angles add up to $180^\\circ - {num(s)}^\\circ = {num(180-s)}^\\circ$. So the angles at $B$ and $C$ add up to ${num(2*(180-s))}^\\circ$, and $x = 180 - {num(2*(180-s))} = {a}$.",
             "You do not need the angles at $B$ and $C$ one by one, only their sum.", [f"Eq(180 - 2*(180 - {S(s)}), {a})"], fig=fig)


@C.kind("multi-step", 2, [(230,), (265,), (197,)])
def _(s):
    c = s - 180
    return E(f"In triangle $ABC$, the exterior angle at $A$ and the exterior angle at $B$ have a sum of ${s}^\\circ$. What is the measure, in degrees, of angle $C$?",
             n(c), [(n(360 - s), "supplement", "That is the exterior angle at $C$."), (n(Q(s, 2)), "arith", "The two exterior angles do not have to be equal, and neither is angle $C$."), (n(Q(360 - s, 2)), "stopped-early", "That is the average of the interior angles at $A$ and $B$.")],
             f"The interior angles at $A$ and $B$ add up to $360^\\circ - {s}^\\circ = {360-s}^\\circ$. So angle $C$ is $180^\\circ - {360-s}^\\circ = {c}^\\circ$.",
             "Each exterior angle is $180^\\circ$ minus an interior angle. Add the two.", [f"Eq(180 - (2*180 - {s}), {c})"])


@C.kind("figure", 2, [((2, 1), (3, -1), 110), ((1, 3), (2, -1), 130), ((4, 1), (2, 1), 115)])
def _(p, q, v):
    import sympy as sp
    x, y = sp.symbols("x y")
    so = sp.solve([p[0] * x + p[1] * y - v, q[0] * x + q[1] * y - (180 - v)], [x, y])
    X, Y = so[x], so[y]
    ex = lambda t: tx(t[0]) + (" + " if t[1] > 0 else " - ") + tx(abs(t[1]), 0, "y")
    lb = lambda t: "(" + ex(t).replace(" ", "").replace("-", chr(0x2212)) + ")°"
    th = 180 - v
    pts = {"O": (0, 0), "a": (5, 0), "b": (-5, 0), "c": at((0, 0), 4, th), "d": at((0, 0), 4, th + 180)}
    fig = geo(pts, [seg("a", "b"), seg("c", "d"), ang("O", "c", "b", lb(p)), ang("O", "a", "c", lb(q)), ang("O", "d", "a", f"{v}°")], height=190)
    return E("Two lines cross as shown. What is the value of $x + y$?",
             n(X + Y), [(n(X), "stopped-early", "That is the value of $x$ alone."), (n(Y), "stopped-early", "That is the value of $y$ alone."), (n(X - Y), "arith", "That is $x - y$, not $x + y$."), (n(X * Y), "arith", "Add $x$ and $y$. Do not multiply them.")],
             f"Opposite angles are equal: ${ex(p)} = {v}$. Angles on a straight line add up to $180^\\circ$: ${ex(q)} = 180 - {v} = {180-v}$. Solving the system gives $x = {num(X)}$ and $y = {num(Y)}$, so $x + y = {num(X+Y)}$.",
             "Write one equation for the opposite angles and one for the straight line.", [f"Eq({p[0]}*{S(X)} + ({p[1]})*{S(Y)}, {v})", f"Eq({q[0]}*{S(X)} + ({q[1]})*{S(Y)}, 180 - {v})", f"Eq({S(X)} + {S(Y)}, {S(X+Y)})"], fig=fig)


# ---------------------------------------------------------------- D
D = Part("D", 2, "Congruent triangles and possible triangles",
         "Match corresponding parts, or decide which side lengths are possible.",
         "Use congruence in the right order and the triangle inequality.",
         "The order of the letters shows which parts match. Two sides together are always longer than the third.")


@D.kind("multi-step", 1, [((2, 5), 19, (4, -1)), ((3, -4), 20, (2, 9)), ((1, 12), 30, (2, -7))])
def _(p, pq, q):
    x = Q(pq - p[1], p[0])
    bc = q[0] * x + q[1]
    return E(f"Triangle $ABC$ is congruent to triangle $PQR$, where $A$, $B$ and $C$ correspond to $P$, $Q$ and $R$. $AB = {tx(*p)}$, $PQ = {pq}$ and $QR = {tx(*q)}$. What is the length of $BC$?",
             n(bc), [(n(x), "x-not-angle", "That is the value of $x$, not the length of $BC$."), (n(pq), "not-corresponding", "$BC$ corresponds to $QR$, not to $PQ$."), (n(bc + pq), "arith", "That is the sum of two sides."), (n(abs(bc - pq)), "arith", "That is the difference of two sides.")],
             f"$AB$ corresponds to $PQ$, so ${tx(*p)} = {pq}$ and $x = {num(x)}$. $BC$ corresponds to $QR$, so $BC = {q[0]} \\cdot {num(x)} {'+' if q[1] > 0 else '-'} {abs(q[1])} = {num(bc)}$.",
             "Use the order of the letters to find which side equals $AB$.", [f"Eq(({q[0]}*x+({q[1]})).subs(x, solve({p[0]}*x+({p[1]})-{pq}, x)[0]), {S(bc)})"])


@D.kind("figure", 2, [(62, 70, 2, 10), (54, 75, 3, -6), (47, 65, 4, 8)])
def _(a, f, p, q):
    e = 180 - a - f
    x = Q(e - q, p)
    P_ = tri(a, e, 5)
    pts = dict(zip("ABC", P_))
    pts.update({k: (u + 7.4, v) for k, (u, v) in zip("DEF", P_)})
    return E(f"In the figure, $AB = DE$, $\\angle A = \\angle D = {a}^\\circ$ and $\\angle B = {par(p, q)}$. For what value of $x$ is triangle $ABC$ congruent to triangle $DEF$, where $A$, $B$ and $C$ correspond to $D$, $E$ and $F$?",
             n(x), [(n(Q(f - q, p)), "not-corresponding", "Angle $B$ corresponds to angle $E$, not to angle $F$."), (n(Q(a - q, p)), "not-corresponding", "Angle $B$ corresponds to angle $E$, not to angle $D$."), (n(e), "stopped-early", "That is the size of angle $B$, not the value of $x$.")],
             f"The triangles have $AB = DE$ and $\\angle A = \\angle D$, so by angle-side-angle they are congruent exactly when $\\angle B = \\angle E$. $\\angle E = 180^\\circ - {a}^\\circ - {f}^\\circ = {e}^\\circ$, so ${tx(p, q)} = {e}$ and $x = {num(x)}$.",
             "Which angle of triangle $DEF$ corresponds to angle $B$? Find its size.", [f"Eq(solve({p}*x+({q}) + {a} + {f} - 180, x)[0], {S(x)})"],
             fig=geo(pts, [seg("A", "B", ticks=1), seg("B", "C"), seg("C", "A"), seg("D", "E", ticks=1), seg("E", "F"), seg("F", "D"), ang("A", "B", "C"), ang("D", "E", "F"), ang("F", "D", "E", f"{f}°")], show="ABCDEF", height=170, size=11.5))


@D.kind("reverse", 2, [(5, 9), (7, 10), (4, 11)])
def _(a, b):
    k = 2 * a - 1
    return E(f"Two sides of a triangle have lengths ${a}$ and ${b}$. The length of the third side is a whole number. How many different lengths are possible for the third side?",
             n(k), [(n(k + 2), "arith", f"${b-a}$ and ${a+b}$ do not work: with them the triangle is flat."), (n(k + 1), "arith", f"One end was counted. The third side is strictly between ${b-a}$ and ${a+b}$."), (n(a + b - 1), "case-missing", f"The third side also has a smallest length: with ${a}$ it must be longer than ${b}$."), (n(a + b), "arith", "That is the sum of the two sides.")],
             f"The third side is longer than ${b} - {a} = {b-a}$ and shorter than ${a} + {b} = {a+b}$. The whole numbers from ${b-a+1}$ to ${a+b-1}$ are possible, and there are ${a+b-1} - {b-a+1} + 1 = {k}$ of them.",
             "Find the shortest and the longest possible whole number.", [f"Eq(Sum(1, (t, {b}-{a}+1, {a}+{b}-1)).doit(), {k})"])


@D.kind("reverse", 2, [(5, 12), (4, 9), (7, 15)])
def _(a, b):
    assert 2 * a < b
    return E(f"An isosceles triangle has one side of length ${a}$ and another side of length ${b}$. What is the perimeter of the triangle?",
             n(a + 2 * b), [(n(2 * a + b), "case-missing", f"Sides ${a}$, ${a}$ and ${b}$ do not make a triangle, because ${a} + {a} < {b}$."), (n(a + b), "stopped-early", "The third side is missing."), (n(3 * b), "arith", "Only two of the sides are equal."), (n(3 * a), "arith", "Only two of the sides are equal.")],
             f"The third side is ${a}$ or ${b}$. With ${a}$ we would need ${a} + {a} > {b}$, which is false. So the sides are ${a}$, ${b}$ and ${b}$, and the perimeter is ${a+2*b}$.",
             "There are two candidates for the third side. Test both.", [f"Eq({a}+{a} > {b}, False)", f"Eq({a} + 2*{b}, {a+2*b})"])


@D.kind("reverse", 3, [(4, 20), (3, 15), (6, 30)])
def _(d, c):
    m = Q(c - d, 2)
    return E(f"The sides of a triangle have lengths $x$, $x + {d}$ and ${c}$. What are all possible values of $x$? Write an inequality.",
             f"$x > {num(m)}$", [(f"$x \\ge {num(m)}$", "arith", f"When $x = {num(m)}$ the two shorter sides together are exactly ${c}$, and the triangle is flat."), (f"$x < {num(m)}$", "arith", "Those values make the two sides too short to meet."), (f"$x > {num(Q(c+d,2))}$", "arith", f"Check the sign when you move ${d}$ to the other side."), (f"$x > {c-d}$", "arith", "There are two $x$ on the left side, so divide by $2$.")],
             f"The two sides with $x$ must be longer together than ${c}$: $x + (x + {d}) > {c}$, so $x > {num(m)}$. The other two conditions, $x + {c} > x + {d}$ and $(x + {d}) + {c} > x$, are always true.",
             "Write the triangle inequality for each pair of sides. Two of the three are always true.", [f"Eq(solve(x + x + {d} - {c}, x)[0], {S(m)})", f"Gt({c}, {d})"])


# ---------------------------------------------------------------- X (similar lengths)
X = Part("E", 2, "Similar triangles: lengths",
         "Match the corresponding sides, then use one scale factor.",
         "Find lengths in similar triangles from figures, stories and descriptions.",
         "Say why the triangles are similar, list the matching sides, and write one proportion.")


@X.kind("figure", 1, [(6, 4, 9), (8, 4, 10), (5, 10, 4)])
def _(a, b, de):
    bc = Q(de * (a + b), a)
    Ap = at((0, 0), a + b, 63)
    t = b / (a + b)
    pts = {"A": Ap, "B": (0, 0), "C": (float(bc), 0), "D": (Ap[0] * t, Ap[1] * t), "E": (float(bc) * (1 - t) + Ap[0] * t, Ap[1] * t)}
    return E(f"In triangle $ABC$, $DE$ is parallel to $BC$, as shown. $AD = {a}$, $DB = {b}$ and $DE = {de}$. What is the length of $BC$?",
             n(bc), [(n(Q(de * b, a)), "part-for-whole", f"$DB$ is not a side of a triangle. Compare $AB = {a+b}$ with $AD = {a}$."), (n(Q(de * a, a + b)), "upside-down", "The ratio is upside down: $BC$ must be longer than $DE$."), (n(de + b), "arith", "Matching sides have equal ratios, not equal differences."), (n(Q(de * a, b)), "part-for-whole")],
             f"Triangles $ADE$ and $ABC$ are similar, because $DE$ is parallel to $BC$. $AB = {a} + {b} = {a+b}$, so $\\frac{{BC}}{{{de}}} = \\frac{{{a+b}}}{{{a}}}$ and $BC = {num(bc)}$.",
             "Which side of the large triangle matches $AD$?", [f"Eq(solve(x/{de} - Rational({a}+{b},{a}), x)[0], {S(bc)})"],
             fig=geo(pts, [poly("ABC"), seg("D", "E", de), seg("A", "D", a, bare=True), seg("D", "B", b, bare=True)], show="ABCDE"))


@X.kind("figure", 2, [(6, 9, 8), (5, 10, 8), (8, 6, 20)])
def _(ae, ed, be):
    ec = Q(be * ed, ae)
    pts = {"E": (0, 0), "A": at((0, 0), ae, 132), "D": at((0, 0), ed, 312), "B": at((0, 0), be, 40), "C": at((0, 0), float(ec), 220)}
    return E(f"In the figure, $AB$ is parallel to $CD$, and segments $AD$ and $BC$ meet at $E$. $AE = {ae}$, $ED = {ed}$ and $BE = {be}$. What is the length of $BC$?",
             n(be + ec), [(n(ec), "stopped-early", "That is $EC$. The question asks for the whole segment $BC$."), (n(be + Q(be * ae, ed)), "upside-down", "$AE$ matches $ED$, so $BE$ is multiplied by $\\frac{ED}{AE}$."), (n(ae + ed), "arith", "That is $AD$. The two segments do not have to be equal."), (n(be + ed), "not-corresponding", "$EC$ and $ED$ are different sides of one triangle.")],
             f"Triangles $ABE$ and $DCE$ are similar, because the parallel lines give equal angles. So $\\frac{{EC}}{{{be}}} = \\frac{{{ed}}}{{{ae}}}$ and $EC = {num(ec)}$. Then $BC = {be} + {num(ec)} = {num(be+ec)}$.",
             "$A$ corresponds to $D$. What does $B$ correspond to?", [f"Eq({be} + solve(x/{be} - Rational({ed},{ae}), x)[0], {S(be+ec)})"],
             fig=geo(pts, [poly("ABE"), poly("DCE"), seg("A", "E", ae, bare=True), seg("D", "E", ed, bare=True), seg("B", "E", be, bare=True)], show="ABCDE"))


@X.kind("modelling", 2, [(Q(3, 2), 3, 12, "wall"), (Q(8, 5), 4, 20, "tree"), (Q(9, 5), 3, 15, "flagpole")])
def _(e, a, b, what):
    h = e * b / a
    pts = {"M": (0, 0), "p": (-a, 0), "P": (-a, float(e)), "q": (b, 0), "Q": (b, float(h))}
    fig = geo(pts, [seg("p", "q"), seg("p", "P", f"{num(e)} m"), seg("q", "Q", "h"), seg("P", "M", dashed=True), seg("M", "Q", dashed=True), seg("p", "M", f"{a} m", bare=True), seg("M", "q", f"{b} m", bare=True), right("q", "M", "Q"), right("p", "M", "P")], height=170)
    return E(f"Nora puts a small flat mirror on level ground, ${b}$ meters from a {what}. She stands ${a}$ meters from the mirror, on the other side, and sees the top of the {what} in it. Her eyes are ${num(e)}$ meters above the ground. Light leaves a mirror at the same angle at which it arrives. How tall is the {what}, in meters?",
             n(h), [(n(Q(a * b) / e), "upside-down", "Match height with height and distance with distance."), (n(e * a / b), "upside-down", f"The {what} is farther from the mirror than Nora, so its top is higher than her eyes."), (n(e + b - a), "arith", "Matching sides have equal ratios, not equal differences."), (n(e * (a + b) / a), "part-for-whole", "Measure both distances from the mirror.")],
             f"The two right triangles have equal angles at the mirror, so they are similar: $\\frac{{h}}{{{num(e)}}} = \\frac{{{b}}}{{{a}}}$. So $h = {num(e)} \\cdot {num(Q(b,a))} = {num(h)}$.",
             "Both triangles have a right angle on the ground and equal angles at the mirror.", [f"Eq(solve(x/{S(e)} - Rational({b},{a}), x)[0], {S(h)})"], fig=fig)


@X.kind("recall", 1, [(8, 12, 10, 12), (6, 9, 12, 10), (10, 14, 16, 15)])
def _(ab, bc, ac, rp):
    rq = Q(ac * rp, ab)
    return E(f"Triangle $ABC$ is similar to triangle $RPQ$, where $A$, $B$ and $C$ correspond to $R$, $P$ and $Q$. $AB = {ab}$, $BC = {bc}$, $AC = {ac}$ and $RP = {rp}$. What is the length of $RQ$?",
             n(rq), [(n(Q(bc * rp, ab)), "not-corresponding", "That is $PQ$, the side that corresponds to $BC$."), (n(Q(ac * ab, rp)), "upside-down"), (n(ac + rp - ab), "arith", "Matching sides have equal ratios, not equal differences."), (n(ac), "arith", "Similar triangles do not have to be the same size.")],
             f"$RP$ corresponds to $AB$, so the scale factor is $\\frac{{{rp}}}{{{ab}}} = {num(Q(rp,ab))}$. $RQ$ corresponds to $AC$, so $RQ = {ac} \\cdot {num(Q(rp,ab))} = {num(rq)}$.",
             "Use the order of the letters. Which side of $ABC$ matches $RQ$?", [f"Eq({ac}*Rational({rp},{ab}), {S(rq)})"])


@X.kind("reverse", 3, [(6, 8, 12, 24), (4, 6, 8, 24), (10, 12, 15, 60)])
def _(a, b, c, s):
    p = a + b + c
    ks = [Q(s, t) for t in (a, b, c)]
    return E(f"The sides of a triangle have lengths ${a}$, ${b}$ and ${c}$. A similar triangle has one side of length ${s}$. What is the greatest possible perimeter of the similar triangle?",
             n(p * ks[0]), [(n(p * ks[2]), "case-missing", f"That is the smallest possible perimeter, when ${s}$ is the longest side."), (n(p * ks[1]), "case-missing", f"The side of length ${s}$ can also be the shortest side."), (n(p + s), "arith", "Similar triangles are compared by multiplying, not by adding."), (n(p + 3 * (s - a)), "arith", "Similar triangles are compared by multiplying, not by adding.")],
             f"The perimeter is greatest when the scale factor is greatest, and that happens when ${s}$ matches the shortest side, ${a}$. The factor is $\\frac{{{s}}}{{{a}}} = {num(ks[0])}$ and the perimeter is ${p} \\cdot {num(ks[0])} = {num(p*ks[0])}$.",
             f"The side of length ${s}$ can match any of the three sides. Which match makes the triangle largest?", [f"Eq(({a}+{b}+{c})*Max(Rational({s},{a}), Rational({s},{b}), Rational({s},{c})), {S(p*ks[0])})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, "Similar triangles: areas and proportions",
          "Areas follow the square of the scale factor. Triangles with one height compare by their bases.",
          "Connect lengths with areas inside a triangle and use proportional segments.",
          "Find the ratio of the lengths first, then square it for areas.")


@F_.kind("figure", 2, [(2, 3, 8), (3, 1, 27), (2, 1, 20)])
def _(a, b, s):
    T = Q(s * (a + b) ** 2, a * a)
    Bp, Cp, Ap = tri(58, 66, 7)
    t = b / (a + b)
    pts = {"A": Ap, "B": Bp, "C": Cp}
    pts["D"], pts["E"] = (tuple(Ap[i] * t + P[i] * (1 - t) for i in (0, 1)) for P in (Bp, Cp))
    return E(f"In the figure, $DE$ is parallel to $BC$ and $AD : DB = {a} : {b}$. The area of triangle $ADE$ is ${s}$. What is the area of the shaded region $DBCE$?",
             n(T - s), [(n(T), "stopped-early", "That is the area of the whole triangle $ABC$."), (n(Q(s * (a + b), a) - s), "linear-scaling", "The areas are in the ratio of the squares of the sides."), (n(Q(s * b * b, a * a)), "part-for-whole", "The region $DBCE$ is not a triangle similar to $ADE$. Find the whole triangle first."), (n(Q(s * b, a)), "linear-scaling")],
             f"$\\frac{{AB}}{{AD}} = \\frac{{{a+b}}}{{{a}}}$, so the area of $ABC$ is ${s} \\cdot \\left(\\frac{{{a+b}}}{{{a}}}\\right)^2 = {num(T)}$. The shaded area is ${num(T)} - {s} = {num(T-s)}$.",
             "Find the area of the whole triangle $ABC$ first.", [f"Eq({s}*Rational({a}+{b},{a})**2 - {s}, {S(T-s)})"],
             fig=geo(pts, [poly("DBCE", fill=True), poly("ABC")], show="ABCDE"))


@F_.kind("figure", 2, [(96,), (160,), (224,)])
def _(s):
    Bp, Cp, Ap = tri(55, 68, 8)
    mid = lambda u, v: tuple((u[i] + v[i]) / 2 for i in (0, 1))
    d, e, f = mid(Bp, Cp), mid(Cp, Ap), mid(Ap, Bp)
    g, h, k = mid(d, e), mid(e, f), mid(f, d)
    pts = {"a": Ap, "b": Bp, "c": Cp, "d": d, "e": e, "f": f, "g": g, "h": h, "k": k}
    return E(f"The area of the largest triangle in the figure is ${s}$. The corners of the second triangle are the midpoints of its sides. The corners of the shaded triangle are the midpoints of the sides of the second triangle. What is the area of the shaded triangle?",
             n(Q(s, 16)), [(n(Q(s, 4)), "linear-scaling", "The sides of the shaded triangle are $\\frac{1}{4}$ as long as those of the largest one. Square that factor for the area."), (n(Q(s, 8)), "arith", "Each step divides the area by $4$, not once by $4$ and once by $2$."), (n(Q(s, 9)), "arith", "Each step cuts a triangle into four equal parts, not three.")],
             f"Joining midpoints makes a similar triangle with sides half as long, so its area is $\\left(\\frac{{1}}{{2}}\\right)^2 = \\frac{{1}}{{4}}$ of the area before. Two steps give $\\frac{{1}}{{4}} \\cdot \\frac{{1}}{{4}} \\cdot {s} = {num(Q(s,16))}$.",
             "What part of a triangle is left when you join the midpoints of its sides?", [f"Eq({s}*(Rational(1,2)*Rational(1,2))**2, {S(Q(s,16))})"],
             fig=geo(pts, [poly("abc"), poly("def"), poly("ghk", fill=True)], height=200))


@F_.kind("figure", 2, [(2, 3, 40), (1, 4, 60), (5, 3, 64)])
def _(p, q, s):
    abd = Q(s * p, p + q)
    Bp, Cp, Ap = tri(60, 52, 8)
    Dp = (8 * p / (p + q), 0)
    pts = {"A": Ap, "B": Bp, "C": Cp, "D": Dp, "E": ((Ap[0] + Dp[0]) / 2, Ap[1] / 2)}
    return E(f"In the figure, $D$ is on $BC$ with $BD : DC = {p} : {q}$, and $E$ is the midpoint of $AD$. The area of triangle $ABC$ is ${s}$. What is the area of the shaded triangle $ABE$?",
             n(abd / 2), [(n(abd), "stopped-early", "That is the area of triangle $ABD$. Point $E$ cuts it into two parts."), (n(Q(s * p, q) / 2), "part-for-whole", f"$BD$ is $\\frac{{{p}}}{{{p+q}}}$ of $BC$, not $\\frac{{{p}}}{{{q}}}$."), (n(abd / 4), "linear-scaling", "Triangles $ABE$ and $ABD$ are not similar. They have the same height from $B$, so the areas follow the bases."), (n(Q(s * q, p + q) / 2), "not-corresponding", "That uses $DC$ in place of $BD$.")],
             f"Triangles $ABD$ and $ABC$ have the same height from $A$, so $ABD$ has $\\frac{{{p}}}{{{p+q}}}$ of the area: ${num(abd)}$. Triangles $ABE$ and $ABD$ have the same height from $B$, and $AE$ is half of $AD$. So the area of $ABE$ is ${num(abd/2)}$.",
             "Triangles with the same height have areas in the ratio of their bases.", [f"Eq({s}*Rational({p},{p}+{q})/2, {S(abd/2)})"],
             fig=geo(pts, [poly("ABC"), poly("ABE", fill=True), seg("A", "D")], show="ABCDE"))


@F_.kind("figure", 3, [(4, 9), (2, 8), (9, 16)])
def _(p, q):
    h = int(sqrt(p * q))
    assert h * h == p * q
    pts = {"A": (p, h), "B": (0, 0), "C": (p + q, 0), "D": (p, 0)}
    return E(f"In the figure, angle $BAC$ is a right angle and $AD$ is perpendicular to $BC$. $BD = {p}$ and $DC = {q}$. What is the length of $AD$?",
             n(h), [(n(Q(p + q, 2)), "arith", "$AD$ is not the average of the two parts. Use similar triangles."), (n(p * q), "stopped-early", "That is $AD^2$. Take the square root."), (n(q - p), "arith", "That is the difference of the two parts. Use similar triangles."), (n(p + q), "stopped-early", "That is $BC$.")],
             f"Triangles $ABD$ and $CAD$ are similar: both have a right angle at $D$, and $\\angle BAD = \\angle C$. So $\\frac{{AD}}{{{p}}} = \\frac{{{q}}}{{AD}}$, $AD^2 = {p*q}$ and $AD = {h}$.",
             "The two small triangles are similar. In each of them, find the side $AD$.", [f"Eq(sqrt({p}*{q}), {h})", f"Eq(({p}**2+{h}**2)+({q}**2+{h}**2), ({p}+{q})**2)"],
             fig=geo(pts, [poly("ABC"), seg("A", "D"), seg("B", "D", p, bare=True), seg("D", "C", q, bare=True), right("A", "B", "C"), right("D", "C", "A")], show="ABCD"))


@F_.kind("figure", 2, [(6, 9, 20), (9, 12, 28), (8, 6, 21)])
def _(p, q, t):
    x, y = Q(t * p, p + q), Q(t * q, p + q)
    s1 = 0.9
    v1, v2 = p * s1, q * s1
    cA = sqrt(1 - s1 * s1)
    sB = v1 / float(x)
    cB = sqrt(1 - sB * sB)
    top = v1 + v2
    A_, B_, C_ = (0, top), (-p * cA, v2), (-(p + q) * cA, 0)
    g = 3.5
    D_, E_, F__ = (g, top), (g + float(x) * cB, v2), (g + t * cB, 0)
    lo, hi = C_[0] - 2, F__[0] + 2
    pts = {"A": A_, "B": B_, "C": C_, "D": D_, "E": E_, "F": F__}
    for i, yy in enumerate((top, v2, 0)):
        pts[f"l{i}"], pts[f"r{i}"] = (lo, yy), (hi, yy)
    return E(f"Three parallel lines cross two other lines, as shown. $AB = {p}$, $BC = {q}$ and $DF = {t}$. What is the length of $EF$?",
             n(y), [(n(x), "not-corresponding", "That is $DE$. The segment $EF$ matches $BC$."), (n(Q(t * p, q)), "part-for-whole", f"$BC$ is $\\frac{{{q}}}{{{p+q}}}$ of $AC$. Compare parts with wholes on both lines."), (n(Q(t, 2)), "arith", "The parallel lines are not equally far apart."), (n(q), "arith", "$EF$ and $BC$ are in the same proportion, but they are not equal.")],
             f"Parallel lines cut the two lines in the same ratio, so $\\frac{{EF}}{{DF}} = \\frac{{BC}}{{AC}} = \\frac{{{q}}}{{{p+q}}}$. $EF = {t} \\cdot \\frac{{{q}}}{{{p+q}}} = {num(y)}$.",
             "What part of $AC$ is $BC$?", [f"Eq({t}*Rational({q},{p}+{q}), {S(y)})"],
             fig=geo(pts, [seg("l0", "r0"), seg("l1", "r1"), seg("l2", "r2"), seg("A", "C"), seg("D", "F"), seg("A", "B", p, bare=True), seg("B", "C", q, bare=True)], show="ABCDEF"))


# ---------------------------------------------------------------- G
G = Part("G", 2, "Check the reasoning",
         "Find the wrong step, or test whether a claim holds.",
         "Test statements about angles and triangles and repair wrong arguments.",
         "Name the fact behind each step. If no fact supports it, the step is wrong.")


@G.kind("find-the-mistake", 1, [(0,), (1,), (2,)])
def _(i):
    st, ans, wr, why, chk = [
        ("Lines $p$ and $q$ are parallel. Two angles on the same side of a transversal, between $p$ and $q$, measure $(3x + 10)^\\circ$ and $(2x + 20)^\\circ$. Leo wrote $3x + 10 = 2x + 20$ and got $x = 10$. What is the correct value of $x$?", 30,
         [(10, "equal-not-supplementary", "That is Leo's answer. These angles add up to $180^\\circ$."), (100, "stopped-early", "That is the size of one of the angles."), (12, "arith", "The sum of the two angles is $180^\\circ$, not $90^\\circ$.")],
         "Angles between parallel lines on the same side of a transversal add up to $180^\\circ$: $(3x + 10) + (2x + 20) = 180$. So $5x = 150$ and $x = 30$.", "Eq(solve(3*x+10+2*x+20-180, x)[0], 30)"),
        ("Lines $p$ and $q$ are parallel. Two corresponding angles at a transversal measure $(4x + 6)^\\circ$ and $(6x - 34)^\\circ$. Leo wrote $(4x + 6) + (6x - 34) = 180$ and got $x = 20.8$. What is the correct value of $x$?", 20,
         [("20.8", "equal-not-supplementary", "That is Leo's answer. Corresponding angles are equal."), (86, "stopped-early", "That is the size of one of the angles."), (94, "stopped-early", "That is an angle next to the marked ones.")],
         "Corresponding angles at parallel lines are equal: $4x + 6 = 6x - 34$. So $2x = 40$ and $x = 20$.", "Eq(solve(4*x+6-(6*x-34), x)[0], 20)"),
        ("In triangle $ABC$, $AB = AC$. Angle $A$ measures $3x^\\circ$ and angle $B$ measures $(2x + 6)^\\circ$. Leo wrote $3x = 2x + 6$ and got $x = 6$. What is the correct value of $x$?", 24,
         [(6, "wrong-equal-pair", "That is Leo's answer. The equal sides meet at $A$, so angle $A$ is not one of the equal angles."), (72, "stopped-early", "That is the measure of angle $A$."), (54, "stopped-early", "That is the measure of angle $B$.")],
         "The equal sides meet at $A$, so angles $B$ and $C$ are equal: $3x + 2(2x + 6) = 180$. So $7x = 168$ and $x = 24$.", "Eq(solve(3*x+2*(2*x+6)-180, x)[0], 24)")][i]
    return E(st, n(ans), [(f"${w[0]}$", *w[1:]) for w in wr], why, "Which fact links the two angles: are they equal, or do they add up to something?", [chk])


@G.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    st, ans, wr, why, hint = [
        ("Two isosceles triangles each have an angle of $100^\\circ$. Are the triangles always, sometimes or never similar?", "Always",
         [("Sometimes", "case-missing", "An angle of $100^\\circ$ can only be the one between the equal sides, so there is only one case."), ("Never", "arith", "Both triangles have the angles $100^\\circ$, $40^\\circ$ and $40^\\circ$."), ("Only when their sides are equal", "arith", "Then they are congruent. Similar triangles need only equal angles.")],
         "A triangle cannot have two angles of $100^\\circ$. So the other two angles are the equal ones, and each is $40^\\circ$. Both triangles have the same three angles, so they are always similar.", "Find the other two angles of each triangle."),
        ("Two triangles have equal areas. Are they always, sometimes or never congruent?", "Sometimes",
         [("Always", "arith", "A triangle with base $6$ and height $2$ and one with base $4$ and height $3$ have equal areas and different shapes."), ("Never", "arith", "Two copies of one triangle have equal areas and are congruent."), ("Only when both are right triangles", "arith", "Right triangles with legs $3$, $4$ and $2$, $6$ have equal areas but are not congruent.")],
         "Two copies of one triangle are congruent and have equal areas. But base $6$ with height $2$ and base $4$ with height $3$ also give equal areas. So it is true sometimes.", "Look for two different triangles with area $6$."),
        ("Two angles of one triangle are supplementary, which means that their sum is $180^\\circ$. Is this always, sometimes or never possible?", "Never",
         [("Always", "arith", "Try a triangle with three angles of $60^\\circ$."), ("Sometimes", "arith", "The third angle would be $0^\\circ$ in every case."), ("Only in an obtuse triangle", "arith", "Even with an obtuse angle, two angles leave something for the third.")],
         "The three angles add up to $180^\\circ$. If two of them already make $180^\\circ$, the third is $0^\\circ$, which is not a triangle. It is never possible.", "What would be left for the third angle?")][i]
    return E(st, ans, wr, why, hint, None)


@G.kind("find-the-mistake", 2, [(20, 45), (12, 48), (50, 18)])
def _(a, b):
    r = Q(b, a)
    k = Q(int(sqrt(r.p)), int(sqrt(r.q)))
    assert k * k == r
    return E(f"Two similar triangles have areas ${a}$ and ${b}$. Rosa says that each side of the second triangle is ${num(r)}$ times as long as the matching side of the first. What number should replace ${num(r)}$?",
             n(k), [(n(r), "linear-scaling", "That is the ratio of the areas. The ratio of the sides is its square root."), (n(r * r), "linear-scaling", "Take the square root of the ratio of the areas. Do not square it."), (n(1 / k), "upside-down", "That goes from the second triangle to the first."), (n(r / 2), "arith", "Take the square root, not one half.")],
             f"The ratio of the areas is $\\frac{{{b}}}{{{a}}} = {num(r)}$. It is the square of the ratio $k$ of the sides, so $k = \\sqrt{{{num(r)}}} = {num(k)}$.",
             "How does an area change when every side is multiplied by $k$?", [f"Eq(sqrt(Rational({b},{a})), {S(k)})"])


@G.kind("reverse", 2, [(50, 60, 70), (48, 75, 57), (38, 92, 50)])
def _(a, b, c):
    assert a + b + c == 180
    return E(f"Triangle $ABC$ has angles of ${a}^\\circ$ and ${b}^\\circ$. Triangle $DEF$ has angles of ${c}^\\circ$ and $x^\\circ$. What are all the values of $x$ for which the two triangles are similar?",
             f"${a}$ and ${b}$", [(f"only ${a}$", "case-missing", f"The angle $x^\\circ$ can also match the angle of ${b}^\\circ$."), (f"only ${b}$", "case-missing", f"The angle $x^\\circ$ can also match the angle of ${a}^\\circ$."), (f"${a}$, ${b}$ and ${c}$", "arith", f"With two angles of ${c}^\\circ$ the third angle would be ${180-2*c}^\\circ$, which triangle $ABC$ does not have.")],
             f"The third angle of $ABC$ is $180^\\circ - {a}^\\circ - {b}^\\circ = {c}^\\circ$. So the triangles are similar when the other two angles of $DEF$ are ${a}^\\circ$ and ${b}^\\circ$, in either order. So $x$ is ${a}$ or ${b}$.",
             "Find the third angle of triangle $ABC$ first.", [f"Eq(180 - {a} - {b}, {c})", f"Eq(180 - {c} - {a}, {b})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, "Several facts together",
         "Look for equal angles first. They often give similar or isosceles triangles.",
         "Combine angle facts and similarity in new figures.",
         "Mark every equal angle you can find, then look for similar or isosceles triangles.")


@H.kind("modelling", 2, [((0, 6), (10, 4)), ((0, 3), (12, 6)), ((0, 8), (9, 4))])
def _(a, b):
    r = Q(b[0] * a[1], a[1] + b[1])
    return E(f"A ball rolls from $A$ to a point $R$ on the $x$-axis, bounces off, and rolls to $B$. The two parts of its path make equal angles with the $x$-axis. The figure shows $A({a[0]},\\ {a[1]})$ and $B({b[0]},\\ {b[1]})$. What is the $x$-coordinate of $R$?",
             n(r), [(n(b[0] - r), "not-corresponding", "That is the distance from $R$ to the point below $B$."), (n(Q(b[0], 2)), "arith", "$R$ is halfway only when $A$ and $B$ have the same height."), (n(Q(b[0] * min(a[1], b[1]), max(a[1], b[1]))), "part-for-whole", f"The two bases add up to ${b[0]}$. Neither of them is the whole distance."), (n(b[0]), "arith", "That is the $x$-coordinate of $B$.")],
             f"The path makes two similar right triangles with heights ${a[1]}$ and ${b[1]}$. If $R$ is at $x$, then $\\frac{{x}}{{{a[1]}}} = \\frac{{{b[0]} - x}}{{{b[1]}}}$. So ${b[1]}x = {a[1]}({b[0]} - x)$ and $x = {num(r)}$.",
             "Draw the heights from $A$ and $B$ to the $x$-axis. What can you say about the two triangles?", [f"Eq(solve(x*{b[1]} - {a[1]}*({b[0]}-x), x)[0], {S(r)})"],
             fig=plane(x=(-1, 13), y=(-1, 9), points=[(*a, "A"), (*b, "B")]))


@H.kind("figure", 3, [(64,), (58,), (70,)])
def _(t):
    x = 180 - 2 * t
    w = 2.2
    P_, Q_ = (0, 0), (w / tan(radians(t)), w)
    pts = {"P": P_, "Q": Q_, "a": (-5, 0), "b": (-5, w), "c": (4, 0), "d": (4, w), "e": at(P_, 4, 2 * t), "f": at(Q_, 4 - Q_[0], 2 * t)}
    fig = geo(pts, [seg("a", "P"), seg("b", "Q"), seg("a", "b"), seg("P", "c", dashed=True), seg("Q", "d", dashed=True), seg("c", "d", dashed=True), poly("PQfe", fill=True), ang("P", "c", "Q", f"{t}°"), ang("Q", "f", "b", "x°")], show="PQ", height=210)
    return E("A strip of paper with parallel edges is folded along $PQ$, as shown. The dashed lines show where the right part of the strip was before the fold. What is the value of $x$?",
             n(x), [(n(t), "arith", f"The fold makes a second angle of ${t}^\\circ$. The angle $x^\\circ$ is what is left."), (n(180 - t), "supplement", f"There are two angles of ${t}^\\circ$ to take away: one before and one after the fold."), (n(2 * t), "supplement", "That is the angle next to $x^\\circ$."), (n(90 - t), "arith", "Nothing in the figure makes a right angle with $PQ$.")],
             f"Let $S$ be the point on the upper edge to the left of $Q$. The edges are parallel, so $\\angle PQS = {t}^\\circ$. The paper to the right of $PQ$ made an angle of $180^\\circ - {t}^\\circ = {180-t}^\\circ$ with $PQ$ at $Q$, and the fold keeps this angle. So $x = {180-t} - {t} = {x}$.",
             "A fold does not change the angle between the edge of the paper and $PQ$.", [f"Eq((180 - {t}) - {t}, {x})"], fig=fig)


@H.kind("figure", 3, [(12, 6), (15, 10), (12, 4)])
def _(b, h):
    s = Q(b * h, b + h)
    f = float(s)
    ax = b * 0.42
    l = ax * f / h
    pts = {"A": (ax, h), "B": (0, 0), "C": (b, 0), "p": (l, 0), "q": (l + f, 0), "r": (l + f, f), "s": (l, f), "F": (ax, 0)}
    return E(f"A square is drawn inside triangle $ABC$ with one side on $BC$ and its other two corners on $AB$ and $AC$, as shown. $BC = {b}$, and the height of the triangle from $A$ to $BC$ is ${h}$. What is the side length of the square?",
             n(s), [(n(Q(h, 2)), "arith", "The square does not have to reach half of the height."), (n(Q(b * h, 2)), "stopped-early", "That is the area of the triangle."), (n(Q(b * h, b - h)), "arith", f"The small triangle at the top has height ${h} - s$, not ${h} + s$.")],
             f"Let $s$ be the side. The triangle above the square is similar to $ABC$, with base $s$ and height ${h} - s$. So $\\frac{{s}}{{{b}}} = \\frac{{{h} - s}}{{{h}}}$, which gives ${h}s = {b*h} - {b}s$ and $s = \\frac{{{b*h}}}{{{b+h}}} = {num(s)}$.",
             "The small triangle above the square is similar to the whole triangle.", [f"Eq(solve(x/{b} - ({h}-x)/Integer({h}), x)[0], {S(s)})"],
             fig=geo(pts, [poly("ABC"), poly("pqrs", fill=True)], show="ABC"))


@H.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    s = 4.0
    sq = {"A": (0, 0), "B": (s, 0), "C": (s, s), "D": (0, s)}
    if i == 0:
        pts = {**sq, "E": (s / 2, -s * sqrt(3) / 2)}
        objs = [poly("ABCD"), poly("ABE"), seg("D", "E")]
        st, ans = "In the figure, $ABCD$ is a square and $ABE$ is an equilateral triangle. What is the measure, in degrees, of angle $AED$?", 15
        wr = [(30, "stopped-early", "That is the sum of the two equal angles in triangle $ADE$."), (45, "stopped-early", "That is angle $DEB$, the other part of angle $AEB$."), (60, "stopped-early", "That is the whole angle $AEB$.")]
        why = "$AD = AB = AE$, so triangle $ADE$ is isosceles. $\\angle DAE = 90^\\circ + 60^\\circ = 150^\\circ$. The other two angles are equal: $\\frac{180 - 150}{2} = 15$ degrees each."
        chk = "Eq(Rational(180 - (90 + 60), 2), 15)"
    elif i == 1:
        pts = {**sq, "E": (s / 2, s * sqrt(3) / 2)}
        objs = [poly("ABCD"), poly("ABE"), seg("D", "E"), seg("C", "E")]
        st, ans = "In the figure, $ABCD$ is a square, and $ABE$ is an equilateral triangle inside it. What is the measure, in degrees, of angle $DEC$?", 150
        wr = [(75, "stopped-early", "That is angle $AED$."), (120, "arith", "The three other angles at $E$ are not all $60^\\circ$ or $90^\\circ$. Find angle $AED$ first."), (210, "stopped-early", "That is the sum of the other three angles at $E$. Take it away from $360^\\circ$.")]
        why = "$\\angle DAE = 90^\\circ - 60^\\circ = 30^\\circ$ and $AD = AE$, so $\\angle AED = \\frac{180 - 30}{2} = 75$ degrees. In the same way $\\angle BEC = 75^\\circ$. Around $E$: $360^\\circ - 60^\\circ - 75^\\circ - 75^\\circ = 150^\\circ$."
        chk = "Eq(360 - 60 - 2*Rational(180 - (90 - 60), 2), 150)"
    else:
        R = s / 2 / sin(PI / 5)
        cen = (0, 0)
        P5 = [at(cen, R, 270 - 36 + 72 * k) for k in range(5)]  # A, B at the bottom
        A_, B_ = P5[0], P5[1]
        pts = {"A": A_, "B": B_, "C": P5[2], "D": P5[3], "E": P5[4], "F": (A_[0], A_[1] - s), "G": (B_[0], B_[1] - s)}
        objs = [poly("ABCDE"), poly("ABGF"), seg("E", "F")]
        st, ans = "In the figure, $ABCDE$ is a regular pentagon and $ABGF$ is a square. Each angle of a regular pentagon measures $108^\\circ$. What is the measure, in degrees, of angle $AFE$?", 9
        wr = [(18, "stopped-early", "That is the sum of the two equal angles in triangle $AEF$."), (162, "stopped-early", "That is angle $EAF$."), (36, "arith", "That uses the angle of the pentagon. The angle of triangle $AEF$ at $A$ is different.")]
        why = "The angles around $A$ add up to $360^\\circ$, so $\\angle EAF = 360^\\circ - 108^\\circ - 90^\\circ = 162^\\circ$. $AE = AB = AF$, so triangle $AEF$ is isosceles and $\\angle AFE = \\frac{180 - 162}{2} = 9$ degrees."
        chk = "Eq(Rational(180 - (360 - 108 - 90), 2), 9)"
    return E(st, n(ans), [(n(w[0]), *w[1:]) for w in wr], why, "All sides in the figure that belong to the regular shapes are equal. Look for an isosceles triangle.", [chk], fig=geo(pts, objs, show=list(pts), height=230))


@H.kind("modelling", 2, [(6, Q(3, 2), 9), (Q(24, 5), Q(8, 5), 6), (Q(36, 5), Q(9, 5), 12)])
def _(H_, h, d):
    s = h * d / (H_ - h)
    pts = {"O": (0, 0), "T": (0, float(H_)), "p": (d, 0), "P": (d, float(h)), "S": (float(d + s), 0)}
    return E(f"A street lamp is ${num(H_)}$ meters above level ground. Tom is ${num(h)}$ meters tall and stands ${d}$ meters from the lamp post, as shown. How long is his shadow, in meters?",
             n(s), [(n(h * d / H_), "part-for-whole", f"The large triangle has base ${d} + s$, not ${d}$, where $s$ is the length of the shadow."), (n(d + s), "stopped-early", "That is the distance from the lamp post to the end of the shadow."), (n(Q(H_) * d / h), "upside-down"), (n(H_ - h), "arith", "That is how much higher the lamp is than Tom.")],
             f"Let $s$ be the length of the shadow. The triangles are similar: $\\frac{{s}}{{{num(h)}}} = \\frac{{{d} + s}}{{{num(H_)}}}$. So ${num(H_)}s = {num(h)}({d} + s)$, ${num(H_-h)}s = {num(h*d)}$ and $s = {num(s)}$.",
             "How long is the base of the large triangle?", [f"Eq(solve({S(H_)}*x - {S(h)}*({d} + x), x)[0], {S(s)})"],
             fig=geo(pts, [seg("O", "S"), seg("O", "T", f"{num(H_)} m"), seg("p", "P", color="accent"), seg("T", "S", dashed=True), seg("O", "p", f"{d} m", bare=True), right("O", "p", "T"), right("p", "S", "P")], height=190))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge",
         "Plan before you calculate.",
         "Solve problems where a chain of facts, or several cases, must be found.",
         "Name the angles or lengths with one letter and follow it through the whole figure.")


@Z.kind("figure", 3, [(30, 40, 35, 45), (28, 44, 38, 31), (42, 25, 36, 47)])
def _(*t):
    f = 180 - sum(t)
    tips = [*t, f]
    arcs = [0] * 5
    for i, v in enumerate(tips):
        arcs[(i + 2) % 5] = 2 * v
    d, pts = 90, {}
    for i, k in enumerate("ABCDE"):
        pts[k] = at((0, 0), 5, d)
        d -= arcs[i]
    assert f > 15
    return E(f"The figure shows a five-pointed star. The angles at the points $A$, $B$, $C$ and $D$ measure ${t[0]}^\\circ$, ${t[1]}^\\circ$, ${t[2]}^\\circ$ and ${t[3]}^\\circ$. What is the measure, in degrees, of the angle at the point $E$?",
             n(f), [(n(360 - sum(t)), "arith", "The five angles at the points add up to $180^\\circ$, not $360^\\circ$."), (n(180 - f), "stopped-early", "That is the sum of the four given angles."), (n(108), "arith", "The star is not regular, and $108^\\circ$ is an angle of a regular pentagon."), (n(Q(sum(t), 4)), "arith", "The fifth angle does not have to be the average of the others.")],
             f"Let $BE$ and $BD$ meet $AC$ at $X$ and $Y$. In triangle $XCE$ the exterior angle at $X$ is $\\angle C + \\angle E$. In triangle $YAD$ the exterior angle at $Y$ is $\\angle A + \\angle D$. These are two angles of triangle $BXY$, so the five angles at the points add up to $180^\\circ$. The angle at $E$ is $180 - ({t[0]} + {t[1]} + {t[2]} + {t[3]}) = {f}$ degrees.",
             "Use exterior angles to move all five angles into one small triangle.", [f"Eq(180 - ({'+'.join(map(str, t))}), {f})"],
             fig=geo(pts, [seg("A", "C"), seg("C", "E"), seg("E", "B"), seg("B", "D"), seg("D", "A")], show="ABCDE", height=210))


@Z.kind("figure", 3, [(3, 5), (2, 3), (4, 6)])
def _(p, q):
    a, b = p * p, q * q
    h = 5.2
    y = h * q / (p + q)
    k = 8 / q
    A_, B_ = (0, 0), (8, 0)
    D_ = (1.4, h)
    C_ = (1.4 + k * p, h)
    E_ = tuple(A_[i] + (C_[i] - A_[i]) * q / (p + q) for i in (0, 1))
    pts = {"A": A_, "B": B_, "C": C_, "D": D_, "E": E_}
    T = (p + q) ** 2
    return E(f"In trapezoid $ABCD$, $AB$ is parallel to $CD$, and the diagonals meet at $E$. The area of triangle $CDE$ is ${a}$ and the area of triangle $ABE$ is ${b}$. What is the area of the trapezoid?",
             n(T), [(n(a + b), "stopped-early", "The triangles on the left and on the right are missing."), (n(2 * (a + b)), "arith", "The two other triangles together are not as large as these two."), (n(a + b + p * q), "stopped-early", "Only one of the two side triangles was added.")],
             f"Triangles $CDE$ and $ABE$ are similar, and their areas are in the ratio ${a} : {b}$, so $CE : EA = {p} : {q}$. Triangles $CDE$ and $ADE$ have the same height from $D$, so the area of $ADE$ is ${a} \\cdot \\frac{{{q}}}{{{p}}} = {p*q}$. Triangle $BCE$ also has area ${p*q}$. The total is ${a} + {b} + 2 \\cdot {p*q} = {T}$.",
             "Find $CE : EA$ from the similar triangles. Then compare triangles that share a height.", [f"Eq({a} + {b} + 2*{a}*sqrt(Rational({b},{a})), {T})"],
             fig=geo(pts, [poly("ABCD"), seg("A", "C"), seg("B", "D")], show="ABCDE"))


@Z.kind("reverse", 3, [(4, 12, 14, 6, 8), (2, 18, 15, 3, 12), (3, 12, 13, 4, 9)])
def _(p, q, c, u, v):
    assert u + v == c and u * v == p * q
    w = Q(p * c, p + q)
    vals = sorted([w, Q(u), Q(v)])
    assert len(set(vals)) == 3
    pts = {"A": (0, 0), "B": (c, 0), "C": (0, p), "D": (c, q)}
    show = ", ".join(n(t) for t in vals[:2]) + " and " + n(vals[2])
    return E(f"In the figure, $AC$ and $BD$ are perpendicular to $AB$, with $AC = {p}$, $BD = {q}$ and $AB = {c}$. A point $P$ is placed on $AB$ so that triangle $ACP$ is similar to the triangle with corners $B$, $D$ and $P$, in any order of the corners. What are all the possible lengths of $AP$?",
             show, [(f"only {n(w)}", "case-missing", "In that case the angles at $P$ are equal. The angle at $P$ in one triangle can also equal the angle at $D$ in the other."), (f"{n(u)} and {n(v)}", "case-missing", "The two angles at $P$ can also be equal."), (f"only {n(Q(c, 2))}", "arith", "$P$ does not have to be the midpoint of $AB$.")],
             f"Let $AP = x$, so $PB = {c} - x$. Both triangles have a right angle, so there are two ways to match the legs. First: $\\frac{{x}}{{{p}}} = \\frac{{{c} - x}}{{{q}}}$ gives $x = {num(w)}$. Second: $\\frac{{x}}{{{p}}} = \\frac{{{q}}}{{{c} - x}}$ gives $x({c} - x) = {p*q}$, so $x = {u}$ or $x = {v}$.",
             "The right angles match. In how many ways can the other two angles match?", [f"Eq(solve(x*{q} - {p}*({c}-x), x)[0], {S(w)})", f"Eq(solve(x*({c}-x) - {p}*{q}, x)[0], {u})", f"Eq(solve(x*({c}-x) - {p}*{q}, x)[1], {v})"],
             fig=geo(pts, [seg("A", "B", c), seg("A", "C", p), seg("B", "D", q), right("A", "B", "C"), right("B", "A", "D")], show="ABCD"))


@Z.kind("figure", 3, [(19,), (22,), (15,)])
def _(a):
    t = radians(a)
    r = 1.0
    # A on both arms; B on the lower arm, C on the upper, D on the lower, E on the upper
    B_ = (r, 0)
    C_ = at((0, 0), 2 * r * cos(t), a)
    D_ = (B_[0] + 2 * r * cos(2 * t), 0)
    dE = 2 * r * cos(t) + 2 * r * cos(3 * t)
    E_ = at((0, 0), dE, a)
    pts = {"A": (0, 0), "B": B_, "C": C_, "D": D_, "E": E_, "F": (D_[0] + 1.5, 0), "G": at((0, 0), dE + 0.6, a)}
    fig = geo(pts, [seg("A", "F"), seg("A", "G"), seg("B", "C", ticks=1), seg("C", "D", ticks=1), seg("D", "E", ticks=1), seg("A", "B", ticks=1), ang("D", "F", "E", f"{4*a}°")], show="ABCDEF", height=180)
    return E(f"In the figure, $A$, $B$, $D$ and $F$ lie on one line, and $A$, $C$ and $E$ lie on another. $AB = BC = CD = DE$, and angle $EDF$ measures ${4*a}^\\circ$. What is the measure, in degrees, of angle $A$?",
             n(a), [(n(2 * a), "arith", "That is angle $CBD$. Follow the chain one triangle further."), (n(Q(4 * a, 3)), "arith", f"There is one more step in the chain: the angles are $x$, $2x$, $3x$ and then $4x$."), (n(Q(4 * a, 5)), "arith", "Each new exterior angle adds one $x$. Count the triangles again."), (n(3 * a), "stopped-early", "That is angle $DCE$.")],
             f"Let angle $A$ be $x^\\circ$. $AB = BC$, so $\\angle ACB = x^\\circ$ and the exterior angle $\\angle CBD = 2x^\\circ$. $BC = CD$, so $\\angle CDB = 2x^\\circ$ and in triangle $ACD$ the exterior angle $\\angle DCE = 3x^\\circ$. $CD = DE$, so $\\angle CED = 3x^\\circ$ and in triangle $ADE$ the exterior angle $\\angle EDF = 4x^\\circ$. So $4x = {4*a}$ and $x = {a}$.",
             "Call angle $A$ $x^\\circ$ and find the angles of each isosceles triangle in turn.", [f"Eq(solve(x + (x + (x + x)) - {4*a}, x)[0], {a})"], fig=fig)


PARTS = [A, B, C, D, X, F_, G, H, Z]
