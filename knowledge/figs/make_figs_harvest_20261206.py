"""Generate harvest figures for 2026-12-06 (shell model; APT vs Born)."""

import os

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl-theory-harvest")

import matplotlib

matplotlib.use("Agg")
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

mpl.rcParams["svg.fonttype"] = "path"
mpl.rcParams["svg.hashsalt"] = "theory-map"

OUTDIR = os.path.dirname(os.path.abspath(__file__))


def make_shell_model():
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(2.4, 4.9, "无外场", ha="center", va="top", fontsize=11, fontfamily="Arial Unicode MS")
    ax.add_patch(Circle((2.4, 2.6), 1.35, facecolor="#9ecae1", edgecolor="#08519c", lw=1.5, alpha=0.55, zorder=2))
    ax.add_patch(Circle((2.4, 2.6), 0.45, facecolor="#1f4e79", edgecolor="black", lw=1.2, zorder=3))
    ax.text(2.4, 2.6, "核", ha="center", va="center", color="white", fontsize=10, fontfamily="Arial Unicode MS", zorder=4)
    ax.text(2.4, 1.0, "壳", ha="center", va="center", fontsize=10, fontfamily="Arial Unicode MS", color="#08519c")
    ax.text(3.55, 2.6, r"$k$", fontsize=12, ha="left", va="center")
    ax.plot([2.85, 3.35], [2.6, 2.6], color="#333", lw=1.2)
    ax.plot([2.95, 2.95], [2.35, 2.85], color="#333", lw=1.0)
    ax.plot([3.25, 3.25], [2.35, 2.85], color="#333", lw=1.0)

    ax.text(7.4, 4.9, "外加电场", ha="center", va="top", fontsize=11, fontfamily="Arial Unicode MS")
    ax.add_patch(Circle((7.7, 2.6), 1.35, facecolor="#9ecae1", edgecolor="#08519c", lw=1.5, alpha=0.55, zorder=2))
    ax.add_patch(Circle((7.0, 2.6), 0.45, facecolor="#1f4e79", edgecolor="black", lw=1.2, zorder=3))
    ax.text(7.0, 2.6, "核", ha="center", va="center", color="white", fontsize=10, fontfamily="Arial Unicode MS", zorder=4)
    ax.annotate("", xy=(8.9, 2.6), xytext=(5.6, 2.6), arrowprops=dict(arrowstyle="->", color="#b35806", lw=1.8))
    ax.text(7.25, 3.55, r"$\mathcal{E}$", fontsize=13, color="#b35806")
    ax.annotate("", xy=(7.7, 2.05), xytext=(7.0, 2.05), arrowprops=dict(arrowstyle="<->", color="#d62728", lw=1.4))
    ax.text(7.35, 1.55, r"$w$", fontsize=12, color="#d62728", ha="center")
    ax.text(7.7, 0.85, "诱导偶极来自壳相对核的位移", ha="center", fontsize=9, fontfamily="Arial Unicode MS")
    ax.text(
        5.0,
        0.25,
        "示意：壳模型把每个离子拆成带正电的核与带负电的无质量壳，弹簧常数 k 决定极化率。",
        ha="center",
        fontsize=8.5,
        fontfamily="Arial Unicode MS",
    )
    fig.savefig(
        os.path.join(OUTDIR, "shell-model-core-shell.svg"),
        format="svg",
        bbox_inches="tight",
        metadata={"Date": None},
    )
    plt.close(fig)


def make_apt_vs_born():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4))
    for ax in axes:
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 8)
        ax.axis("off")
        ax.set_aspect("equal")

    ax = axes[0]
    ax.set_title("有限分子：APT", fontfamily="Arial Unicode MS", fontsize=12)
    for x, y, c in [(3.5, 4.5, "#4c78a8"), (6.5, 4.5, "#f58518"), (5.0, 2.6, "#54a24b")]:
        ax.add_patch(Circle((x, y), 0.55, facecolor=c, edgecolor="black", lw=1, alpha=0.85))
    ax.annotate("", xy=(6.5, 5.5), xytext=(6.5, 4.5), arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.6))
    ax.text(7.2, 5.6, r"$u$", color="#d62728", fontsize=12)
    ax.annotate("", xy=(8.2, 3.2), xytext=(5.8, 3.2), arrowprops=dict(arrowstyle="->", color="#6b5b95", lw=1.6))
    ax.text(8.4, 3.2, r"$\Delta\mu$", color="#6b5b95", fontsize=12, va="center")
    ax.text(5.0, 0.7, r"$P^{\mathrm{APT}} \sim \partial\mu/\partial u$", ha="center", fontsize=11)

    ax = axes[1]
    ax.set_title("周期晶体：Born 电荷", fontfamily="Arial Unicode MS", fontsize=12)
    for i in range(3):
        for j in range(3):
            ax.add_patch(
                Circle(
                    (2.2 + 2.2 * i, 2.0 + 2.0 * j),
                    0.35,
                    facecolor="#4c78a8" if (i + j) % 2 == 0 else "#f58518",
                    edgecolor="black",
                    lw=0.8,
                    alpha=0.8,
                )
            )
    ax.annotate("", xy=(4.4, 5.1), xytext=(4.4, 4.0), arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.6))
    ax.text(5.0, 5.3, r"$u$（所有周期像）", color="#d62728", fontsize=10, fontfamily="Arial Unicode MS")
    ax.annotate("", xy=(8.5, 4.0), xytext=(6.2, 4.0), arrowprops=dict(arrowstyle="->", color="#6b5b95", lw=1.6))
    ax.text(8.6, 4.0, r"$\Delta P$", color="#6b5b95", fontsize=12, va="center")
    ax.text(5.0, 0.7, r"$Z^{*} \sim \Omega\,\partial P/\partial u$", ha="center", fontsize=11)

    fig.suptitle(
        "示意：响应型有效电荷在分子与晶体中的定义对象不同",
        fontsize=10,
        fontfamily="Arial Unicode MS",
        y=1.02,
    )
    fig.savefig(
        os.path.join(OUTDIR, "apt-vs-born.svg"),
        format="svg",
        bbox_inches="tight",
        metadata={"Date": None},
    )
    plt.close(fig)


if __name__ == "__main__":
    make_shell_model()
    make_apt_vs_born()
