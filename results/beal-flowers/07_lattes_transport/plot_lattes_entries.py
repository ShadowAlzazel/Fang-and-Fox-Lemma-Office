#!/usr/bin/env python3
"""Draw exact Lattès critical data beside the checked prime-entry census.

Run from any directory with matplotlib installed. Reads the sibling
lattes_results.json, checks its summaries against every entry, verifies the
displayed rational-map data with Fraction arithmetic, then writes
lattes_entries.png. This plot does not rerun the full prime census.
"""

from collections import Counter
from fractions import Fraction
import json
from math import comb
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from matplotlib.path import Path as MplPath


HERE = Path(__file__).resolve().parent
BG, PANEL, FG, MUTED = "#0c1321", "#142237", "#edf3fb", "#afc0d4"
MINT, BLUE, GOLD, PINK, PURPLE = (
    "#90e1c8", "#94bff6", "#f0ce85", "#f3a2b9", "#baa9ee"
)
COLORS = {"m": MINT, "n": BLUE, "h": GOLD}


def poly_value(coefficients, point):
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = value * point + coefficient
    return value


def poly_derivative(coefficients):
    return [i * coefficient for i, coefficient in enumerate(coefficients)][1:]


def vanishing_order(coefficients, point):
    """Find the first nonzero exact Taylor coefficient at a rational point."""
    for order in range(len(coefficients)):
        value = sum(Fraction(coefficient) * comb(i, order) * point ** (i - order)
                    for i, coefficient in enumerate(coefficients) if i >= order)
        if value:
            return order
    raise ValueError("zero polynomial has no finite vanishing order")


def verify_map_data():
    # Ascending coefficients: (t-1)(t+1)^3 and (2t-1)^3.
    numerator = [-1, -2, 0, 2, 1]
    denominator = [-1, 6, -12, 8]
    minus_one = [a - b for a, b in zip(numerator, denominator + [0])]
    assert vanishing_order(numerator, Fraction(-1)) == 3
    assert poly_value(denominator, Fraction(-1)) != 0
    assert vanishing_order(minus_one, Fraction(2)) == 3
    assert poly_value(denominator, Fraction(2)) != 0
    assert vanishing_order(denominator, Fraction(1, 2)) == 3
    assert poly_value(numerator, Fraction(1, 2)) != 0
    for point, expected in [(Fraction(0), Fraction(1)), (Fraction(1), Fraction(0))]:
        p, q = poly_value(numerator, point), poly_value(denominator, point)
        assert p / q == expected
        derivative = (poly_value(poly_derivative(numerator), point) * q
                      - p * poly_value(poly_derivative(denominator), point)) / q**2
        assert derivative == 8
    # In w=1/t, 1/f(1/w) = w(2-w)^3/((1-w)(1+w)^3).
    infinity_multiplier = Fraction(denominator[-1], numerator[-1])
    assert infinity_multiplier == 8
    assert 8 * 8 == 64


def load_checked_census():
    data = json.loads((HERE / "lattes_results.json").read_text())
    entries = data["entries"]
    assert len({entry["prime"] for entry in entries}) == len(entries)
    assert all(5 <= entry["prime"] <= data["prime_limit_inclusive"] for entry in entries)
    assert all(entry["coordinate"] in COLORS for entry in entries)
    assert all(type(entry["first_step"]) is int and entry["first_step"] >= 0 for entry in entries)
    by_step = Counter(entry["first_step"] for entry in entries)
    by_coordinate = Counter(entry["coordinate"] for entry in entries)
    assert dict(sorted(by_step.items())) == {
        int(step): count for step, count in sorted(data["first_entry_counts_by_step"].items(), key=lambda item: int(item[0]))
    }
    assert dict(by_coordinate) == data["first_entry_counts_by_coordinate"]
    assert len(entries) == data["primes_with_entry"] == 69
    assert sum(entry["exact_order_three"] for entry in entries) == data["entry_order_three"] == 69
    assert sum(not entry["exact_order_three"] for entry in entries) == data["entry_order_at_least_six"] == 0
    assert sum(entry["first_step"] > 4 for entry in entries) == 27
    assert data["primes_excluded_at_every_step"] + len(entries) == data["good_primes_checked"] == 78496
    assert data["prime_limit_inclusive"] == 1_000_000
    assert data["seed_m_n_h"] == [919, 271, 438]
    latest = max(entries, key=lambda entry: entry["first_step"])
    assert latest == {"coordinate": "h", "exact_order_three": True,
                       "first_step": 17, "prime": 786431}
    return data, by_step, by_coordinate


