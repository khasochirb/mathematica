#!/usr/bin/env python3
"""
Figures for the 18 ЭШ teacher-written practice questions (tests 1, 2, 4, 5,
7; variants A and B) whose stems refer to a figure that was never drawn.

Each figure is built from named parameters chosen so that the variant's own
stored answer letter is the unique option the picture supports:

  1A/1B Q33  four labelled lines (the option equations); parallel pair visible
  1A/1B Q34  graph of g through chosen values at the asked x-positions
  2A/2B Q31  graph of f'(x) = k(x - r1)(x - r2) on a closed domain
  4A/4B Q8   number line, closed interval with filled endpoints
  4A/4B Q24  parabola f(x) = k(x - r1)(x - r2)
  4A    Q31  five small Venn diagrams (A)-(E), one shades A ∩ B̄
  4B    Q31  one Venn diagram shading Ā ∩ B
  5A/5B Q27  polynomial end behaviour (odd/+ and even/+)
  5A/5B Q30  parabola f(x) = (x - h)^2 + k on a grid
  7A/7B Q9   number line with five lettered points

House standard: pure black-on-white line art (dark mode inverts it), grey
fills no darker than 0.85, no alpha, axes with arrowheads, font >= 12,
dpi 200, tight bbox, white facecolor, target <= 50 KB.
Output: public/section1-figures/practice-<test><variant>-Q<n>.png
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle
from PIL import Image

REPO = Path(__file__).resolve().parent.parent.parent
OUT = REPO / "public" / "section1-figures"
OUT.mkdir(parents=True, exist_ok=True)

BLACK = "#000000"
GRID = "0.85"
FILL = "0.85"
plt.rcParams.update({
    "font.size": 13, "text.color": BLACK, "axes.edgecolor": BLACK,
    "axes.labelcolor": BLACK, "xtick.color": BLACK, "ytick.color": BLACK,
    "mathtext.default": "it", "hatch.color": BLACK,
})
N = 600  # samples per curve (>= 400)


def save(fig, name: str) -> None:
    path = OUT / f"{name}.png"
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    # Black-on-white only, so store as 8-bit greyscale: same pixels, ~half
    # the bytes of RGBA.
    Image.open(path).convert("L").save(path, optimize=True)
    kb = path.stat().st_size / 1024
    flag = "" if kb <= 50 else "  << OVER 50KB"
    print(f"  {name}.png  {kb:.1f} KB{flag}")


def fmt(t):
    return f"{t:g}".replace("-", "−")


def graph_axes(ax, xlim, ylim, xticks=(), yticks=(), grid=False,
               xlabels=None, ylabels=None, ylab="$y$", origin_label=True,
               xnudge=None):
    """Axis pair with arrowheads through the origin; only listed ticks are
    labelled. Optional light-grey integer grid (0.85)."""
    xlabels = xlabels or {}
    xnudge = xnudge or {}
    ylabels = ylabels or {}
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    if grid:
        for gx in range(int(np.ceil(xlim[0])), int(np.floor(xlim[1])) + 1):
            ax.plot([gx, gx], ylim, color=GRID, lw=0.6, zorder=0)
        for gy in range(int(np.ceil(ylim[0])), int(np.floor(ylim[1])) + 1):
            ax.plot(xlim, [gy, gy], color=GRID, lw=0.6, zorder=0)
    ax.annotate("", xy=(xlim[1], 0), xytext=(xlim[0], 0),
                arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=1.2))
    ax.annotate("", xy=(0, ylim[1]), xytext=(0, ylim[0]),
                arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=1.2))
    ax.text(xlim[1], -0.035 * (ylim[1] - ylim[0]), "$x$", ha="right",
            va="top")
    ax.text(0.02 * (xlim[1] - xlim[0]), ylim[1], ylab, ha="left", va="top")
    tick = 0.012 * (ylim[1] - ylim[0])
    for t in xticks:
        ax.plot([t, t], [-tick, tick], color=BLACK, lw=1)
        ax.text(t + xnudge.get(t, 0), -2.5 * tick, xlabels.get(t, fmt(t)),
                ha="center", va="top", fontsize=12, zorder=1,
                bbox=dict(fc="white", ec="none", pad=0.5))
    tickx = 0.012 * (xlim[1] - xlim[0])
    for t in yticks:
        ax.plot([-tickx, tickx], [t, t], color=BLACK, lw=1)
        ax.text(-2.0 * tickx, t, ylabels.get(t, fmt(t)), ha="right",
                va="center", fontsize=12, zorder=1,
                bbox=dict(fc="white", ec="none", pad=0.5))
    if origin_label:
        ax.text(-1.8 * tickx, -2.5 * tick, "0", ha="right", va="top",
                fontsize=12)


# ---------------------------------------------------------------- Q33 lines
def lines_figure(name, lines, xlim, ylim, ticks):
    """lines: list of (slope, intercept, label, label_x, side); side is
    +1 to put the label right of the line, -1 for left."""
    fig, ax = plt.subplots(figsize=(5.6, 5.0))
    graph_axes(ax, xlim, ylim, ticks, ticks, grid=True)
    x = np.linspace(xlim[0], xlim[1], N)
    for m, b, lab, lx, side in lines:
        y = m * x + b
        y = np.where((y >= ylim[0]) & (y <= ylim[1]), y, np.nan)
        ax.plot(x, y, color=BLACK, lw=1.8)
        ly = m * lx + b
        ax.text(lx + 0.3 * side, ly, lab, fontsize=12,
                ha="left" if side > 0 else "right", va="center",
                bbox=dict(fc="white", ec="none", pad=1))
    save(fig, name)


def q33_1a():
    # Options use y=x+2, x-y=3, y=-2x+2, y=-1.5x-3. Only y=x+2 // x-y=3.
    lines_figure("practice-1a-Q33", [
        (1, 2, "$y=x+2$", 2.3, 1),
        (1, -3, "$x-y=3$", 4.2, 1),
        (-2, 2, "$y=-2x+2$", -1.9, -1),
        (-1.5, -3, "$y=-1.5x-3$", -0.33, -1),
    ], (-7, 7), (-7, 7), [-6, -4, -2, 2, 4, 6])


def q33_1b():
    # Options use y=2-x, y=x+3, 2x-y=4, -x-y=1. Parallel pair: y=2-x, -x-y=1.
    lines_figure("practice-1b-Q33", [
        (-1, 2, "$y=2-x$", 3.6, 1),
        (1, 3, "$y=x+3$", 2.4, 1),
        (2, -4, "$2x-y=4$", -0.8, -1),
        (-1, -1, "$-x-y=1$", -5.6, 1),
    ], (-7, 7), (-7, 7), [-6, -4, -2, 2, 4, 6])


# ---------------------------------------------------------------- Q34 g(x)
def smooth_through(xs, ys, x):
    """Natural cubic spline through the knots (C2-smooth, no kinks); the
    curve passes exactly through every (xs[i], ys[i])."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    n = len(xs)
    h = np.diff(xs)
    A = np.zeros((n, n))
    rhs = np.zeros(n)
    A[0, 0] = A[-1, -1] = 1
    for i in range(1, n - 1):
        A[i, i - 1], A[i, i], A[i, i + 1] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        rhs[i] = 6 * ((ys[i + 1] - ys[i]) / h[i] - (ys[i] - ys[i - 1]) / h[i - 1])
    M = np.linalg.solve(A, rhs)
    i = np.clip(np.searchsorted(xs, x) - 1, 0, n - 2)
    t1, t0 = xs[i + 1] - x, x - xs[i]
    return (M[i] * t1**3 + M[i + 1] * t0**3) / (6 * h[i]) \
        + (ys[i] / h[i] - M[i] * h[i] / 6) * t1 \
        + (ys[i + 1] / h[i] - M[i + 1] * h[i] / 6) * t0


