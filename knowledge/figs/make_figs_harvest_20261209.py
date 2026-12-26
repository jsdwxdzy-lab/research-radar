"""Generate theory-map figures for harvest 2026-12-09. New filenames only."""
import os

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl-20261209")

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "path"
matplotlib.rcParams["svg.hashsalt"] = "theory-map"

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle


def make_cluster_expansion_lattice(out_path):
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.0))

    ax = axes[0]
    ax.set_aspect("equal")
    ax.set_xlim(-0.6, 5.6)
    ax.set_ylim(-0.6, 5.6)
    ax.axis("off")
    ax.set_title("格点与近邻壳层（示意）", fontfamily="Arial Unicode MS", fontsize=11)

    coords = [(i, j) for i in range(4) for j in range(4)]
    species = {}
    for i, j in coords:
        if (i + j) % 2 == 0:
            species[(i, j)] = ("A", "#2c7bb6")
        else:
            species[(i, j)] = ("B", "#d7191c")

    for (i, j), (lab, col) in species.items():
        c = Circle(
            (i * 1.4 + 0.5, j * 1.4 + 0.5),
            0.28,
            facecolor=col,
            edgecolor="k",
            lw=0.8,
            zorder=3,
        )
        ax.add_patch(c)
        ax.text(
            i * 1.4 + 0.5,
            j * 1.4 + 0.5,
            lab,
            ha="center",
            va="center",
            color="white",
            fontsize=9,
            fontweight="bold",
            zorder=4,
        )

    x0, y0 = 1 * 1.4 + 0.5, 1 * 1.4 + 0.5
    for di, dj in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        x1, y1 = (1 + di) * 1.4 + 0.5, (1 + dj) * 1.4 + 0.5
        ax.plot([x0, x1], [y0, y1], color="#fdae61", lw=2.2, zorder=2)
    for di, dj in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
        x1, y1 = (1 + di) * 1.4 + 0.5, (1 + dj) * 1.4 + 0.5
        ax.plot([x0, x1], [y0, y1], color="#abd9e9", lw=1.6, ls="--", zorder=1)

    ax.plot([], [], color="#fdae61", lw=2.2, label="第 1 近邻")
    ax.plot([], [], color="#abd9e9", lw=1.6, ls="--", label="第 2 近邻")
    ax.legend(
        loc="upper right",
        fontsize=8,
        frameon=False,
        prop={"family": "Arial Unicode MS"},
    )

    ax = axes[1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title(
        "团簇展开：能量 ≈ 对相互作用加和（示意）",
        fontfamily="Arial Unicode MS",
        fontsize=11,
    )

    box = Rectangle((0.5, 3.5), 9, 4.2, fill=False, lw=1.0, ec="#333333")
    ax.add_patch(box)
    ax.text(
        5,
        7.2,
        r"$E(\sigma) \approx E_0 + \sum_s J_s\, N_s(\sigma)$",
        ha="center",
        va="center",
        fontsize=13,
    )
    ax.text(
        5,
        5.6,
        "σ：格点占据（谁坐在哪个位点）",
        ha="center",
        fontsize=9,
        fontfamily="Arial Unicode MS",
    )
    ax.text(
        5,
        4.8,
        "N_s：第 s 类近邻对的计数",
        ha="center",
        fontsize=9,
        fontfamily="Arial Unicode MS",
    )
    ax.text(
        5,
        4.0,
        "J_s：对应的有效相互作用",
        ha="center",
        fontsize=9,
        fontfamily="Arial Unicode MS",
    )
    ax.annotate(
        "",
        xy=(5, 2.6),
        xytext=(5, 3.4),
        arrowprops=dict(arrowstyle="->", color="#333333", lw=1.2),
    )
    ax.text(
        5,
        1.8,
        "拟合 J 后，可用蒙特卡洛\n在离散排布空间里采样",
        ha="center",
        va="center",
        fontsize=9,
        fontfamily="Arial Unicode MS",
    )

    fig.tight_layout()
    fig.savefig(out_path, format="svg", metadata={"Date": None})
    plt.close(fig)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    make_cluster_expansion_lattice(os.path.join(here, "cluster-expansion-lattice.svg"))
