"""Generate SVGs for theory-harvest 20261130. Run with MPLCONFIGDIR set."""
import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl-20261130")
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "path"
matplotlib.rcParams["svg.hashsalt"] = "theory-map"
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from pathlib import Path

OUT = Path(__file__).resolve().parent


def fig_quasi_static():
    fig, ax = plt.subplots(figsize=(6.2, 4.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.5)
    ax.set_aspect("equal")
    ax.axis("off")
    crystal = FancyBboxPatch(
        (2.2, 1.8), 3.6, 2.4, boxstyle="round,pad=0.05",
        facecolor="#e8eef5", edgecolor="#334155", linewidth=1.5,
    )
    ax.add_patch(crystal)
    ax.text(4.0, 3.0, "crystal", ha="center", va="center", fontsize=11, fontfamily="Arial Unicode MS")
    ax.annotate("", xy=(5.5, 2.2), xytext=(2.5, 2.2), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
    ax.text(5.6, 2.2, "a", fontsize=10, color="#64748b", va="center")
    ax.annotate("", xy=(2.8, 3.9), xytext=(2.8, 2.0), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
    ax.text(2.8, 4.05, "b", fontsize=10, color="#64748b", ha="center")
    ax.annotate("", xy=(7.6, 4.6), xytext=(5.5, 3.5), arrowprops=dict(arrowstyle="->", color="#b45309", lw=2.0))
    ax.text(7.8, 4.7, r"$\mathbf{n}$ (face normal)", fontsize=11, color="#b45309")
    ax.add_patch(Rectangle((5.35, 3.35), 0.35, 0.35, facecolor="#0f766e", edgecolor="#0f766e"))
    ax.add_patch(Rectangle((7.45, 4.45), 0.35, 0.35, facecolor="#0f766e", edgecolor="#0f766e"))
    ax.text(8.4, 3.6, "electrodes\n(Berlincourt)", fontsize=9, color="#0f766e", fontfamily="Arial Unicode MS", va="center")
    ax.annotate("", xy=(8.5, 5.3), xytext=(7.7, 4.8), arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.6))
    ax.text(8.6, 5.35, r"$F\parallel\mathbf{n}$", fontsize=11, color="#1d4ed8")
    ax.annotate("", xy=(6.8, 1.3), xytext=(6.8, 2.5), arrowprops=dict(arrowstyle="->", color="#7c3aed", lw=1.4))
    ax.text(7.0, 1.15, r"$Q\to d_{\mathrm{eff}}(\mathbf{n})$", fontsize=11, color="#7c3aed")
    ax.text(5.0, 6.2, "Schematic: face-normal quasi-static measurement", ha="center", fontsize=12, fontfamily="Arial Unicode MS")
    fig.savefig(OUT / "quasi-static-face-normal.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close()


def fig_cross_route():
    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis("off")

    def box(x, y, w, h, text, fc, ec):
        p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", facecolor=fc, edgecolor=ec, linewidth=1.4)
        ax.add_patch(p)
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=10, fontfamily="Arial Unicode MS")

    box(0.4, 3.6, 3.2, 1.5, "Route A\n$Z^{*},\\,\\bar e$", "#dbeafe", "#1d4ed8")
    box(0.4, 0.8, 3.2, 1.5, "Route B\n$K,\\,\\Lambda$", "#ffedd5", "#c2410c")
    box(5.0, 2.0, 3.0, 1.8, "Assemble\n$e_{\\mathrm{ion}}\\sim Z^{*}K^{-1}\\Lambda$", "#f3e8ff", "#7c3aed")
    box(9.0, 2.0, 2.6, 1.8, "Not exact\nderiv. of A or B", "#fee2e2", "#b91c1c")
    ax.annotate("", xy=(5.0, 3.3), xytext=(3.6, 4.1), arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.5))
    ax.annotate("", xy=(5.0, 2.5), xytext=(3.6, 1.7), arrowprops=dict(arrowstyle="->", color="#c2410c", lw=1.5))
    ax.annotate("", xy=(9.0, 2.9), xytext=(8.0, 2.9), arrowprops=dict(arrowstyle="->", color="#7c3aed", lw=1.5))
    ax.text(6.0, 5.4, "Schematic: cross-route ionic response assembly", ha="center", fontsize=12, fontfamily="Arial Unicode MS")
    fig.savefig(OUT / "cross-route-response-assembly.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close()


if __name__ == "__main__":
    fig_quasi_static()
    fig_cross_route()
    print("wrote figs to", OUT)