def style():
    plt.rcParams.update({
        "figure.facecolor": BG, "axes.facecolor": PANEL,
        "savefig.facecolor": BG, "text.color": FG,
        "axes.labelcolor": MUTED, "xtick.color": MUTED,
        "ytick.color": MUTED, "axes.edgecolor": "#354963",
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.titleweight": "bold", "mathtext.fontset": "dejavusans",
    })


def arrow(ax, start, end, color=MUTED, rad=0, linewidth=1.9):
    patch = FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=15,
                            linewidth=linewidth, color=color,
                            connectionstyle=f"arc3,rad={rad}",
                            shrinkA=0, shrinkB=0)
    ax.add_patch(patch)


def draw_map(ax):
    ax.set_facecolor(PANEL)
    ax.set_xlim(0, 1.4)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("Exact critical and periodic structure", loc="left", pad=15, fontsize=12)
    columns = [.21, .65, 1.08]
    for x, critical, target in zip(columns, ["−1", "2", "½"], ["0", "1", "∞"]):
        ax.scatter([x], [.79], s=760, facecolors=PANEL, edgecolors=PURPLE, linewidths=1.5, zorder=4)
        ax.text(x, .79, critical, ha="center", va="center", color=FG, fontsize=13, zorder=5)
        ax.scatter([x], [.37], s=850, facecolors=PANEL, edgecolors=FG, linewidths=1.5, zorder=4)
        ax.text(x, .37, target, ha="center", va="center", color=FG, fontsize=14, zorder=5)
        arrow(ax, (x, .72), (x, .44), PURPLE)
        ax.text(x + .065, .59, "e = 3", color=PURPLE, fontsize=10, va="center")
    # Distinct curved arrows display the one-step derivatives along 0 <-> 1.
    arrow(ax, (.285, .395), (.575, .395), BLUE, rad=-.55)
    arrow(ax, (.575, .345), (.285, .345), BLUE, rad=-.55)
    ax.text(.43, .49, "8", ha="center", color=BLUE, fontsize=11)
    ax.text(.43, .24, "8", ha="center", color=BLUE, fontsize=11)
    # A single cubic Bezier gives a compact genuine self-loop at infinity.
    path = MplPath([(1.15, .40), (1.42, .65), (1.42, .08), (1.15, .34)],
                   [MplPath.MOVETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4])
    ax.add_patch(FancyArrowPatch(path=path, arrowstyle="-|>", mutation_scale=15,
                                 linewidth=1.9, color=GOLD))
    ax.text(1.32, .36, "8", color=GOLD, ha="center", fontsize=11)
    ax.text(.06, .94, "Critical points", color=PURPLE, fontsize=9)
    ax.text(.06, .075, "0 ↔ 1: cycle multiplier 64.\n∞: multiplier 8 in the reciprocal chart.",
            color=MUTED, fontsize=9, va="bottom", linespacing=1.6)


