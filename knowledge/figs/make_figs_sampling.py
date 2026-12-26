"""Figure for the theory map: Metropolis Monte Carlo (node `metropolis-monte-carlo`).

Run from the repository root:  MPLCONFIGDIR=/tmp/mpl python3 knowledge/figs/make_figs_sampling.py
Writes knowledge/figs/metropolis-sampling.svg. The right panels are a real numerical experiment on a
one-dimensional double-well model in dimensionless units (V(x) = (x^2 - 1)^2, k_B T given in the same units),
not data for any material. Set FIG_PREVIEW_DIR to also write a PNG copy (outside the repository) for checking.
"""
from __future__ import annotations

import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUT = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.family": "Arial Unicode MS",
    "mathtext.fontset": "stix",
    "svg.fonttype": "path",
    "svg.hashsalt": "theory-map",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
})
BLUE, RED, GREY, GREEN, ORANGE = "#3b5bdb", "#e03131", "#868e96", "#2b8a3e", "#e8590c"


def V(x):
    return (x * x - 1.0) ** 2


def metropolis(kT, n_steps, step=0.5, x0=-1.0, seed=0):
    rng = np.random.default_rng(seed)
    x = x0
    e = V(x)
    xs = np.empty(n_steps)
    acc = 0
    for t in range(n_steps):
        xn = x + step * (2.0 * rng.random() - 1.0)  # symmetric proposal
        en = V(xn)
        d = en - e
        if d <= 0.0 or rng.random() < np.exp(-d / kT):
            x, e = xn, en
            acc += 1
        xs[t] = x  # a rejected move records the old state again
    return xs, acc / n_steps


def autocorr(x, nmax):
    x = x - x.mean()
    var = np.dot(x, x) / len(x)
    return np.array([np.dot(x[: len(x) - k], x[k:]) / (len(x) - k) / var for k in range(nmax)])


def fig_metropolis():
    fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.5))

    ax = axes[0]
    dE = np.linspace(-2, 6, 400)
    for kT, c in ((0.5, BLUE), (1.0, GREEN), (2.0, ORANGE)):
        ax.plot(dE, np.minimum(1.0, np.exp(-dE / kT)), color=c, lw=2, label=f"$k_BT={kT}$")
    ax.axvline(0, color=GREY, lw=0.8, ls=":")
    ax.set_xlabel(r"$\Delta E = E_{\rm new}-E_{\rm old}$")
    ax.set_ylabel("接受概率")
    ax.set_title("接受准则 (示意)", fontsize=11)
    ax.legend(frameon=False, fontsize=9)

    ax = axes[1]
    kT = 0.4
    xs, rate = metropolis(kT, 400000, seed=1)
    xs = xs[2000:]
    grid = np.linspace(-2, 2, 801)
    rho = np.exp(-V(grid) / kT)
    rho /= (rho.sum() * (grid[1] - grid[0]))
    ax.hist(xs, bins=80, range=(-2, 2), density=True, color=BLUE, alpha=0.45, label="Metropolis 样本")
    ax.plot(grid, rho, color=RED, lw=2, label=r"精确 $\propto e^{-V/k_BT}$")
    ax.set_xlabel("$x$")
    ax.set_ylabel("概率密度")
    ax.set_title(f"样本分布与精确分布 ($k_BT={kT}$)", fontsize=11)
    ax.set_ylim(0, 1.15)
    ax.legend(frameon=False, fontsize=9, loc="upper center", ncol=1)
    print("rate kT=0.4:", rate)

    ax = axes[2]
    for kT, c in ((0.4, BLUE), (0.1, RED)):
        xs, rate = metropolis(kT, 400000, seed=2)
        ac = autocorr(xs[2000:], 3000)
        ax.plot(ac, color=c, lw=2, label=f"$k_BT={kT}$")
        print("kT", kT, "rate", rate, "tail<0.1 at", int(np.argmax(ac < 0.1)) if (ac < 0.1).any() else ">3000")
    ax.axhline(0, color=GREY, lw=0.8, ls=":")
    ax.set_xlabel("步数间隔")
    ax.set_ylabel(r"$x$ 的自相关")
    ax.set_title("低温时越过势垒变慢", fontsize=11)
    ax.legend(frameon=False, fontsize=9)

    fig.tight_layout()
    return fig


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", format="svg", bbox_inches="tight", metadata={"Date": None})
    preview = os.environ.get("FIG_PREVIEW_DIR")
    if preview:
        fig.savefig(Path(preview) / f"{name}.png", dpi=110, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    save(fig_metropolis(), "metropolis-sampling")
