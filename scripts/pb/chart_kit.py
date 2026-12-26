"""Diagrams for counting, probability and statistics, one look for the whole course (needs bank_kit).
Any text may be a plain value or a (mn, en) pair. Every function returns the (mn, en) pair of figures for P(..., fig=...).
Values are drawn to scale; a value the pupil must read has to sit on a grid line, and that is asserted."""
import math
from fractions import Fraction as Fr
from bank_kit import arc, circle, geo_fig, note, plane, polygon, seg


def _t(v, k):
    return str(v[k] if isinstance(v, tuple) else v)


def _two(f):
    return f(0), f(1)


def _on(v, step, what):
    assert (Fr(str(v)) / Fr(str(step))).denominator == 1, f"{what} {v} is not on a grid line (step {step})"


def tree(branches, height=None, dx=7.0, gap=2.7):
    """Branches that may differ at every node: [(label on the branch, name at its end, [branches]), ...]; a leaf has [] or
    nothing third. tree([("2/5", "R", [("1/4", "R"), ("3/4", "B")]), ("3/5", "B", [("1/2", "R"), ("1/2", "B")])]). A label may be None or "?"."""
    size = lambda b: sum(map(size, b[2])) if len(b) > 2 and b[2] else 1
    n = sum(map(size, branches))

    def draw(k):
        pts, objs, lab = {"t": (0, 0)}, [], {}

        def grow(pid, bs, x, lo):
            for i, b in enumerate(bs):
                q, w = f"{pid}{i}", size(b)
                pts[q], lab[q] = (x, -gap * (lo + w / 2 - n / 2)), _t(b[1], k)
                objs.append(seg(pid, q))
                if b[0] is not None:  # the number stands above a rising branch, below a falling one
                    (x0, y0), (x1, y1) = pts[pid], pts[q]
                    pts[f"m{q}"] = (x0 + .55 * (x1 - x0), y0 + .55 * (y1 - y0) + (.75 if y1 > y0 or (y1 == y0 and i == 0) else -.75))
                    objs.append(note(f"m{q}", _t(b[0], k)))
                if len(b) > 2 and b[2]:
                    grow(q, b[2], x + dx, lo)
                lo += w
        grow("t", branches, dx, 0)
        f = geo_fig(pts, objs, show=list(lab), height=height or max(150, 36 * n + 60))
        for p in f["geo"]["points"]:
            p["label"] = lab.get(p["id"], "")
        return f
    return _two(draw)


