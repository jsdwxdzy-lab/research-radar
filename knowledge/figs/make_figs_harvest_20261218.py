"""Schematic figures for theory-harvest 20261218.

Requires matplotlib. If unavailable, the committed SVG files in this directory
were authored to the same layout. Run from repository root:

  MPLCONFIGDIR=/tmp/mpl-20261218 python3 knowledge/figs/make_figs_harvest_20261218.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import rcParams

rcParams["svg.fonttype"] = "path"
rcParams["svg.hashsalt"] = "theory-map"
rcParams["font.family"] = "Arial Unicode MS"

OUT = Path(__file__).resolve().parent


def multiphase():
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    x = np.linspace(10, 50, 2000)
    delta = 0.4
    peaks_A = [16.2, 22.8, 32.1, 37.5]
    amps_A = [1.0, 0.55, 0.35, 0.25]
    peaks_B = [14.8, 24.0, 29.6, 41.2]
    amps_B = [0.7, 0.9, 0.4, 0.3]
    w = 0.35

    def profile(centers, amps):
        y = np.zeros_like(x)
        for c, a in zip(centers, amps):
            y += a * np.exp(-0.5 * ((x - (c + delta)) / w) ** 2)
        return y

    yA = profile(peaks_A, amps_A)
    yB = profile(peaks_B, amps_B)
    ybg = 0.08 + 0.001 * (x - 10)
    yobs = yA + yB + ybg
    ax.fill_between(x, 0, yA, color="#4C78A8", alpha=0.35, label="相 A 贡献（示意）")
    ax.fill_between(x, 0, yB, color="#F58518", alpha=0.35, label="相 B 贡献（示意）")
    ax.plot(x, yobs, color="#333333", lw=1.4, label="观测谱 = A+B+背景")
    ax.set_xlabel(r"$2\theta$ / °")
    ax.set_ylabel("强度（任意单位）")
    ax.set_xlim(10, 50)
    ax.set_ylim(0, 1.35)
    ax.legend(loc="upper right", fontsize=9, frameon=False)
    ax.set_title("多相粉末图：两套峰位叠加，共用仪器零点（示意）")
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "multiphase-pxrd-schematic.svg", metadata={"Date": None})
    plt.close()


def near_centro():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    eps = np.linspace(0, 1.0, 200)
    d = 0.9 * eps
    ax.plot(eps, d, color="#54A24B", lw=2.2)
    ax.axhline(0, color="#999", lw=0.8)
    ax.axvline(0, color="#999", lw=0.8)
    ax.scatter([0], [0], s=60, color="#E45756", zorder=5)
    ax.set_xlabel(r"偏离反演的结构序参量 $\varepsilon$（示意）")
    ax.set_ylabel("压电分量幅度（示意）")
    ax.set_xlim(-0.05, 1.05)
    ax.set_ylim(-0.05, 1.05)
    ax.set_title("近中心对称：趋近反演时奇数阶张量被压到零（示意）")
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "near-centrosymmetry-d.svg", metadata={"Date": None})
    plt.close()


if __name__ == "__main__":
    multiphase()
    near_centro()
    print("wrote", OUT / "multiphase-pxrd-schematic.svg")
    print("wrote", OUT / "near-centrosymmetry-d.svg")
