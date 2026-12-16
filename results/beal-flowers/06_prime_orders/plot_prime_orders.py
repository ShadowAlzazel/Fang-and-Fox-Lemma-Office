#!/usr/bin/env python3
"""Exact valuation annotations and a piecewise-linear local spectral window.

Run in place to render prime_orders.png. The arithmetic and all breakpoints
use Python integers/Fraction. Floating point is used only for drawing.
The second panel plots the supplied isolated two-layer local formula; see the
Stage 06 report for its source and hypotheses. Requires Matplotlib.
"""

from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent
BG, PANEL, FG, MUTED = "#0c1321", "#142237", "#edf3fb", "#afc0d4"
MINT, BLUE, GOLD, PINK, PURPLE = (
    "#90e1c8", "#94bff6", "#f0ce85", "#f3a2b9", "#baa9ee"
)


def factor_counts(n):
    """Complete trial factorization of the small positive integers in the plot."""
    if type(n) is not int or n < 1:
        raise ValueError("a positive integer is required")
    result = {}
    divisor = 2
    while divisor <= isqrt(n):
        while n % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            n //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def exact_tripod():
    """Return every nonzero prime valuation pair of the displayed parameter."""
    a, b, c = 271**3, 9 * 438**3, 919**3
    assert a + b == c
    assert gcd(a, b) == gcd(a, c) == gcd(b, c) == 1
    fa, fb, fc = map(factor_counts, (a, b, c))
    assert fa == {271: 3}
    assert fb == {2: 3, 3: 5, 73: 3}
    assert fc == {919: 3}
    points = {
        p: (fa.get(p, 0) - fc.get(p, 0), fb.get(p, 0) - fc.get(p, 0))
        for p in sorted(set(fa) | set(fb) | set(fc))
    }
    assert points == {2: (0, 3), 3: (0, 5), 73: (0, 3), 271: (3, 0), 919: (-3, -3)}
    return Fraction(a, c), points


def local_window(lam, m, p):
    """I_2(lambda)=min(lambda,d,2c-lambda), c=m, v_p(p)=1.

    The plotted unramified examples use d=m-1 if p does not divide m,
    and d=m otherwise. This function computes that isolated local formula.
    """
    if type(m) is not int or m < 1 or type(p) is not int or p < 2:
        raise ValueError("integer m>=1 and prime p>=2 are required")
    if factor_counts(p) != {p: 1}:
        raise ValueError("p must be prime")
    lam = Fraction(lam)
    if not 0 <= lam <= 2 * m:
        raise ValueError("lambda must lie in [0,2m]")
    d = m if m % p == 0 else m - 1
    return min(lam, Fraction(d), 2 * m - lam)


def window_vertices(m, p):
    """Exact vertices suffice because the local formula is piecewise linear."""
    d = m if m % p == 0 else m - 1
    abscissae = sorted({Fraction(0), Fraction(d), Fraction(2 * m - d), Fraction(2 * m)})
    return [(lam, local_window(lam, m, p)) for lam in abscissae]


def verify_controls():
    t, points = exact_tripod()
    assert t == Fraction(19902511, 776151559)
    assert window_vertices(3, 5) == [(0, 0), (2, 2), (4, 2), (6, 0)]
    assert window_vertices(4, 5) == [(0, 0), (3, 3), (5, 3), (8, 0)]
    assert window_vertices(3, 3) == [(0, 0), (3, 3), (6, 0)]
    assert local_window(3, 3, 3) - local_window(3, 3, 5) == 1
    assert local_window(Fraction(1, 2), 3, 5) == Fraction(1, 2)
    # The displayed p=3 valuation is 5, so a cube gate fails at that prime.
    assert points[3][1] % 3 == 2
    assert all(r % 3 == s % 3 == 0 for p, (r, s) in points.items() if p != 3)


def style():
    plt.rcParams.update({
        "figure.facecolor": BG, "axes.facecolor": PANEL,
        "savefig.facecolor": BG, "text.color": FG,
        "axes.labelcolor": MUTED, "xtick.color": MUTED,
        "ytick.color": MUTED, "axes.edgecolor": "#354963",
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.titleweight": "bold",
    })