def draw_census(ax, data, by_step):
    entries = data["entries"]
    last = max(by_step)
    steps = list(range(last + 1))
    ax.axvspan(4.5, last + .55, color=PURPLE, alpha=.085, zorder=0)
    ax.axvline(4.5, color=PURPLE, alpha=.7, linestyle=(0, (4, 4)), linewidth=1)
    bottoms = [0] * len(steps)
    for coordinate, label in [("m", "m³"), ("n", "n³"), ("h", "9h³")]:
        counts = Counter(entry["first_step"] for entry in entries if entry["coordinate"] == coordinate)
        values = [counts[step] for step in steps]
        ax.bar(steps, values, bottom=bottoms, width=.69, color=COLORS[coordinate],
               label=f"First enters {label}", zorder=3)
        bottoms = [bottom + value for bottom, value in zip(bottoms, values)]
    assert bottoms == [by_step[step] for step in steps]
    for step, count in zip(steps, bottoms):
        if count:
            ax.text(step, count + .22, str(count), ha="center", va="bottom", color=MUTED, fontsize=8.5)
    ax.set_xlim(-.6, last + .65)
    ax.set_ylim(0, 15)
    ax.set_xticks(steps)
    ax.set_yticks([0, 3, 6, 9, 12, 15])
    ax.set_xlabel("First entry step j under doubling")
    ax.set_ylabel("Number of primes")
    ax.grid(axis="y", alpha=.12, zorder=0)
    ax.set_title("First entries among 5 ≤ p ≤ 10⁶", loc="left", pad=15, fontsize=12)
    ax.text(.985, .95, "27 primes first enter at j > 4", color=PURPLE,
            transform=ax.transAxes, va="top", ha="right", fontsize=10)
    ax.annotate("p = 786431\nlatest first entry: j = 17", xy=(17, 1.05), xytext=(12.4, 4.8),
                color=MUTED, fontsize=9, arrowprops={"arrowstyle": "-", "color": MUTED, "lw": .8},
                linespacing=1.5)
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.19), ncol=3, frameon=False,
              labelcolor=MUTED, fontsize=9, borderaxespad=0, columnspacing=1.6)


def main():
    verify_map_data()
    data, by_step, by_coordinate = load_checked_census()
    style()
    fig, axes = plt.subplots(1, 2, figsize=(13.7, 7.8), dpi=180,
                             gridspec_kw={"width_ratios": [1, 1.52]})
    fig.subplots_adjust(left=.065, right=.965, top=.735, bottom=.24, wspace=.25)
    fig.suptitle("LATTÈS TRANSPORT · FIRST PRIME ENTRY", x=.065, y=.96,
                 ha="left", fontsize=18, fontweight="bold")
    fig.text(.065, .87, r"$f(t)=\frac{(t-1)(t+1)^3}{(2t-1)^3}$", fontsize=15)
    fig.text(.43, .87, "Seed (m, n, h) = (919, 271, 438)  ·  t = m³ / (9h³)", color=MUTED, fontsize=10)
    fig.text(.065, .81, "Critical contact has degree three. The marked orbit then preserves the prime valuation at p ≥ 5.",
             color=MUTED, fontsize=10)
    draw_map(axes[0])
    draw_census(axes[1], data, by_step)
    fig.text(.065, .138, "69 of 78,496 primes enter to exact order three",
             color=FG, fontsize=10)
    fig.text(.065, .091, "First-entry coordinates: m³ = 9 primes, n³ = 9 primes, 9h³ = 51 primes. Shading marks j > 4, beyond the five exact Stage 06 controls.",
             color=MUTED, fontsize=9)
    fig.text(.065, .043, "The census covers this fixed elliptic-curve orbit and primes p ≤ 10⁶.",
             color=MUTED, fontsize=8.7)
    output = HERE / "lattes_entries.png"
    fig.savefig(output, metadata={"Description": "Exact Lattes critical diagram and checked bounded first-prime-entry census."})
    plt.close(fig)
    print(json.dumps({"rendered": output.name, "entries": len(data["entries"]),
                      "first_entry_coordinates": dict(by_coordinate),
                      "entries_after_step_four": sum(step > 4 for step in (entry["first_step"] for entry in data["entries"]))}))


if __name__ == "__main__":
    main()