def g_figure(name, knots_x, knots_y, xlim, ylim, xticks, yticks, label_at,
             origin_label=True):
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    graph_axes(ax, xlim, ylim, xticks, yticks, grid=True,
               origin_label=origin_label)
    x = np.linspace(knots_x[0], knots_x[-1], N)
    y = smooth_through(knots_x, knots_y, x)
    for kx, ky in zip(knots_x, knots_y):  # knots are hit exactly
        assert abs(smooth_through(knots_x, knots_y, np.array([kx]))[0] - ky) < 1e-9
    ax.plot(x, y, color=BLACK, lw=2)
    ax.text(*label_at, "$y=g(x)$", fontsize=13, ha="left", va="center",
            bbox=dict(fc="white", ec="none", pad=1))
    save(fig, name)


def q34_1a():
    # Asked: g(-6), g(-1), g(1). Chosen g(-1)=-3 < g(1)=2 < g(-6)=4.
    g_figure("practice-1a-Q34",
             knots_x=[-7.5, -6, -3.5, -1, 1, 2.5, 5, 7.5],
             knots_y=[2.5, 4, 0.5, -3, 2, 3, -1, -2],
             xlim=(-8, 8), ylim=(-4.5, 5.5),
             xticks=[-6, -4, -2, -1, 1, 2, 4, 6], yticks=[-4, -2, 2, 4],
             label_at=(4.6, 3.6), origin_label=False)