def draw_tripod(ax):
    _, points = exact_tripod()
    for xx, yy, color in [([0, 5], [0, 0], MINT), ([0, 0], [0, 6], GOLD),
                           ([-4, 0], [-4, 0], BLUE)]:
        ax.plot(xx, yy, color=color, alpha=.6, lw=1.7, zorder=1)
    # Open circles show the valuation spacings required by weights (3,3,3).
    for xx, yy in [(3, 0), (0, 3), (0, 6), (-3, -3)]:
        ax.scatter([xx], [yy], s=175, facecolors="none", edgecolors=FG,
                   alpha=.45, lw=1.1, zorder=2)
    ax.scatter([0], [0], s=25, c=FG, zorder=3)
    ax.scatter(*zip(points[271]), s=80, c=MINT, zorder=4)
    ax.scatter(*zip(points[2]), s=80, c=GOLD, zorder=4)
    ax.scatter(*zip(points[919]), s=80, c=BLUE, zorder=4)
    ax.scatter(*zip(points[3]), s=110, c=PINK, marker="X", zorder=5)
    ax.annotate("p = 271\n(3, 0)", xy=(3, 0), xytext=(2.6, 1.1),
                color=MINT, fontsize=9, arrowprops={"arrowstyle": "-", "color": MINT, "lw": .8})
    ax.annotate("p = 2, 73\n(0, 3)", xy=(0, 3), xytext=(-3.7, 3.1),
                color=GOLD, fontsize=9, arrowprops={"arrowstyle": "-", "color": GOLD, "lw": .8})
    ax.annotate("p = 919\n(−3, −3)", xy=(-3, -3), xytext=(-.8, -3.3),
                color=BLUE, fontsize=9, arrowprops={"arrowstyle": "-", "color": BLUE, "lw": .8})
    ax.annotate("p = 3\n(0, 5): 5 mod 3 = 2", xy=(0, 5), xytext=(.7, 5.0),
                color=PINK, fontsize=9, arrowprops={"arrowstyle": "-", "color": PINK, "lw": .8})
    ax.set_xlim(-4.3, 5.1)
    ax.set_ylim(-4.2, 6.5)
    ax.set_aspect("equal")
    ax.set_xticks([-3, 0, 3])
    ax.set_yticks([-3, 0, 3, 5, 6])
    ax.grid(alpha=.08)
    ax.set_xlabel("vₚ(t)")
    ax.set_ylabel("vₚ(1 − t)")
    ax.set_title("Exact prime-valuation tripod", loc="left", pad=14, fontsize=12)


def draw_local_window(ax):
    configurations = [
        (3, 5, PURPLE, "-", "p ≥ 5, m = 3, d = 2"),
        (4, 5, MINT, "-", "p ≥ 5, m = 4, d = 3"),
        (3, 3, PINK, (0, (5, 3)), "p = 3, m = 3, d = 3"),
    ]
    for m, p, color, linestyle, label in configurations:
        vertices = window_vertices(m, p)
        ax.plot([float(x) for x, _ in vertices], [float(y) for _, y in vertices],
                color=color, lw=2.6, linestyle=linestyle, label=label)
        ax.scatter([float(x) for x, _ in vertices], [float(y) for _, y in vertices],
                   color=color, s=29, zorder=4)
    ax.set_xlim(-.25, 8.25)
    ax.set_ylim(-.15, 4.15)
    ax.set_xticks(range(9))
    ax.set_yticks([0, 1, 2, 3, 4])
    ax.grid(alpha=.12)
    ax.set_xlabel("λ · valuation coordinate, normalized vₚ(p) = 1")
    ax.set_ylabel("I₂(λ) · valuation units")
    ax.set_title("Unramified two-layer local window", loc="left", pad=14, fontsize=12)
    ax.text(.035, .94, "I₂(λ) = min(λ, d, 2c − λ),  0 ≤ λ ≤ 2c\nc = m;  d = m − 1 if p ∤ m, otherwise d = m",
            transform=ax.transAxes, color=MUTED, va="top", fontsize=9, linespacing=1.6)
    ax.legend(loc="upper right", bbox_to_anchor=(1, -.18), frameon=False,
              labelcolor=MUTED, fontsize=9, borderaxespad=0)


def main():
    verify_controls()
    style()
    fig, axes = plt.subplots(1, 2, figsize=(13, 7.5), dpi=180,
                             gridspec_kw={"width_ratios": [1, 1.15]})
    fig.subplots_adjust(left=.075, right=.965, top=.76, bottom=.23, wspace=.29)
    fig.suptitle("PRIME ORDERS · EXACT VALUATIONS AND A LOCAL WINDOW",
                 x=.075, y=.96, ha="left", fontsize=17, fontweight="bold")
    fig.text(.075, .90, "271³ + 9 · 438³ = 919³  ·  t = 271³ / 919³  ·  gcd(271, 438, 919) = 1",
             color=FG, fontsize=11)
    fig.text(.075, .853, "1 − t = 2³ · 3⁵ · 73³ / 919³. The extra coefficient 9 leaves an exact obstruction at p = 3.",
             color=MUTED, fontsize=10)
    draw_tripod(axes[0])
    draw_local_window(axes[1])
    fig.text(.075, .14, "Open circles: cubic valuation spacings.\nFilled marks: all nonzero valuations of the displayed t.",
             fontsize=9, color=MUTED, linespacing=1.5)
    fig.text(.075, .052, "The coefficient-9 term is 3-full and fails the perfect-power gate.\n"
             "The second panel gives the isolated local measurement in the two-layer height calculation.",
             fontsize=9, color=MUTED, linespacing=1.5)
    output = ROOT / "prime_orders.png"
    fig.savefig(output, metadata={"Description": "Exact prime valuations and an isolated unramified two-layer local window."})
    plt.close(fig)
    print(f"Exact arithmetic and window controls pass; rendered {output.name}")


if __name__ == "__main__":
    main()