def _arcpts(cx, cy, r, a, b, n=40):
    return [(cx + r * math.cos(math.radians(a + (b - a) * i / n)), cy + r * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]


def venn(a="", ab="", b="", out="", names=("A", "B"), shade=(), height=190):
    """Two sets inside a frame. a, ab, b, out: what is written in each part. shade: any of "a", "ab", "b", "out"."""
    r, d = 2.9, 3.4
    h = math.degrees(math.acos(d / 2 / r))
    part = {"a": _arcpts(0, 0, r, h, 360 - h) + _arcpts(d, 0, r, 180 + h, 180 - h),
            "b": _arcpts(d, 0, r, 180 - h, -180 + h) + _arcpts(0, 0, r, -h, h),
            "ab": _arcpts(0, 0, r, -h, h) + _arcpts(d, 0, r, 180 - h, 180 + h)}

    def draw(k):
        w = [.42 * max(0, len(_t(v, k)) - 4) for v in names]  # a long name needs a wider frame
        pts = {"o0": (0, 0), "o1": (d, 0), **{f"c{i}": p for i, p in enumerate(((-3.8 - w[0], -3.6), (d + 3.8 + w[1], -3.6), (d + 3.8 + w[1], 4.1), (-3.8 - w[0], 4.1)))}}
        frame, objs = [f"c{i}" for i in range(4)], []
        if "out" in shade:
            objs += [polygon(*frame, fill=True), circle("o0", r, fill="paper"), circle("o1", r, fill="paper")]
        for s in shade:
            if s != "out":
                pts.update({f"{s}{i}": p for i, p in enumerate(part[s])})
                objs.append(polygon(*[f"{s}{i}" for i in range(len(part[s]))], fill=True))
        objs += [polygon(*frame), circle("o0", r), circle("o1", r)]
        for j, (x, y, v) in enumerate(((-2.6 - w[0] / 2, 3.1 if w[0] else 2.75, names[0]), (d + 2.6 + w[1] / 2, 3.1 if w[1] else 2.75, names[1]), (-1.2, 0, a), (d / 2, 0, ab), (d + 1.2, 0, b), (d + 3.1, -2.9, out))):
            if _t(v, k):
                pts[f"n{j}"] = (x, y)
                objs.append(note(f"n{j}", _t(v, k)))
        return geo_fig(pts, objs, height=height)
    return _two(draw)


def venn3(parts, names=("A", "B", "C"), height=230):
    """Three sets: parts = {"a": 5, "b": .., "c": .., "ab": .., "ac": .., "bc": .., "abc": .., "out": ..}; leave out what is not given."""
    r = 2.9
    at = {"a": (-2.5, 1.55), "b": (2.5, 1.55), "c": (0, -3.1), "ab": (0, 2.0), "ac": (-1.75, -1.0), "bc": (1.75, -1.0), "abc": (0, .15), "out": (4.6, -4.4)}

    def draw(k):
        pts = {"o0": (-1.6, 1), "o1": (1.6, 1), "o2": (0, -1.8), **{f"c{i}": p for i, p in enumerate(((-5.4, -5.1), (5.4, -5.1), (5.4, 4.9), (-5.4, 4.9)))}}
        objs = [polygon(*[f"c{i}" for i in range(4)]), *(circle(f"o{i}", r) for i in range(3))]
        for j, (p, v) in enumerate([(at[q], v) for q, v in parts.items()] + list(zip(((-4.2, 3.6), (4.2, 3.6), (-2.8, -4.2)), names))):
            pts[f"n{j}"] = p
            objs.append(note(f"n{j}", _t(v, k)))
        return geo_fig(pts, objs, height=height)
    return _two(draw)


def hist(lo, w, counts, xl, yl, yStep=1):
    """A histogram of equal classes: the first starts at lo, each is w wide."""
    for c in counts:
        _on(c, yStep, "bar")
    top = (max(counts) // yStep + 1) * yStep
    r = [[(lo + i * w, 0), (lo + i * w, c), (lo + (i + 1) * w, c), (lo + (i + 1) * w, 0)] for i, c in enumerate(counts) if c]
    return _two(lambda k: plane(x=(lo, lo + w * len(counts)), y=(0, top), regions=r, paths=r, data=True, xStep=w, yStep=yStep, xLabel=_t(xl, k), yLabel=_t(yl, k)))


def dotplot(count, xl, yl, x=None, xStep=1):
    """count = {value: how many}."""
    pts = [(v, i) for v, c in count.items() for i in range(1, c + 1)]
    return _two(lambda k: plane(x=x or (min(count) - xStep, max(count) + xStep), y=(0, max(count.values()) + 1), points=pts, data=True, xStep=xStep, yStep=1, xLabel=_t(xl, k), yLabel=_t(yl, k)))


def distbars(ps, xl="x", yl=("Магадлал", "Probability"), step=.1):
    """The bar graph of a random variable: ps = {value: probability}, whole-number values."""
    f = lambda v: round(float(v), 4)
    for p in ps.values():
        _on(p, step, "bar")
    r = [[(x - .3, 0), (x - .3, f(p)), (x + .3, f(p)), (x + .3, 0)] for x, p in ps.items() if p]
    return _two(lambda k: plane(x=(min(ps) - 1, max(ps) + 1), y=(0, f(Fr(str(max(ps.values()))) + Fr(str(step)))), regions=r, paths=r, data=True, xStep=1, yStep=f(step), xLabel=_t(xl, k), yLabel=_t(yl, k)))


def bell(mu, sd, xl, shade=(), marks=(), others=(), x=None, step=None):
    """A normal curve. shade = [(from, to), ...] with None for an open end; marks: dashed verticals; others = [(mu, sd), ...] more curves.
    The axis is numbered at multiples of step, so mu and every shaded edge must be such multiples: choose step (and a narrower x) to fit, e.g. mu 100, sd 15: step=5, x=(55, 145)
    is too crowded, better mu 105 or sd 20."""
    for v in (mu, *(e for p in shade for e in p if e is not None)):
        _on(v, step or sd, "value on the axis")
    lo, hi = map(float, x or (mu - 4 * sd, mu + 4 * sd))
    cs = [(float(mu), float(sd)), *((float(u), float(s)) for u, s in others)]
    top = min(s for _, s in cs)
    line = lambda u, s, a, b, n: [(round(a + (b - a) * i / n, 4), round(1 + top / s * math.exp(-((a + (b - a) * i / n - u) / s) ** 2 / 2), 4)) for i in range(n + 1)]
    regs = []
    for a, b in shade:
        a, b = lo if a is None else float(a), hi if b is None else float(b)
        regs.append([(a, 1), *line(*cs[0], a, b, 60), (b, 1)])
    kw = {**({"regions": regs} if regs else {}), **({"verticals": [dict(x=float(v), dashed=True) for v in marks]} if marks else {})}
    return _two(lambda k: plane(x=(lo, hi), y=(1, 2.2), data=True, xStep=float(step or sd), yStep=100, xLabel=_t(xl, k), paths=[line(u, s, lo, hi, 120) for u, s in cs], **kw))


def cumulative(knots, xl, yl, xStep, yStep):
    """A cumulative frequency curve through knots [(x, total so far), ...], straight between them."""
    for x, y in knots:
        _on(x - knots[0][0], xStep, "x")
        _on(y, yStep, "y")
    assert all(b[1] >= a[1] for a, b in zip(knots, knots[1:]))
    return _two(lambda k: plane(x=(knots[0][0], knots[-1][0]), y=(0, knots[-1][1]), paths=[list(knots)], data=True, xStep=xStep, yStep=yStep, xLabel=_t(xl, k), yLabel=_t(yl, k)))


def box_outliers(lo, q1, md, q3, hi, outs, x, xStep, xl):
    """One box plot whose whiskers stop at the last ordinary values lo and hi; outliers are dots. (Several plain box plots: bank_kit.boxplots.)"""
    assert x[0] <= lo <= q1 <= md <= q3 <= hi <= x[1]
    f = 1.5 * (q3 - q1)
    assert lo >= q1 - f and hi <= q3 + f and all(o < q1 - f or o > q3 + f for o in outs), "outliers do not agree with the 1.5 IQR fences"
    box = [(q1, 1.4), (q3, 1.4), (q3, 2.6), (q1, 2.6)]
    return _two(lambda k: plane(x=x, y=(.5, 3.5), regions=[box], points=[(o, 2) for o in outs], data=True, xStep=xStep, yStep=100, xLabel=_t(xl, k), paths=[
        box + box[:1], [(md, 1.4), (md, 2.6)], [(lo, 2), (q1, 2)], [(q3, 2), (hi, 2)], [(lo, 1.7), (lo, 2.3)], [(hi, 1.7), (hi, 2.3)]]))


def streets(w, h, marks=None, closed=(), holes=(), path=(), height=170):
    """A street grid w blocks wide, h high. marks = {"A": (0, 0), "B": (w, h)}; closed = streets left out, [((x, y), (x2, y2)) one block long];
    holes = corners left out with all their streets; path = corners of a route drawn thick in colour."""
    shut = {frozenset(e) for e in closed}
    marks = marks or {"A": (0, 0), "B": (w, h)}
    names = {v: k for k, v in marks.items()}
    nm = lambda p: names.get(p, f"g{p[0]}_{p[1]}")
    pts = {nm((x, y)): (x, y) for x in range(w + 1) for y in range(h + 1) if (x, y) not in holes}
    objs = [seg(nm(p), nm(q)) for x in range(w + 1) for y in range(h + 1) for p, q in (((x, y), (x + 1, y)), ((x, y), (x, y + 1)))
            if nm(p) in pts and nm(q) in pts and frozenset((p, q)) not in shut]
    objs += [seg(nm(p), nm(q), color="accent") for p, q in zip(path, path[1:])]
    f = geo_fig(pts, objs, show=list(marks), height=height)
    return f, f


def table_round(labels, height=170):
    """People round a table: labels in order (a name, a letter, "?" or "" for an empty seat)."""
    n = len(labels)

    def draw(k):
        pts, objs = {"o": (0, 0)}, [circle("o", 2.2)]
        for i, l in enumerate(labels):
            t = math.pi / 2 - 2 * math.pi * i / n
            pts[f"p{i}"], pts[f"n{i}"] = (3 * math.cos(t), 3 * math.sin(t)), (3 * math.cos(t), 3 * math.sin(t))
            objs.append(circle(f"p{i}", .55, **({} if _t(l, k) else {"dashed": True})))
            if _t(l, k):
                objs.append(note(f"n{i}", _t(l, k)))
        return geo_fig(pts, objs, height=height)
    return _two(draw)


def slots(labels, height=62):
    """Places in a row, to be filled: ["5", "4", "?", ""]."""
    def draw(k):
        pts, objs = {}, []
        for i, l in enumerate(labels):
            for c, p in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
                pts[f"c{i}{c}"] = (1.35 * i + p[0], p[1])
            objs.append(polygon(*[f"c{i}{c}" for c in range(4)]))
            if _t(l, k):
                pts[f"n{i}"] = (1.35 * i + .5, .5)
                objs.append(note(f"n{i}", _t(l, k)))
        return geo_fig(pts, objs, height=height)
    return _two(draw)


def pascal(rows, hide=(), first=0, height=None):
    """Rows of Pascal's triangle, from row `first` to `rows`; hide = {(n, r), ...} shown as "?" ((n, r): "text" in a dict writes that text)."""
    pts, objs = {}, []
    for n in range(first, rows + 1):
        for r in range(n + 1):
            pts[f"n{n}_{r}"] = (2 * (r - n / 2), -1.15 * (n - first))
            objs.append(note(f"n{n}_{r}", (hide[(n, r)] if isinstance(hide, dict) else "?") if (n, r) in hide else math.comb(n, r)))
    f = geo_fig(pts, objs, height=height or 34 * (rows - first + 1) + 20)
    return f, f


def spinner(sectors, height=165):
    """A spinner to scale: sectors = [(label, angle in degrees), ...], clockwise from the top."""
    assert abs(sum(a for _, a in sectors) - 360) < 1e-9

    def draw(k):
        pts, objs, t = {"o": (0, 0)}, [circle("o", 3)], 90.0
        for i, (l, a) in enumerate(sectors):
            pts[f"e{i}"] = (3 * math.cos(math.radians(t)), 3 * math.sin(math.radians(t)))
            u, q = math.radians(t - a / 2), 2.05 if a >= 50 else 2.35
            pts[f"n{i}"] = (q * math.cos(u), q * math.sin(u))
            objs += [seg("o", f"e{i}"), note(f"n{i}", _t(l, k))]
            t -= a
        return geo_fig(pts, objs, height=height)
    return _two(draw)


def square_model(ps, qs, cells=None, rows=("", ""), cols=("", ""), shade=(), height=190):
    """A unit square cut by probabilities: widths ps (columns), heights qs (rows, from the top), to scale. cells[row][col] text; shade = {(row, col), ...}.
    rows and cols: names written at the left and above."""
    assert abs(sum(ps) - 1) < 1e-9 and abs(sum(qs) - 1) < 1e-9
    xs, ys = [0.0], [6.0]
    for p in ps:
        xs.append(xs[-1] + 6 * float(p))
    for q in qs:
        ys.append(ys[-1] - 6 * float(q))

    def draw(k):
        pts, objs = {}, []
        for i in range(len(qs)):
            for j in range(len(ps)):
                for c, p in enumerate(((xs[j], ys[i]), (xs[j + 1], ys[i]), (xs[j + 1], ys[i + 1]), (xs[j], ys[i + 1]))):
                    pts[f"q{i}{j}{c}"] = p
                objs.append(polygon(*[f"q{i}{j}{c}" for c in range(4)], **({"fill": True} if (i, j) in shade else {})))
                if cells and _t(cells[i][j], k):
                    pts[f"n{i}{j}"] = ((xs[j] + xs[j + 1]) / 2, (ys[i] + ys[i + 1]) / 2)
                    objs.append(note(f"n{i}{j}", _t(cells[i][j], k)))
        for i, l in enumerate(rows):
            if _t(l, k):
                pts[f"r{i}"] = (-1.0, (ys[i] + ys[i + 1]) / 2)
                objs.append(note(f"r{i}", _t(l, k)))
        for j, l in enumerate(cols):
            if _t(l, k):
                pts[f"k{j}"] = ((xs[j] + xs[j + 1]) / 2, 6.5)
                objs.append(note(f"k{j}", _t(l, k)))
        return geo_fig(pts, objs, height=height)
    return _two(draw)