def q34_1b():
    # Asked: g(-3.5), g(2), g(3.5). Chosen g(2)=-2 < g(3.5)=1 < g(-3.5)=3.
    g_figure("practice-1b-Q34",
             knots_x=[-5, -3.5, -1.5, 0.5, 2, 3.5, 5],
             knots_y=[1.5, 3, 2.2, 0.5, -2, 1, 3],
             xlim=(-5.5, 5.5), ylim=(-3.5, 4.5),
             xticks=[-3.5, -2, 2, 3.5], yticks=[-3, -2, -1, 1, 2, 3, 4],
             label_at=(1.0, 3.4))


# ---------------------------------------------------------------- Q31 f'(x)
def fprime_figure(name, k, r1, r2, a, b, ylim, yticks):
    fig, ax = plt.subplots(figsize=(5.6, 4.4))
    graph_axes(ax, (-0.8, b + 1), ylim, list(range(1, b + 1)), yticks,
               grid=True, ylab="$y$")
    x = np.linspace(a, b, N)
    y = k * (x - r1) * (x - r2)
    ax.plot(x, y, color=BLACK, lw=2)
    for xe in (a, b):
        ax.plot([xe], [k * (xe - r1) * (xe - r2)], "o", ms=6, mfc=BLACK,
                mec=BLACK)
    ax.text(b + 0.1, k * (b - r1) * (b - r2), "$y=f\\,'(x)$", ha="left",
            va="center", fontsize=13)
    save(fig, name)


def q31_2a():
    # f'(x) = 0.5(x-1)(x-5) on [0;6]: f'>0 on (0;1)∪(5;6), f'<0 on (1;5).
    fprime_figure("practice-2a-Q31", k=0.5, r1=1, r2=5, a=0, b=6,
                  ylim=(-2.8, 3.4), yticks=[-2, -1, 1, 2, 3])


def q31_2b():
    # f'(x) = 1.5(x-1)(x-3) on [0;4]: f'<0 on (1;3), f'>0 on (0;1)∪(3;4).
    fprime_figure("practice-2b-Q31", k=1.5, r1=1, r2=3, a=0, b=4,
                  ylim=(-2.2, 5.2), yticks=[-2, -1, 1, 2, 3, 4, 5])


# ---------------------------------------------------------------- Q8 number line
def interval_figure(name, lo, hi, xlim, ticks, labels):
    fig, ax = plt.subplots(figsize=(6.4, 1.1))
    ax.set_xlim(*xlim)
    ax.set_ylim(-1, 0.4)
    ax.set_axis_off()
    ax.annotate("", xy=(xlim[1], 0), xytext=(xlim[0], 0),
                arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=1.2))
    ax.text(xlim[1], -0.25, "$x$", ha="right", va="top")
    for t in ticks:
        ax.plot([t, t], [-0.12, 0.12], color=BLACK, lw=1)
        ax.text(t, -0.3, labels.get(t, fmt(t)), ha="center", va="top",
                fontsize=13)
    ax.plot([lo, hi], [0, 0], color=BLACK, lw=4.5, solid_capstyle="butt")
    for e in (lo, hi):
        ax.plot([e], [0], "o", ms=10, mfc=BLACK, mec=BLACK, zorder=5)
    save(fig, name)


def q8_4a():
    # Closed [1/2; 2/3] — both endpoints filled (rules out A's open 2/3).
    interval_figure("practice-4a-Q8", 1/2, 2/3, (-0.1, 1.15),
                    [0, 1/2, 2/3, 1],
                    {1/2: r"$\dfrac{1}{2}$", 2/3: r"$\dfrac{2}{3}$"})


def q8_4b():
    # Closed [-1/2; 4] — both endpoints filled (rules out D's open 4).
    interval_figure("practice-4b-Q8", -1/2, 4, (-1.6, 5.6),
                    [-1, -1/2, 0, 1, 2, 3, 4, 5],
                    {-1/2: r"$-\dfrac{1}{2}$"})


