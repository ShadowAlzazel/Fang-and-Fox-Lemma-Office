"""Draw the two exact boundary counterexample layers from the replay data."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

from packing import bit_indices, compatible_masks, subsets


def draw(ax, layer, partner, allowed_count, title):
    side = 7
    compatible = compatible_masks(side)
    full = (1 << (side*side))-1
    mask = full
    for x, y in layer:
        mask &= compatible[side*x+y]
    assert mask.bit_count() == allowed_count
    assert (next(subsets(mask, 5, compatible), None) is not None) == bool(partner)

    for index in bit_indices(mask):
        x, y = divmod(index, side)
        ax.add_patch(Rectangle((x-.46, y-.46), .92, .92,
                               facecolor="#1c625c", edgecolor="none"))
    ax.scatter(*zip(*layer), color="#95bfff", s=75, marker="s", zorder=3)
    if partner:
        assert all(mask & (1 << (side*x+y)) for x, y in partner)
        ax.scatter(*zip(*partner), color="#f5bc63", s=90, marker="D", zorder=4)

    ax.set(
        xlim=(-.5, side-.5), ylim=(-.5, side-.5), xticks=range(side),
        yticks=range(side), xlabel="First torus coordinate", title=title,
    )
    ax.set_aspect("equal")
    for k in range(side+1):
        ax.axhline(k-.5, color="#33425a", linewidth=.8, zorder=0)
        ax.axvline(k-.5, color="#33425a", linewidth=.8, zorder=0)
    ax.tick_params(length=0)


def main():
    root = Path(__file__).resolve().parent
    data = json.loads((root/"packing_results.json").read_text())
    example = data["five_tile_boundary_profiles"]["same_size_opposite_outcome"]
    plt.rcParams.update({
        "figure.facecolor": "#0d1525", "axes.facecolor": "#142238",
        "axes.edgecolor": "#33425a", "axes.labelcolor": "#b1c0d4",
        "text.color": "#edf4fc", "xtick.color": "#b1c0d4", "ytick.color": "#b1c0d4",
    })
    fig, axes = plt.subplots(1, 2, figsize=(10, 5.5))
    fig.subplots_adjust(left=.09, right=.95, top=.78, bottom=.24, wspace=.26)
    fig.suptitle("Two boundaries with 18 allowed anchors", fontsize=21, y=.96)
    axes[0].set_ylabel("Second torus coordinate")
    draw(axes[0], example["failed"], [], example["allowed_cell_count"], "A · No five-tile neighbor")
    draw(axes[1], example["passed"], example["partner"], example["allowed_cell_count"],
         "B · A five-tile neighbor exists")
    handles = [Line2D([], [], marker=marker, linestyle="none", color=color,
                      markersize=9, label=label)
               for marker, color, label in [
                   ("s", "#95bfff", "Given layer anchors"),
                   ("s", "#1c625c", "Allowed neighbor anchors"),
                   ("D", "#f5bc63", "Chosen neighbor anchors"),
               ]]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, .07),
               frameon=False, ncol=3, fontsize=9)
    fig.text(.5, .045, "Coordinates wrap modulo 7. Shading marks anchor positions.",
             color="#b1c0d4", ha="center", fontsize=9)
    fig.savefig(root/"boundary_profiles.png", dpi=180)


if __name__ == "__main__":
    main()