# ---------------------------------------------------------------- Q24 parabola
def parabola_roots_figure(name, k, r1, r2, xlim, ylim, xticks, yticks):
    fig, ax = plt.subplots(figsize=(5.6, 4.6))
    # slide the root labels off the curve: left root left, right root right
    graph_axes(ax, xlim, ylim, xticks, yticks, grid=True,
               xnudge={r1: -0.35, r2: 0.35})
    x = np.linspace(xlim[0] + 0.3, xlim[1] - 0.3, N)
    y = k * (x - r1) * (x - r2)
    y = np.where(y <= ylim[1] - 0.3, y, np.nan)
    ax.plot(x, y, color=BLACK, lw=2)
    xr = r2 + 1.2
    ax.text(xr + 0.25, k * (xr - r1) * (xr - r2), "$y=f(x)$", ha="left",
            va="center", fontsize=13)
    save(fig, name)


def q24_4a():
    # f(x) = 0.5(x+2)(x-3): zeros -2, 3; negative between.
    parabola_roots_figure("practice-4a-Q24", 0.5, -2, 3, (-5, 6.5), (-4, 5),
                          [-4, -2, -1, 1, 2, 3, 5],
                          [-3, -2, -1, 1, 2, 3, 4])


def q24_4b():
    # f(x) = 0.5(x+1)(x-3): zeros -1, 3; positive outside [-1; 3].
    parabola_roots_figure("practice-4b-Q24", 0.5, -1, 3, (-4, 6.5), (-3, 5),
                          [-3, -1, 1, 2, 3, 5],
                          [-2, -1, 1, 2, 3, 4])


# ---------------------------------------------------------------- Q31 Venn
CA, CB, R = (-0.45, 0.0), (0.45, 0.0), 0.75
BOX = (-1.6, -1.05, 3.2, 2.1)


def region_mask(region, X, Y):
    inA = (X - CA[0])**2 + (Y - CA[1])**2 <= R**2
    inB = (X - CB[0])**2 + (Y - CB[1])**2 <= R**2
    return {
        "A-B": inA & ~inB,
        "B-A": inB & ~inA,
        "AB": inA & inB,
        "AuB": inA | inB,
        "out": ~(inA | inB),
    }[region]


def venn(ax, region, caption=None):
    ax.set_xlim(BOX[0] - 0.05, BOX[0] + BOX[2] + 0.05)
    ax.set_ylim(BOX[1] - 0.05, BOX[1] + BOX[3] + 0.05)
    ax.set_aspect("equal")
    ax.set_axis_off()
    xs = np.linspace(BOX[0], BOX[0] + BOX[2], 500)
    ys = np.linspace(BOX[1], BOX[1] + BOX[3], 400)
    X, Y = np.meshgrid(xs, ys)
    M = region_mask(region, X, Y).astype(float)
    ax.contourf(X, Y, M, levels=[0.5, 1.5], colors=[FILL])
    ax.add_patch(Rectangle(BOX[:2], BOX[2], BOX[3], fill=False, ec=BLACK,
                           lw=1.4))
    for c in (CA, CB):
        ax.add_patch(Circle(c, R, fill=False, ec=BLACK, lw=1.6))
    ax.text(CA[0] - R * 0.75, R * 0.85, "$A$", ha="center", fontsize=14)
    ax.text(CB[0] + R * 0.75, R * 0.85, "$B$", ha="center", fontsize=14)
    ax.text(BOX[0] + 0.07, BOX[1] + 0.07, "$U$", ha="left",
            va="bottom", fontsize=13)
    if caption:
        ax.text(0, BOX[1] - 0.12, caption, ha="center", va="top",
                fontsize=14, fontweight="bold")


def q31_4a():
    # Stored answer A: diagram (A) shades A ∩ B̄; others are distractors.
    panels = [("A-B", "(A)"), ("AB", "(B)"), ("B-A", "(C)"),
              ("AuB", "(D)"), ("out", "(E)")]
    fig, axes = plt.subplots(2, 3, figsize=(8.4, 4.6))
    axes = axes.ravel()
    for ax, (reg, cap) in zip(axes, panels):
        venn(ax, reg, cap)
    axes[5].set_axis_off()
    fig.subplots_adjust(wspace=0.08, hspace=0.25)
    save(fig, "practice-4a-Q31")


def q31_4b():
    # Stored answer C: Ā ∩ B shaded.
    fig, ax = plt.subplots(figsize=(4.0, 2.9))
    venn(ax, "B-A")
    save(fig, "practice-4b-Q31")


# ---------------------------------------------------------------- Q27 end behaviour
def poly_figure(name, roots, k, xlim, ylim):
    fig, ax = plt.subplots(figsize=(5.0, 4.4))
    graph_axes(ax, xlim, ylim)
    x = np.linspace(xlim[0] + 0.2, xlim[1] - 0.2, N)
    y = k * np.prod([x - r for r in roots], axis=0)
    y = np.where((y >= ylim[0] + 0.2) & (y <= ylim[1] - 0.2), y, np.nan)
    ax.plot(x, y, color=BLACK, lw=2)
    save(fig, name)


def q27_5a():
    # Degree 3, positive leading coefficient: falls left, rises right.
    poly_figure("practice-5a-Q27", roots=[-2.5, 0.5, 2.5], k=0.4,
                xlim=(-4, 4), ylim=(-5, 5))


def q27_5b():
    # Degree 4, positive leading coefficient: rises at both ends, W shape.
    poly_figure("practice-5b-Q27", roots=[-2.5, -1, 1, 2.5], k=0.35,
                xlim=(-4, 4), ylim=(-3, 6))


# ---------------------------------------------------------------- Q30 f(f(x))
def vertex_parabola_figure(name, h, k, xlim, ylim, xticks, yticks):
    fig, ax = plt.subplots(figsize=(5.4, 5.6))
    graph_axes(ax, xlim, ylim, xticks, yticks, grid=True)
    x = np.linspace(xlim[0] + 0.2, xlim[1] - 0.2, N)
    y = (x - h)**2 + k
    y = np.where(y <= ylim[1] - 0.2, y, np.nan)
    ax.plot(x, y, color=BLACK, lw=2)
    ax.plot([h], [k], "o", ms=5, mfc=BLACK, mec=BLACK)
    ax.text(h + 2.9, (2.9)**2 + k - 0.6, "$y=f(x)$", ha="left", va="center",
            fontsize=13)
    save(fig, name)


def q30_5a():
    # f(x)=(x-1)^2-4. f(y)=5 -> y=-2, 4; f(x)=-2 and f(x)=4 each 2 roots -> 4.
    vertex_parabola_figure("practice-5a-Q30", h=1, k=-4, xlim=(-4, 6.5),
                           ylim=(-5, 7),
                           xticks=[-3, -2, -1, 1, 2, 3, 4, 5],
                           yticks=[-4, -3, -2, -1, 1, 2, 3, 4, 5, 6])


def q30_5b():
    # f(x)=(x-1)^2-3. f(y)=6 -> y=-2, 4; f(x)=-2 and f(x)=4 each 2 roots -> 4.
    vertex_parabola_figure("practice-5b-Q30", h=1, k=-3, xlim=(-4, 6.5),
                           ylim=(-4, 8),
                           xticks=[-3, -2, -1, 1, 2, 3, 4, 5],
                           yticks=[-3, -2, -1, 1, 2, 3, 4, 5, 6, 7])


# ---------------------------------------------------------------- Q9 points
def points_figure(name, points, xlim=(-0.5, 10.8)):
    fig, ax = plt.subplots(figsize=(7.6, 1.5))
    ax.set_xlim(*xlim)
    ax.set_ylim(-1, 1)
    ax.set_axis_off()
    ax.annotate("", xy=(xlim[1], 0), xytext=(xlim[0], 0),
                arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=1.2))
    for t in range(0, int(xlim[1]) + 1):
        ax.plot([t, t], [-0.13, 0.13], color=BLACK, lw=1)
        ax.text(t, -0.3, str(t), ha="center", va="top", fontsize=13)
    for lab, v in points.items():
        ax.plot([v], [0], "o", ms=7, mfc=BLACK, mec=BLACK, zorder=5)
        ax.text(v, 0.3, f"${lab}$", ha="center", va="bottom", fontsize=14)
    save(fig, name)


def q9_7a():
    # sqrt(43) ≈ 6.56: only B lies in (6; 7).
    points_figure("practice-7a-Q9",
                  {"A": 4.3, "B": 6.56, "C": 7.4, "D": 8.6, "E": 9.5})


def q9_7b():
    # sqrt(37) ≈ 6.08: only B lies in (6; 7).
    points_figure("practice-7b-Q9",
                  {"A": 3.7, "B": 6.08, "C": 7.3, "D": 8.5, "E": 9.4})


if __name__ == "__main__":
    for fn in (q33_1a, q33_1b, q34_1a, q34_1b, q31_2a, q31_2b, q8_4a, q8_4b,
               q24_4a, q24_4b, q31_4a, q31_4b, q27_5a, q27_5b, q30_5a,
               q30_5b, q9_7a, q9_7b):
        fn()
